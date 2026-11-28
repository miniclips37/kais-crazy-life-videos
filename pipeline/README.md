# Kai's Crazy Life — video pipeline

Cartoon story Shorts (1080x1920, 30 fps) drawn with Pillow, voiced with Kokoro TTS, mixed with real SFX.

## Setup (fresh Linux session)
```bash
pip install --break-system-packages kokoro-onnx soundfile pillow numpy
mkdir -p /root/voices && cd /root/voices
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
mkdir -p /home/claude/sfxsrc && cd /home/claude/sfxsrc
git clone --depth 1 --filter=blob:none --sparse https://github.com/facebookincubator/Meta-open-sound
cd Meta-open-sound && git sparse-checkout set corpora/oculus-audio-pack
mkdir -p /home/claude/out
cp -r <repo>/pipeline /home/claude/kai && cd /home/claude/kai
```
Paths in the scripts expect /home/claude/kai, /home/claude/out, /root/voices, /home/claude/sfxsrc.

## Make videos
- Story format: see `stories4.py` (dict with id, title, desc, cq, scenes; each scene has `v` = [(voice, text)], `c` = caption with KEY WORDS in caps, `f` = draw lambda, optional `punch`, `focus`, `nocut`).
- Add SFX/ambience per id in `mixsfx.py` (AMB, SFX dicts; names from the Oculus pack — all must exist).
- Render: `python3 -c "import build3; from stories4 import STORIES4; build3.run(STORIES4, only=['19'])"` → /home/claude/out/Kai_<id>.mp4
- Set `scenes[0]['punch']=True` for the hook. Upbeat stories: run the addmusic step (see addmusic.py) to add the original beat.
- Add title/description to ../meta.json (must include the fiction line and the Oculus CC BY credit), then commit Kai_<id>.mp4 + meta.json to the repo root.

## Rules (from research + analytics)
- HPC: Hook in 1st second (weird rule / twist question), Progression that delivers the promise, Climax/twist at the very END. Never pay off early.
- 15–20 s, fast, word-chunk captions, close-ups, real SFX, loop the last line into the first when possible.
- Ride trends (currently "In this town…" and HUSS HUSS HUSS). Variety: new settings + side characters each time, max one returning regular per story.
- Fiction line in every description. Not made for kids. Clean, no real names/places, no heavy topics.
- Post 2/day: weekdays 3:30 PM + 6:00 PM ET, weekends 10:00 AM + 6:00 PM ET.

## Swapping in a better version (made on Ubuntu/WSL)
1. `git clone https://github.com/miniclips37/kais-crazy-life-videos` (jameselam-creator has push access).
2. Save the improved video with the SAME name, e.g. `Kai_19.mp4` (vertical 1080x1920, under ~60 s). Brand-new stories get a new number (26, 27...) plus a `meta.json` entry: `"26": ["title #shorts", "description incl. fiction line"]`.
3. `git add . && git commit -m "Better Kai_19" && git push`, then tell Claude "swapped 19".
- Not uploaded yet → the new file is simply used when it's uploaded.
- Scheduled but not public yet → Claude uploads the new file into the same time slot and deletes the old scheduled copy.
- Already public → not replaced (would lose its views); post the new one as a "remastered"/Part 2 instead.
