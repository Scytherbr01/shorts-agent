# shorts-agent

Daily faceless psychology Shorts, made with free tools and run by a Claude scheduled task.

- `tools/setup.sh` installs everything (Kokoro voice, SD-Turbo images, ffmpeg).
- `tools/research.py brain/channels.json` reads the niche channels' Shorts and finds outliers.
- `tools/make_video.py script.json OUT_DIR` builds the video: voice bm_george, stick-figure pictures, whiteboard draw-on animation (`tools/animate.py`), word-by-word captions.
- `tools/check_frames.py OUT_DIR` checks every frame for blank, broken, noisy, cut-off, duplicate or unfinished drawings and makes contact sheets for a visual review.
- `brain/` holds the hook bank, topics, lessons and post log.
- `videos/` is only a short-lived staging spot for the YouTube upload; files are deleted right after.

Animation approach based on the grid drawing method of geeklee/srt-whiteboard-animation.

Free components: Kokoro-82M (Apache-2.0, via kokoro-onnx), stabilityai/sd-turbo, Poppins font (OFL).
