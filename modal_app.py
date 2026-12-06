"""AI video clips on a cloud GPU (Modal), using the open-source Wan 2.1 T2V 1.3B model.

Deployed by .github/workflows/deploy-modal.yml (GitHub runs `modal deploy`).
The daily agent calls the web API:
  POST /submit  {"clips": [{"prompt": "...", "seconds": 3.0}, ...], "style": "blocky3d|cats|linocut"}
               -> {"call_id": "..."}
  GET  /result?call_id=...  -> {"status": "running"} or {"status": "done", "clips": [base64 mp4, ...]}
Every request needs the header  Authorization: Bearer <AUTH_KEY>  (stored in the Modal secret "shorts-auth").
"""
import modal

app = modal.App("shorts-video")

MODEL = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"
cache = modal.Volume.from_name("shorts-hf-cache", create_if_missing=True)
progress = modal.Dict.from_name("shorts-progress", create_if_missing=True)


def note(msg):
    """Append a timestamped line to the shared progress log (read via GET /log)."""
    import time
    try:
        log = progress.get("log", [])
        log = (log + [f"{time.strftime('%H:%M:%S', time.gmtime())}Z {msg}"])[-200:]
        progress["log"] = log
    except Exception:
        pass

gpu_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install("torch==2.7.1", "diffusers>=0.33.1", "transformers>=4.49", "accelerate",
                 "ftfy", "sentencepiece", "imageio[ffmpeg]", "numpy<2.3")
    .env({"HF_HOME": "/cache"})
)
web_image = modal.Image.debian_slim(python_version="3.11").pip_install("fastapi[standard]")

STYLES = {
    "blocky3d": "3D render, cute blocky toy characters with square heads, chunky plastic shapes, bright saturated colors, "
                "soft studio lighting, playful children's game aesthetic, clean background",
    "cats": "cute cartoon cats as the characters, soft pastel colors, clean simple 2D animation, expressive faces, "
            "gentle lighting, cozy",
    "linocut": "animated linocut print, bold black ink carved lines on cream paper, high contrast, woodcut texture, "
               "limited palette with one red accent, handmade feel",
}
NEGATIVE = ("text, words, letters, watermark, logo, subtitles, blurry, low quality, distorted, deformed hands, "
            "extra fingers, extra limbs, melted face, flicker, jpeg artifacts, static frame")

MAX_CLIPS, FPS = 10, 16  # cost guard: at most 10 clips per request


@app.cls(gpu="L4", image=gpu_image, volumes={"/cache": cache}, timeout=3600, scaledown_window=60,
         memory=32768, cpu=4.0, max_containers=1)
class Wan:
    @modal.enter()
    def load(self):
        import time, torch
        t = time.time()
        note("container started, loading Wan 2.1 model (first run downloads it)")
        from diffusers import AutoencoderKLWan, WanPipeline
        try:
            vae = AutoencoderKLWan.from_pretrained(MODEL, subfolder="vae", torch_dtype=torch.float32)
            self.pipe = WanPipeline.from_pretrained(MODEL, vae=vae, torch_dtype=torch.bfloat16)
            self.pipe.enable_model_cpu_offload()  # big text encoder stays off the GPU between uses
            self.pipe.vae.enable_tiling()
            cache.commit()
        except Exception as e:  # don't crash-loop (that burns GPU credit): fail the job instead
            self.pipe, self.load_error = None, f"{type(e).__name__}: {e}"[:400]
            note(f"MODEL LOAD FAILED: {self.load_error}")
        note(f"model loaded in {int(time.time() - t)}s on {torch.cuda.get_device_name(0)}")

    @modal.method()
    def batch(self, clips, style):
        import base64, tempfile, torch
        from diffusers.utils import export_to_video
        if self.pipe is None:
            raise RuntimeError(f"model could not load: {self.load_error}")
        look = STYLES.get(style, STYLES["blocky3d"])
        import time
        out = []
        note(f"job {modal.current_function_call_id()}: {len(clips)} clips, style {style}")
        for i, c in enumerate(clips[:MAX_CLIPS]):
            t = time.time()
            # Wan needs 4k+1 frames; 2-5 seconds at 16 fps
            frames = int(max(2.0, min(5.0, float(c.get("seconds", 3.0)))) * FPS) // 4 * 4 + 1
            try:
                video = self.pipe(prompt=f"{c['prompt']}. {look}", negative_prompt=NEGATIVE, height=832, width=480,
                                  num_frames=frames, num_inference_steps=30, guidance_scale=5.0,
                                  generator=torch.Generator("cpu").manual_seed(1000 + i)).frames[0]
            except Exception as e:  # report plainly (torch exception types can't be read by the web API)
                import traceback
                note("GENERATION FAILED: " + traceback.format_exc()[-600:])
                raise RuntimeError(f"generation failed: {type(e).__name__}: {e}"[:400]) from None
            path = tempfile.mktemp(suffix=".mp4")
            export_to_video(video, path, fps=FPS)
            out.append(base64.b64encode(open(path, "rb").read()).decode())
            note(f"clip {i + 1}/{len(clips)} done in {int(time.time() - t)}s ({frames} frames)")
        return out


@app.function(image=web_image, secrets=[modal.Secret.from_name("shorts-auth")])
@modal.asgi_app()
def api():
    import os
    from fastapi import FastAPI, Header, HTTPException

    web = FastAPI()

    def check(auth):
        if not auth or auth != f"Bearer {os.environ['AUTH_KEY']}":
            raise HTTPException(status_code=401, detail="unauthorized")

    @web.post("/submit")
    def submit(body: dict, authorization: str = Header(None)):
        check(authorization)
        clips = body.get("clips") or []
        if not clips or len(clips) > MAX_CLIPS:
            raise HTTPException(status_code=400, detail=f"send 1-{MAX_CLIPS} clips")
        call = Wan().batch.spawn(clips, body.get("style", "blocky3d"))
        return {"call_id": call.object_id}

    @web.get("/result")
    def result(call_id: str, authorization: str = Header(None)):
        check(authorization)
        call = modal.FunctionCall.from_id(call_id)
        try:
            clips = call.get(timeout=0)
        except TimeoutError:
            return {"status": "running"}
        except Exception as e:  # the GPU job crashed: report it instead of hanging
            return {"status": "failed", "error": f"{type(e).__name__}: {e}"[:500]}
        return {"status": "done", "clips": clips}

    @web.get("/log")
    def log(authorization: str = Header(None)):
        check(authorization)
        return {"log": progress.get("log", [])}

    @web.post("/cancel")
    def cancel(body: dict, authorization: str = Header(None)):
        check(authorization)
        for cid in body.get("call_ids", []):
            modal.FunctionCall.from_id(cid).cancel()
        return {"cancelled": body.get("call_ids", [])}

    @web.get("/health")
    def health():
        return {"ok": True}

    return web
