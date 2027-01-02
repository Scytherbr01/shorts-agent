---
name: blocky-3d-story-video
description: Make ~1-2 minute vertical blocky-3D (Roblox-style) "In this world..." story videos with one strange rule, narrated voiceover, word-by-word captions and a new shot every sentence, all rendered in code (three.js). Use when Adin asks for a blocky story video, a world-story short, or to run this skill.
---

# Blocky 3D story video

Format that works: **a world with one strange rule**, about 1–2 minutes, one emoji in the title, a
kid narrator ("Me? ..."), a twist and a cliffhanger. A new camera shot on almost every sentence,
one big white word-at-a-time caption. Everything is built from boxes in code: no Roblox Studio,
no Blender, no Roblox branding (characters and town are original).

Skill folder = `SKILL_DIR` (the folder holding this file). Work in a project folder `P`.

## 0. Setup (once per machine)
```
cd SKILL_DIR && npm i three@0.170.0 puppeteer-core @fontsource/poppins
pip install --break-system-packages faster-whisper numpy
```
Needs Google Chrome/Chromium (set `CHROME=/path` if not found) and ffmpeg. If a step errors,
read the error, fix it, and carry on.

## 1. Story (needs the user's approval)
1. Offer 10 titles in the format: `Title + one emoji` and a one-line summary
   ("In this world, every kid gets one key when they turn ten").
2. When they pick, write the script: 150–300 words, one sentence per line, open with
   "In this world, ...", then examples of the rule with named neighbours, "There's only one rule.",
   "Here's the weird part.", then "Me?" + the narrator's own story, a twist, a cliffhanger.
   Keep it filmable with the set below (street of houses, bakery, kitchen, crowd, dog, props).
3. Ask for approval. Save as `P/script.txt`.

## 2. Voiceover
- **ElevenLabs (best)**: user pastes the script into Text to Speech, presses *Auto-tag* for
  emotion cues ([whisper], [chuckles]), generates, downloads and uploads the mp3 → `P/vo.mp3`.
