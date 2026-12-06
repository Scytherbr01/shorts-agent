"""Run by GitHub Actions: send every pending clip order in jobs/ to the Modal GPU and save the clips.

jobs/NAME.json  -> jobs/NAME/clip_N.mp4 (+ jobs/NAME/DONE, or jobs/NAME/FAILED with the reason)
"""
import base64, json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen_clips import call

for order_file in sorted(Path("jobs").glob("*.json")):
    out = order_file.with_suffix("")
    if (out / "DONE").exists() or (out / "FAILED").exists():
        continue
    out.mkdir(parents=True, exist_ok=True)
    order = json.loads(order_file.read_text())
    try:
        call_id = call("/submit", {"style": order["style"],
                                   "clips": [{"prompt": c["prompt"], "seconds": c["seconds"]} for c in order["clips"]]})["call_id"]
        print(order_file.name, "->", call_id, flush=True)
        t0 = time.time()
        while True:
            time.sleep(20)
            r = call(f"/result?call_id={call_id}")
            if r["status"] == "done":
                break
            if r["status"] == "failed":
                raise RuntimeError(r.get("error"))
            if time.time() - t0 > 100 * 60:
                raise TimeoutError("GPU job took over 100 minutes")
        for c, b in zip(order["clips"], r["clips"]):
            (out / f"clip_{c['scene']}.mp4").write_bytes(base64.b64decode(b))
        (out / "DONE").write_text(f"{len(r['clips'])} clips in {int(time.time() - t0)}s\n")
    except Exception as e:
        (out / "FAILED").write_text(f"{type(e).__name__}: {e}\n")
    print(order_file.name, "finished", flush=True)
