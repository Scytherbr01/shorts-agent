"""Get AI video clips for a script from the Modal cloud GPU (see modal_app.py).

Needs env MODAL_API (e.g. https://WORKSPACE--shorts-video-api.modal.run) and MODAL_KEY.
Called by make_video.py when the script has a "style"; clips are cached as OUT_DIR/clip_N.mp4.
"""
import base64, json, os, time, urllib.request
from pathlib import Path


def call(path, body=None):
    url = os.environ["MODAL_API"].rstrip("/") + path
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {os.environ['MODAL_KEY']}",
                                          "Content-Type": "application/json"},
                                 method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())


def get_clips(lines, durs, style, out: Path, max_wait_min=75):
    todo = [i for i in range(len(lines)) if not (out / f"clip_{i}.mp4").exists()]
    if not todo:
        return
    clips = [{"prompt": lines[i]["scene"], "seconds": min(5.0, max(2.0, durs[i]))} for i in todo]
    call_id = call("/submit", {"clips": clips, "style": style})["call_id"]
    print(f"cloud GPU job {call_id}: {len(clips)} clips in style {style}", flush=True)
    (out / "cloud_job.json").write_text(json.dumps({"call_id": call_id, "scenes": todo, "style": style}))
    t0 = time.time()
    while True:
        time.sleep(20)
        res = call(f"/result?call_id={call_id}")
        if res["status"] == "done":
            break
        if res["status"] == "failed":
            raise RuntimeError(f"cloud GPU job failed: {res.get('error')}")
        if time.time() - t0 > max_wait_min * 60:
            raise TimeoutError(f"cloud clips not ready after {max_wait_min} min (job {call_id})")
    for i, b in zip(todo, res["clips"]):
        (out / f"clip_{i}.mp4").write_bytes(base64.b64decode(b))
    print(f"clips ready after {int(time.time() - t0)}s", flush=True)
