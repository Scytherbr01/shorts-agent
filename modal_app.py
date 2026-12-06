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

gpu_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install("torch==2.5.1", "diffusers>=0.33.1", "transformers>=4.49", "accelerate",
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


@app.cls(gpu="L4", image=gpu_image, volumes={"/cache": cache}, timeout=3600, scaledown_window=60)
class Wan:
    @modal.enter()
    def load(self):
        import torch
        from diffusers import AutoencoderKLWan, WanPipeline
        vae = AutoencoderKLWan.from_pretrained(MODEL, subfolder="vae", torch_dtype=torch.float32)
        self.pipe = WanPipeline.from_pretrained(MODEL, vae=vae, torch_dtype=torch.bfloat16).to("cuda")
        cache.commit()

    @modal.method()
    def batch(self, clips, style):
        import base64, tempfile, torch
        from diffusers.utils import export_to_video
        look = STYLES.get(style, STYLES["blocky3d"])
        out = []
        for i, c in enumerate(clips[:MAX_CLIPS]):
            # Wan needs 4k+1 frames; 2-5 seconds at 16 fps
            frames = int(max(2.0, min(5.0, float(c.get("seconds", 3.0)))) * FPS) // 4 * 4 + 1
            video = self.pipe(prompt=f"{c['prompt']}. {look}", negative_prompt=NEGATIVE, height=832, width=480,
                              num_frames=frames, num_inference_steps=30, guidance_scale=5.0,
                              generator=torch.Generator("cuda").manual_seed(1000 + i)).frames[0]
            path = tempfile.mktemp(suffix=".mp4")
            export_to_video(video, path, fps=FPS)
            out.append(base64.b64encode(open(path, "rb").read()).decode())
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
        return {"status": "done", "clips": clips}

    @web.get("/health")
    def health():
        return {"ok": True}

    return web
# deploy trigger
