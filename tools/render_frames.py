#!/usr/bin/env python3
"""Render SVG story frames from a story.json - works for any language.

Each scene becomes a 1080x1920 SVG frame: mood-based gradient sky, sun or
moon, layered hills, the little robot mascot, and the scene caption.
Arabic (and other RTL) captions are supported via "dir": "rtl".

Usage:
    python3 tools/render_frames.py stories/ep001-the-little-robot
    # writes frames/01.svg, 02.svg ... next to the story.json

Convert SVG frames to PNG (for tools/motion.py + assemble.py) with:
    python3 -c "import cairosvg"  # pip install cairosvg
    # or: rsvg-convert, Inkscape, ImageMagick
"""
import html, json, os, random, sys, textwrap

W, H = 1080, 1920

MOODS = {
    "dawn":    (("#1e3a8a", "#f59e0b"), "sun"),
    "day":     (("#38bdf8", "#bae6fd"), "sun"),
    "sunset":  (("#7c2d12", "#fbbf24"), "sun"),
    "night":   (("#020617", "#1e293b"), "moon"),
    "meadow":  (("#166534", "#86efac"), "sun"),
    "storm":   (("#0f172a", "#475569"), "moon"),
}

ROBOT = '''<g transform="translate({x},{y}) scale({s})">
<rect x="-70" y="-150" width="140" height="110" rx="34" fill="#e2e8f0"/>
<line x1="0" y1="-150" x2="0" y2="-186" stroke="#94a3b8" stroke-width="8"/>
<circle cx="0" cy="-196" r="14" fill="#fbbf24"/>
<circle cx="-30" cy="-104" r="14" fill="#0f172a"/><circle cx="30" cy="-104" r="14" fill="#0f172a"/>
<circle cx="-26" cy="-108" r="5" fill="#7dd3fc"/><circle cx="34" cy="-108" r="5" fill="#7dd3fc"/>
<rect x="-24" y="-70" width="48" height="12" rx="6" fill="#0f172a"/>
<rect x="-56" y="-40" width="112" height="120" rx="30" fill="#cbd5e1"/>
<circle cx="0" cy="20" r="20" fill="#38bdf8"/>
<rect x="-86" y="-30" width="26" height="80" rx="13" fill="#94a3b8"/>
<rect x="60" y="-30" width="26" height="80" rx="13" fill="#94a3b8"/>
<rect x="-46" y="80" width="34" height="60" rx="14" fill="#94a3b8"/>
<rect x="12" y="80" width="34" height="60" rx="14" fill="#94a3b8"/>
</g>'''


def frame(scene, idx, total, title, rtl):
    (c0, c1), orb = MOODS.get(scene.get("mood", "dawn"), MOODS["dawn"])
    orb_svg = ('<circle cx="840" cy="420" r="110" fill="#fde047"/><circle cx="840" cy="420" r="150" fill="#fde047" opacity="0.25"/>'
               if orb == "sun" else
               '<circle cx="840" cy="420" r="100" fill="#e2e8f0"/><circle cx="870" cy="400" r="90" fill="#0f172a" opacity="0.35"/>')
    caption = scene.get("caption") or scene.get("text", "")
    anchor = 'text-anchor="end" x="1000"' if rtl else 'x="80"'
    dirattr = ' direction="rtl" unicode-bidi="embed"' if rtl else ""
    lines = textwrap.wrap(caption, 34)[:3]
    cap_y = 1630 - 34 * (len(lines) - 1)
    cap_svg = "".join(
        f'<text {anchor} y="{cap_y + i*66}" fill="#f8fafc" font-size="50" font-weight="bold"{dirattr}>{html.escape(ln)}</text>'
        for i, ln in enumerate(lines))
    title_y = cap_y + 66 * len(lines) + 22
    stars = ""
    if orb == "moon":
        rng = random.Random(idx)
        stars = "".join(f'<circle cx="{rng.randint(30,1050)}" cy="{rng.randint(60,900)}" r="{rng.uniform(1.5,3.5):.1f}" fill="#e2e8f0" opacity="0.8"/>'
                        for _ in range(60))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,Segoe UI,Arial,sans-serif">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars}
{orb_svg}
<ellipse cx="270" cy="1620" rx="700" ry="320" fill="#14532d"/>
<ellipse cx="900" cy="1720" rx="700" ry="300" fill="#166534"/>
{ROBOT.format(x=540, y=1330, s=1.6)}
<rect x="40" y="1500" width="1000" height="330" rx="30" fill="#0f172a" opacity="0.78"/>
{cap_svg}
<text {anchor} y="{title_y}" fill="#94a3b8" font-size="30"{dirattr}>{html.escape(title)}</text>
<text x="540" y="70" text-anchor="middle" fill="#e2e8f0" font-size="26" opacity="0.8">{idx} / {total}</text>
<rect x="420" y="1846" width="240" height="4" rx="2" fill="#fbbf24"/>
<text x="540" y="1896" text-anchor="middle" fill="#fbbf24" font-size="30" font-weight="bold" letter-spacing="6">KHALED DAWOD</text>
</svg>'''


def main(story_dir):
    with open(os.path.join(story_dir, "story.json"), encoding="utf-8") as f:
        story = json.load(f)
    rtl = story.get("dir") == "rtl" or story.get("lang", "").startswith("ar")
    out = os.path.join(story_dir, "frames")
    os.makedirs(out, exist_ok=True)
    scenes = story["scenes"]
    for i, scene in enumerate(scenes, 1):
        svg = frame(scene, i, len(scenes), story["title"], rtl)
        p = os.path.join(out, f"{i:02d}.svg")
        with open(p, "w", encoding="utf-8") as f:
            f.write(svg)
        print("Wrote", p)
    print(f"Done - {len(scenes)} frames in {out}. Convert to PNG with cairosvg, then run tools/assemble.py")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "stories/ep001-the-little-robot")