- **Free, local**: `python3 SKILL_DIR/scripts/tts_local.py P/script.txt P/vo.wav am_michael`
  (`pip install kokoro-onnx soundfile`; put `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the
  GitHub release `thewh1teagle/kokoro-onnx` model-files-v1.0 in `~/.cache/kokoro/`).

## 3. Timing
`python3 SKILL_DIR/scripts/timing.py P/vo.* P/script.txt P/words.json`
Prints every word with its index and time, one sentence per line. Shots are keyed to word
indexes. Script spelling wins over what Whisper heard; [tags] are ignored.

## 4. Cast, world and storyboard → `P/story.json`
Easiest: copy `examples/lanterns/build_story.py`, edit, run `python3 build_story.py P/story.json`.
Aim for one shot per sentence (or per clause for long ones): ~30 shots/minute.

```jsonc
{ "title": "...", "time": "day", "tail": 1.4,
  "cast": { "me": {"shirt":"#2fb0a8","hair":"short","hairColor":"#6b3f1f","freckles":true,"scale":0.85},
            "dog": {"kind":"dog"} },
  "world": { "houses": [{"id":"home","x":0,"side":"n","color":"#c98b52","doorColor":"#2f5d8a"},
                        {"id":"bakery","x":-9,"side":"s","sign":"BAKERY","awning":"#c0392b","counter":true}],
             "tower": [-47,0], "trees": [[-42,-11]] },
  "shots": [ { "at": 0, "time": "day|dusk|night|dawn", "set": "street|kitchen", "hideWorld": false,
               "actors": [ {"id":"me","pos":[x,z],"rot":0,"face":"happy","anim":"wave","talk":true} ],
               "crowd": {"n":14,"center":[x,z],"spread":[sx,sz],"faces":[...],"anims":[...],"look":"cam"},
               "lanterns": {"*":"on","home":{"mode":"goOff","at":1.0}},
               "props": [{"type":"cloth","pos":[x,y,z]}],
               "cam": {"on":"me","shot":"close","angle":15,"push":1} } ] }
```
**Layout**: street runs along x; north houses face +z at z=-7 (stand actors at z≈-4.8), south
houses face -z at z=+7 (stand at z≈+5). Houses 9 apart. A house's door is at x-1.2 (north) and
its lantern at x+0.05, y 2.55, z -6.58. Kitchen set: table at (0,0), plate on it; coordinates are
local to the kitchen when `"set":"kitchen"`.
**Cast options**: skin shirt pants hair(short|long|bun|spiky|curly|none) hairColor hat(baker|cap|top)
apron stripes vest glasses freckles blush mustache scale (kids 0.85). `kind:"dog"`.
**Faces**: neutral happy grin sad surprised shocked worried scared smug suspicious angry sleepy.
`faceAt:[[0,"smug"],[1.0,"shocked"]]` changes face mid-shot. `talk:true` flaps the mouth on words.
**Anims**: idle wave point pointUp armsUp/cheer shrug nervous scared cross hold holdBoth offer
lookAround nod shake jump facepalm hips think lean sit run; `walkTo:[x,z]` (+walkDur).
`hold`/`holdL`: prop in hand (bread, cookie, key, lantern...). `crumbs:true`. `headTo:[x,z]|"cam"`.
Dog anims: wag sniff tilt sit.
**Lanterns** (per house id, `*` = all, `props` = lantern props): on off flicker blink(rate) pulse
goOff(at, stagger) goOn(at). Use these as the "magic" for any rule (glowing keys/lamps/windows).
**Props**: cookie plate crumbs bread(n) ball note cloth crate barrel key lantern lanternPost tree bench sign coin coinPile(size, color: grey for stone).
**Coin rain** (per shot): `"coinRain":[{"on": actorId | [x,z], "rate": coins/sec, "start": s, "dur": s, "spread": 0.4}]`. Coins fall from the sky, bounce off the head and land; each hit adds a coin ding in finish.sh. Hair also has `pigtails`.
**Painted lines** (world): `"lines":[{"id":"street","points":[[x,z],...],"closed":false,"color":"#2f8cff","width":0.6,"hidden":false}]`
glowing stripes on the ground (borders, paths, a ring around a house). Per shot `"lines":{"street":"on|off|pulse|glow|flash"}`
or `{"mode":"pulse","color":"#e03b3b"}`; unlisted lines use their default (hidden → off). At night/dusk they cast light near `cam.look`.
**Growing / fading lines**: `{"mode":"draw","from":0,"to":1,"start":s,"dur":s,"ease":false}` reveals the line along its points (a trail being walked;
match `dur` and an actor's `walkDur` to the shot length, and move the camera with them), or keep a mode and add `"draw":{...}`; `"fade":{"start":s,"dur":s}`
fades it out (sunrise). Example: `blocky/made/2026-12-31`. Tip: an actor whose `walkDur` is longer than the shot walks out of a moving camera's frame.
**Moving props**: any shot prop takes `"to":[x,y,z]` (travels over the shot; `moveDur`, `moveStart`, `"ease":false`),
`"hop"`: bounce height, `"hops"`: bounces, `"spin":true` to roll. Props also include `ball` (color, r) and `note` (paper letter).
**Changes on a person (per shot actor)**: `"hairTo":"#d6d6d6"` fades hair colour over the shot (`hairStart`, `hairDur`, default 1.2 s);
`"hairColor"` overrides the cast colour for that shot; `"scaleTo":1.1` grows/shrinks them (`scaleStart`, `scaleDur`; `"scale"` sets
the shot's start size). Camera presets size to the cast scale, so use a raw camera on someone grown big. `"steam":true` puffs
white steam from the head (anger). Props also: `cake` (candle:false), `slice`, `remote`, `meter` (parking meter), `bike`
(rot 90 to ride along x; rider uses anim sit, y 0.52 and the same walkTo/to with walkEase/ease false), `door` (a doorway frame;
in the kitchen put it on a side wall, e.g. pos [-5.8,0,-0.5] rot 90, interior true).
**Shadow creatures** (cast): `"shadow":true` on a person makes a see-through dark figure with glowing eyes (hair defaults to spiky;
`eyeColor`, `shadowColor`, `shadowGlow`, `opacity` default 0.92). Its face options: neutral (round eyes), angry (slanted), happy (arcs),
sad, surprised; `shadowMouth:true` adds a jagged glowing mouth. `"kind":"spider"` is a blocky shadow spider (8 walking legs, red eyes;
poses like a dog: pos/rot/walkTo/faceTo/scale/scaleTo, anim lookAround; set `shadowColor`, `eyeColor`, `opacity:1` for a real small
spider, e.g. scale 0.16 on a table with `y`). Per shot, any shadow fades with `"fadeTo":0` (`fadeStart`, `fadeDur`) or starts at `"opacity"`.
Put a shadow ~1.4 behind and 0.6 to the side of its owner so it peeks over the shoulder.
**Weather** (per shot): `"weather":"rain"|"snow"|"storm"` follows the camera and turns a day sky gray/snowy/stormy (storm adds
lightning flashes; or set `"flash":[sec,...]`). For local weather give a list: `[{"type":"rain","center":[x,z],"spread":[sx,sz],"top":11,"n":800}]`
(e.g. rain on the north side, snow on the south). `"sky":"gray|snowy|storm|clear"` overrides; `"snowCover":true` whitens the ground.
**Bedroom**: `"set":"bedroom"` is the kitchen room without the table (props need `"interior":true`). Props `bed` (color), `clock`
(alarm clock, `"ring":true` shakes it), `fridge`, `cloud` (color), `rainbow` (r; put it far behind, e.g. pos [0,0,-14], r 11).
Anim `lie` lays a person on their back (use `y` ~0.62 on a bed at the same x, feet toward +z, standing pos ~1.7 in front of the bed
centre); film them from above the pillow, e.g. cam pos [bx,4.6,bz+2] look [bx,0.8,bz-0.4]. Kitchen/bedroom window colour follows
time and sky (or `"window":"#hex"`).
**Memory jars / shop** (props): `jar` (glass jar with a glowing core; `color`, `glow` 0..1, `glowTo`+`glowStart`/`glowDur`
to light up or dim, `pulse:true`, `label:true` adds a name tag; held jars stay upright), `orb` (glowing ball, `color`, `r`; give it
`to` to float out of a head, ~y 2.6 for an adult at scale 1, into a jar), `shelf` (wooden shelf unit auto-filled with glowing jars:
`w`, `rows`, `per`, `seed`, `colors`, `gaps:[idx]`, plus jar glow options), `counter` (shop counter, `w`, `color`, top at y 1.18),
`photo` (framed picture). A shop interior = `"set":"bedroom"` with shelves at z -4.35 and on the side walls (x ±5.4, rot ±90).
**Giant wall** (prop): `bigwall` is a long stone wall along its local x (`w` default 60, `h` 10, `d` 1.4; `rot:90` runs it along z
across the street at x=pos[0]). `hTo` grows/shrinks it over the shot (`growStart`, `growDur`); `crack:[x,y]` adds a glowing slit
through it (`crackColor`, `crackGlow:false`). Never put the camera at the wall's x inside its length (you see through it); for a
split-screen of both sides, shorten it (e.g. w 20) and film from past its end. Prop `bowl` (soup bowl, `color`, `soup`).
**Moving houses** (per shot): `"houseMoves":{"houseId": {"pos":[x,z], "to":[x,z], "moveStart", "moveDur", "ease":false, "rot":deg,
"rotTo":deg, "legs":true, "rumble":1, "door":"open"|"opening", "doorStart", "doorDur"}}` places a house anywhere for that shot (e.g. put
the bakery next to someone's house, or a `sign:"PIG FARM"` house), slides it (`to`), stands it on 4 blocky legs that walk while it moves
(`legs`), shakes it (`rumble`) and swings its front door open outward (dark doorway behind). North houses have rot 0, south 180; a house's
origin is its front-centre, body extends 6 behind. Unlisted houses go back to their world spot. Example: `blocky/made/2026-12-20`.
Props also: `pond` (round blue water, `r`), `drum` (`color`). Pink `kind:"dog"` (fur `#f4a6b8`) reads as a pig.
**Dancing** (anims): `dance` (disco point), `twist`, `robot` (stepwise poses), `flail` (wild), `spin` (whole body turns; `spinRate`
default 7), `chicken` (flapping elbows). Crowds take them in `anims` and stay out of sync. Dog anim `wiggle` (dancing dog).
**Clock tower**: world `"tower":[x,z,rotDeg]` (rot 90 turns the clock face toward +x, i.e. down the street from the west end). Its hands
move per shot: `"clock":11.983` (hours, 11:59), `"clockTo":12` + `clockStart`/`clockDur`, or `"clockSpin":-1.6` (hours per second,
negative = backwards). Close-up: cam pos [tx+9,11.5,tz] look [tx,11.5,tz] fov 40 (with rot 90). Prop `bell` (big brass bell hanging
from a beam, bottom ~1.7 below pos y; `swing` 0..1 rocks it). Belfry = `"set":"bedroom"` with bell pos [0,3.3,-2.4] interior.
Example: `blocky/made/2026-12-21`.
**Bad-luck cloud** (per actor, people and dogs): `"badCloud":true` or `{color, size, rain:false, storm:true (tiny lightning bolt), y, fadeIn:s}`
puts a small dark rain cloud over that one head; it follows them while walking. Crowds: `"badCloud":0.5` (fraction of members, or `true`/1 for all) and
`"badCloudSpec":{...}`. Hide crowd clouds when they would block faces from a high camera.
**Mirrors** (props): `mirror` (`w`, `h`, `stand:true` floor stand, `handle:true` hand mirror, also `hold`-able; `broken:true` cracks it;
`face:true` + `eyeColor` puts a glowing creepy face in the glass; `glint:false`), `shards` (scattered glass pieces on a floor: `r`, `n`, `size`, `seed`).
Big `cloud` props with `to` drift across the sky; keep start/end x within about ±4.5 of the camera's look or they stay off the narrow frame. Example: `blocky/made/2026-12-25`.
**Doors** (prop `door`): `closed:true` adds a wooden door leaf with a knob (`color`); `glow:true` lights it from behind (`glowColor`, light leaks under/beside a closed door,
or fills an open doorway); `knock:true|rate` makes a closed door thump as if knocked from the other side. Any prop takes `scale` (e.g. a tiny door 0.36 at the
clock tower's street wall, x = tower x + 2.08, rot 90). Height stories: set people's `scale` (cast and per shot) and grow them with `scaleTo`. Example: `blocky/made/2026-12-26`.
**Dogs** can `hold` a prop in the mouth and `holdL` a prop on the collar.
**Talking pets / thought bubbles**: dogs take `talk:true` (a lower jaw flaps on spoken words) and `headUp` (deg, looks up). Prop `bubble` is a
camera-facing cartoon thought bubble (`text` short, e.g. "SNACK?"; `speech:true` gives a speech tail instead of thought dots; `size` default 1.6,
keep it ~1.0-1.3 in close shots; `popAt` sec pops it in; `color`, `textColor`, `wobble:false`; `interior:true` in kitchen/bedroom). Place it just
above and beside the pet's head, on the side toward frame centre: when the camera looks toward +z (filming south houses), +x is screen-LEFT.
Example: `blocky/made/2026-12-27`.
**Snow on one house** (per shot): `"snowRoofs":{"houseId": 0..1.6 | {"amt":0,"to":0.8,"start":s,"dur":s}}` puts a white snow cap on that house's roof and
drifts around its base (grows with `to`). Pair it with local snow `"weather":[{"type":"snow","center":[x, z-2.5],"spread":[4.6,4],"top":10,"n":600}]` over the house.
Keep local snow spread small (≤0.7) and n low (~50-120) around a person in close-ups, or the flakes fill the lens. Example: `blocky/made/2026-12-28`.
**Lantern levels**: lantern mode `{"mode":"dim","level":0.4}` (weak, slightly flickering glow) and `{"mode":"level","level":0.1,"to":1,"at":s,"dur":s}`
(fades brightness up or down). Prop `book` (open notebook with lines; `open:false` closed, `color` cover). Kitchen table top is at y 1.6: put table props
at y ~1.61 with `interior:true` (the default plate sits at x 0.3). Example: `blocky/made/2026-12-29`.
**Wish orbs**: `orb` props take `bob` (float amplitude, e.g. 0.18), `appearAt` (sec, grows in), `popAt` (sec, bursts and vanishes); the glow scales with `r`
(or `glowSize`). Over a north house roof: pos [x, 9.4, -10] (south: z +10); film from the street looking up (cam [x,1.8,0.4] look [x,7.4,-9] fov 60).
Overhead view of both sides: cam pos [0,38,1.6] look [0,0,0] fov 58. Example: `blocky/made/2026-12-30`.
**Door bells / windows**: small `bell` props (scale 0.24) by a door: north house at [x-2.3, 2.95, -6.72], south at [x+2.3, 2.95, 6.72]; `swing` 0..1 and `swingRate` (rad/s, ~14 for a
ringing little bell). Per shot `"dings":{"rate":r,"start":s,"dur":d}` or `[sec,...]` adds ding sounds (mixed by finish.sh like coin hits). Per shot `"windows":{"houseId"|"*":"dark"|"on"|
{"mode":"goOn"|"goOff","at":s,"dur":s}}` overrides a house's window glow (an empty house stays dark at night, then a light flicks on). Kid in bed from the feet end:
cam pos [bx,5.4,bz+0.8] look [bx,0.6,bz-1.5] fov 46. Example: `blocky/made/2027-01-01`.
**Flowers** (props): `flower` (one; `h` stem, `size`, `color`, `center`) and `flowers` (a patch: `w`, `d`, `n`, `seed`, `colors`, `h`). Heads face `face:[x,z]`
(or turn to `turnTo:[x,z]` over `turnStart`/`turnDur`) and sway; `growAt` (single) or `growStart`+`growDur` (patch, staggered) pops them out of the ground.
Prop `patch` is a flat dirt yard (`w`, `d`, `color`). Human anim `laugh` (shaking, head back, hands on belly); dog anim `chase` (spins after its tail).
Characters are big (a 0.85 kid fills a fov-50 frame from ~3 units): for feet/ground shots put the camera 4-5 away. Held flowers don't show well: place a
`flower` prop by the hand instead (e.g. 0.4 to the side, y 1.1). Example: `blocky/made/2027-01-02`.
**Emailing**: the Gmail file reference only works for a file inside the working folder (the repo); copy the MP4 there (e.g. a `.send/` folder, not committed) before attaching, then delete it.
Cameras filming north houses must stay at z < 7 (z ≥ 7 is inside the south houses, which extend to z 13).
**Camera**: preset `{"on": actorId | "lantern:id" | "house:id", "shot": extreme|close|medium|full|wide,
"angle": deg around the subject (0 = in front), "push": 1 (push in) / -1 (pull out), "orbit": deg,
"slide": units, "rise", "y", "dist", "fov", "shake"}` or raw `{"pos","to","look","lookTo","fov"}`.
Frame is 9:16: keep two-shots tight (subjects within ~3 units across) or use fov 50–55.

## 5. Preview before rendering (always)
`node SKILL_DIR/scripts/render.mjs P stills` → `P/storyboard.jpg` (one frame per shot, labelled).
Look at it yourself, fix wrong positions, back-of-head shots, walls in front of the camera, or
characters off frame, then show the user and ask them to type **render** (or what to fix).
Single frame: `node render.mjs P still 12.5 --out s.jpg`.

## 6. Render and finish
```
node SKILL_DIR/scripts/render.mjs P video          # 720x1280 30fps -> P/silent.mp4 (~6 fps on 2 CPU cores)
bash SKILL_DIR/scripts/finish.sh P P/vo.wav "P/<Title>.mp4"   # 1080x1920, voice + soft music bed
```
finish.sh keeps a soft music bed (0.1) under the narration so sentence pauses never read as silence, raises it when the narration ends and then runs `scripts/check_audio.sh` on the output, which fails if the
audio stops early or any 0.8 s stretch (including the last seconds) is below -35 dB. Never send a video that fails it; fix and re-run.
Check a contact sheet of the final (`ffmpeg -i out.mp4 -vf fps=1/5,scale=180:-1,tile=7x2 c.jpg`),
then deliver the MP4 with the title + emoji and a short caption/hashtag suggestion.
