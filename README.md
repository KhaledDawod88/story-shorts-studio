# Story Shorts Studio

A language-agnostic pipeline that turns a story JSON into narrated vertical story shorts: SVG frames rendered locally, motion and assembly with ffmpeg, free TTS narration, and generated music. Derived from [wild-hearts-tales](https://github.com/KhaledDawod88/wild-hearts-tales) and generalized for kids' and moral stories in any language, including RTL languages like Arabic.

![Sample frame](docs/frame1.svg)

## How it works

1. **Write a story** as `story.json` (title, `lang`, `dir`, voice, scenes with mood + narration text).
2. **Render frames**: `python3 tools/render_frames.py stories/ep001-the-little-robot` draws one SVG frame per scene (gradient sky, sun/moon, hills, robot mascot, caption box; RTL captions supported).
3. **Convert + animate**: convert SVGs to PNG (cairosvg / rsvg-convert), then `tools/motion.py` adds gentle push/pan camera motion and particles, for free, locally.
4. **Assemble**: `tools/assemble.py` stitches scenes with crossfades, free edge-tts narration in the story's language, and an original synthesized music bed.

## Quickstart

```bash
pip install cairosvg numpy pillow edge-tts
python3 tools/render_frames.py stories/ep001-the-little-robot
# convert frames/*.svg to PNG, then:
python3 tools/assemble.py stories/ep001-the-little-robot
```

## Stories included

| Story | Language | Moral |
|-------|----------|-------|
| `ep001-the-little-robot` | English | Kindness spends light, and somehow makes more. |
| `ep002-nahlah-wal-zahra` | Arabic (RTL) | من صبر ظفر - patience wins. |

![Sample frame 2](docs/frame2.svg)

## story.json schema

Same proven schema as wild-hearts-tales: `"lang"` picks the narration voice, `"caption_lang"` and `"dir": "rtl"` control captions, each scene has `text` (narration), optional `caption`, `mood` (dawn/day/sunset/night/meadow/storm), `motion`, and `particles`. Scenes may also reference a generated `clip`/`image` instead of an SVG frame.

## Files

| File | Purpose |
|------|---------|
| `tools/render_frames.py` | story.json -> SVG frames, any language, RTL-aware. |
| `tools/assemble.py` | ffmpeg assembly + TTS narration + generated music. |
| `tools/motion.py` | Free local camera motion and particles for stills. |
| `stories/ep001-the-little-robot/story.json` | English sample story. |
| `stories/ep002-nahlah-wal-zahra/story.json` | Arabic sample story. |
| `docs/frame1.svg`, `docs/frame2.svg` | Rendered sample frames. |

Free tools only: Python, ffmpeg, edge-tts, cairosvg. No paid video generators required.
