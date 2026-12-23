"""Generates the animated SVG assets of the profile README.

Run:  python tools/gen_assets.py   (writes into assets/)
Theme: "Samarkand night x Jarvis HUD": night violet, Samarkand turquoise, girih stars.
"""
import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
random.seed(7)

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SF Mono', Menlo, monospace"

INK = "#f5f3ff"
LAV = "#c4b5fd"
VIO = "#8b5cf6"
IND = "#6366f1"
TUR = "#2dd4bf"
MUTED = "#a5a1c8"
DIM = "#6b6890"


def t(s):
    return escape(s)


def defs_common():
    return f"""
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#07060f"/>
    <stop offset=".6" stop-color="#100a28"/>
    <stop offset="1" stop-color="#0a0e22"/>
  </linearGradient>
  <linearGradient id="ink" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{INK}"/>
    <stop offset=".55" stop-color="{LAV}"/>
    <stop offset="1" stop-color="#818cf8"/>
  </linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{VIO}" stop-opacity=".9"/>
    <stop offset=".5" stop-color="{IND}" stop-opacity=".25"/>
    <stop offset="1" stop-color="{TUR}" stop-opacity=".8"/>
  </linearGradient>
  <linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{VIO}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{VIO}"/>
    <stop offset="1" stop-color="{TUR}" stop-opacity="0"/>
  </linearGradient>
  <pattern id="girih" width="96" height="96" patternUnits="userSpaceOnUse">
    <g fill="none" stroke="{LAV}" stroke-width="1">
      <rect x="30" y="30" width="36" height="36"/>
      <rect x="30" y="30" width="36" height="36" transform="rotate(45 48 48)"/>
      <circle cx="48" cy="48" r="7"/>
      <path d="M0 48H22M74 48H96M48 0V22M48 74V96"/>
    </g>
  </pattern>"""


def star8(cx, cy, r, fill="none", stroke=TUR, sw=1.4, extra=""):
    s = r * 1.414
    return (f'<g transform="translate({cx} {cy})" {extra}>'
            f'<rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" transform="rotate(45)"/>'
            f'</g>')


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{t(title)}"><title>{t(title)}</title>{body}</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 420
    stars = []
    for _ in range(46):
        x, y = random.uniform(10, W - 10), random.uniform(10, H - 10)
        r = random.choice([0.8, 1, 1.2, 1.6])
        d = random.uniform(2.5, 6)
        stars.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{LAV}">'
                     f'<animate attributeName="opacity" values=".15;.9;.15" dur="{d:.1f}s" '
                     f'begin="{random.uniform(0, 4):.1f}s" repeatCount="indefinite"/></circle>')

    cx, cy = 930, 205
    bars = []
    n = 72
    for i in range(n):
        ang = 360 * i / n
        base = 66
        vals = ";".join(str(-(base + random.randint(4, 30))) for _ in range(4))
        first = vals.split(";")[0]
        vals = vals + ";" + first
        dur = random.uniform(1.1, 2.2)
        col = TUR if i % 6 == 0 else VIO
        bars.append(f'<line x1="0" y1="{-base}" x2="0" y2="{first}" stroke="{col}" stroke-width="2.4" '
                    f'stroke-linecap="round" opacity=".85" transform="rotate({ang:.1f})">'
                    f'<animate attributeName="y2" values="{vals}" dur="{dur:.2f}s" repeatCount="indefinite"/></line>')

    labels = [("WAKE", 0, -168), ("ASR", 172, 5), ("LLM", 0, 182), ("TTS", -176, 5)]
    lab = "".join(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="12" '
                  f'letter-spacing="3" fill="{LAV}" opacity=".75">{s}</text>' for s, x, y in labels)

    lines = ["› Xey Jarvis…", "› listening · thinking · speaking", "› 2,200+ tests passed ✓"]
    cyc = 9
    term = []
    for i, s in enumerate(lines):
        vals = ";".join("1" if j == i else "0" for j in range(3)) + (";1" if i == 0 else ";0")
        term.append(f'<text x="92" y="352" font-family="{MONO}" font-size="17" fill="{LAV}" opacity="{1 if i == 0 else 0}">'
                    f'{t(s)}<animate attributeName="opacity" values="{vals}" calcMode="discrete" dur="{cyc}s" repeatCount="indefinite"/></text>')

    body = f"""<defs>{defs_common()}
  <radialGradient id="glow" cx="{cx/W}" cy="{cy/H}" r=".45">
    <stop offset="0" stop-color="{VIO}" stop-opacity=".55"/><stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx=".08" cy="1" r=".6">
    <stop offset="0" stop-color="{TUR}" stop-opacity=".16"/><stop offset="1" stop-color="{TUR}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="core">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#e9d5ff"/>
    <stop offset=".75" stop-color="{VIO}" stop-opacity=".7"/><stop offset="1" stop-color="{VIO}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="26"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#girih)" opacity=".06"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  <rect width="{W}" height="{H}" fill="url(#glow2)"/>
  {''.join(stars)}
  <text x="72" y="118" font-family="{MONO}" font-size="14" letter-spacing="4" fill="{TUR}">
    <tspan>●<animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></tspan> SYSTEM ONLINE · UZBEKISTAN</text>
  <text x="66" y="210" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="3" fill="url(#ink)">SHOKHZOD</text>
  <text x="72" y="256" font-family="{SANS}" font-size="26" font-weight="600" fill="{LAV}">AI Engineer</text>
  <text x="72" y="290" font-family="{SANS}" font-size="18" fill="{MUTED}">Voice assistants · Telegram bots · Windows software — in Uzbek</text>
  <rect x="72" y="324" width="470" height="44" rx="10" fill="#000" fill-opacity=".35" stroke="{VIO}" stroke-opacity=".45"/>
  {''.join(term)}
  <g transform="translate({cx} {cy})">
    <circle r="190" fill="none" stroke="{IND}" stroke-opacity=".18"/>
    <circle r="150" fill="none" stroke="{LAV}" stroke-opacity=".35" stroke-dasharray="2 9">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="60s" repeatCount="indefinite"/></circle>
    <circle r="132" fill="none" stroke="{VIO}" stroke-width="2" stroke-opacity=".7" stroke-dasharray="70 18 8 18">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="26s" repeatCount="indefinite"/></circle>
    <circle r="112" fill="none" stroke="{TUR}" stroke-opacity=".5" stroke-dasharray="1 5"/>
    {''.join(bars)}
    <circle r="60" fill="none" stroke="{TUR}" stroke-width="1.5">
      <animate attributeName="stroke-opacity" values=".2;.9;.2" dur="2.4s" repeatCount="indefinite"/></circle>
    <circle r="46" fill="url(#core)"><animate attributeName="r" values="40;50;40" dur="2.4s" repeatCount="indefinite"/></circle>
    {star8(0, 0, 13, fill="none", stroke="#ffffff", sw=1.2, extra='opacity=".85"')}
    {lab}
  </g>
  <rect y="{H-3}" width="{W}" height="3" fill="url(#rule)"/>
</g>"""
    write("header.svg", svg(W, H, body, "Shokhzod — AI Engineer"))


# ---------------------------------------------------------------- section titles
def section(name, num, title, sub):
    W, H = 1200, 86
    tw = len(title) * 17.5 + 140
    body = f"""<defs>{defs_common()}</defs>
  <text x="4" y="50" font-family="{MONO}" font-size="16" letter-spacing="2" fill="{TUR}">// {num}</text>
  <text x="70" y="52" font-family="{SANS}" font-size="30" font-weight="700" letter-spacing="1" fill="url(#ink)">{t(title)}</text>
  <text x="72" y="76" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{DIM}">{t(sub)}</text>
  <rect x="{tw:.0f}" y="42" width="{W - tw - 40:.0f}" height="1.5" fill="url(#rule)"/>
  {star8(W - 22, 43, 9, stroke=VIO, sw=1.4)}
  <circle cx="{W-22}" cy="43" r="2.5" fill="{TUR}"><animate attributeName="opacity" values="1;.2;1" dur="2s" repeatCount="indefinite"/></circle>"""
    write(f"title-{name}.svg", svg(W, H, body, title))


# ---------------------------------------------------------------- about terminal
def about():
    W, H = 1200, 330
    rows = [
        ("$", "whoami", TUR),
        ("", "shokhzod — AI engineer from Uzbekistan", INK),
        ("$", "cat focus.txt", TUR),
        ("", "Voice assistants that speak natural Uzbek", LAV),
        ("", "Telegram bots powered by Google Gemini", LAV),
        ("", "Windows desktop software, from idea to installer", LAV),
        ("$", "pytest --all-projects", TUR),
        ("", "2,200+ tests passing · fully offline  ✓", "#86efac"),
        ("$", "echo $OPEN_TO", TUR),
        ("", "AI engineering roles · freelance · Uzbek language technology", INK),
    ]
    out = []
    y = 92
    for i, (p, s, col) in enumerate(rows):
        begin = 0.35 * i
        pre = f'<tspan fill="{VIO}">{p} </tspan>' if p else '<tspan fill="#4b4870">  </tspan>'
        out.append(f'<text x="44" y="{y}" font-family="{MONO}" font-size="17" fill="{col}">{pre}{t(s)}</text>')
        y += 23
    body = f"""<defs>{defs_common()}<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#girih)" opacity=".04"/>
  <rect width="{W}" height="44" fill="#000" fill-opacity=".35"/>
  <circle cx="30" cy="22" r="6" fill="{VIO}"/><circle cx="52" cy="22" r="6" fill="{IND}"/><circle cx="74" cy="22" r="6" fill="{TUR}"/>
  <text x="{W/2}" y="27" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{DIM}">shokhzod@jarvis: ~</text>
  {''.join(out)}
  <rect x="44" y="{y-15}" width="10" height="18" fill="{TUR}">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
  {star8(1080, 190, 70, stroke=VIO, sw=1, extra='opacity=".18"')}
  {star8(1080, 190, 40, stroke=TUR, sw=1, extra='opacity=".25"')}
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="url(#edge)" stroke-width="1.5"/>"""
    write("about.svg", svg(W, H, body, "About Shokhzod"))


# ---------------------------------------------------------------- AI pipeline
def pipeline():
    W, H = 1200, 270
    nodes = [
        ("MIC", "You speak", "audio stays on the PC"),
        ("WAKE WORD", "«Xey Jarvis»", "own ONNX model"),
        ("SPEECH → TEXT", "Gemini", "+ Vosk offline fallback"),
        ("BRAIN", "Gemini + tools", "memory · search · PC"),
        ("VOICE", "edge-tts", "parallel chunks"),
    ]
    nw, gap = 184, 44
    x0 = (W - (len(nodes) * nw + (len(nodes) - 1) * gap)) / 2
    y = 70
    parts = []
    for i, (k, a, b) in enumerate(nodes):
        x = x0 + i * (nw + gap)
        parts.append(f"""<g>
  <rect x="{x:.0f}" y="{y}" width="{nw}" height="120" rx="16" fill="#0e0a22" stroke="url(#edge)" stroke-width="1.4"/>
  <text x="{x+nw/2:.0f}" y="{y+32}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2.5" fill="{TUR}">{t(k)}</text>
  <text x="{x+nw/2:.0f}" y="{y+68}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="{INK}">{t(a)}</text>
  <text x="{x+nw/2:.0f}" y="{y+94}" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{t(b)}</text>
  <rect x="{x:.0f}" y="{y}" width="{nw}" height="120" rx="16" fill="{VIO}" opacity="0">
    <animate attributeName="opacity" values="0;.14;0;0" keyTimes="0;.1;.2;1" dur="5s" begin="{i*0.9:.1f}s" repeatCount="indefinite"/></rect>
</g>""")
        if i < len(nodes) - 1:
            ax = x + nw + 6
            parts.append(f'<path d="M{ax:.0f} {y+60}H{ax+gap-12:.0f}" stroke="{VIO}" stroke-width="1.5" stroke-dasharray="3 4" opacity=".7"/>'
                         f'<path d="M{ax+gap-18:.0f} {y+54}L{ax+gap-11:.0f} {y+60}L{ax+gap-18:.0f} {y+66}" fill="none" stroke="{VIO}" stroke-width="1.5"/>')
    xs, xe = x0 + 20, x0 + len(nodes) * nw + (len(nodes) - 1) * gap - 20
    pulse = (f'<circle r="5" fill="{TUR}"><animateMotion path="M{xs:.0f} {y+130}H{xe:.0f}" dur="4.5s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.05;.9;1" dur="4.5s" repeatCount="indefinite"/></circle>')
    body = f"""<defs>{defs_common()}<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#girih)" opacity=".04"/>
  <text x="{W/2}" y="42" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{DIM}">HOW JARVIS HEARS YOU — A VOICE PIPELINE IN UZBEK</text>
  {''.join(parts)}
  <rect x="{xs:.0f}" y="{y+129}" width="{xe-xs:.0f}" height="1.5" fill="url(#rule)" opacity=".7"/>
  {pulse}
  <text x="{W/2}" y="{H-22}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{MUTED}">Answers start fast · it never stays silent · risky actions always ask for confirmation</text>
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="url(#edge)" stroke-width="1.5"/>"""
    write("ai-pipeline.svg", svg(W, H, body, "Jarvis voice pipeline"))


# ---------------------------------------------------------------- impact strip
def impact():
    W, H = 1200, 150
    cells = [("2,200+", "automated tests"), ("4", "products built end to end"),
             ("~1 s", "for a 17 MB Word file"), ("0 bytes", "of audio sent before the wake word")]
    cw = W / 4
    parts = []
    for i, (n, l) in enumerate(cells):
        cx = cw * i + cw / 2
        parts.append(f'<g>'
                     f'<text x="{cx:.0f}" y="76" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="800" fill="url(#ink)">{t(n)}</text>'
                     f'<text x="{cx:.0f}" y="108" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{MUTED}">{t(l)}</text></g>')
        if i:
            parts.append(f'<rect x="{cw*i:.0f}" y="34" width="1" height="82" fill="{VIO}" opacity=".35"/>')
    body = f"""<defs>{defs_common()}<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#girih)" opacity=".05"/>{''.join(parts)}</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="url(#edge)" stroke-width="1.5"/>"""
    write("impact.svg", svg(W, H, body, "Impact in numbers"))


# ---------------------------------------------------------------- project cards
def chips(items, x, y):
    out = []
    for s in items:
        w = len(s) * 7.6 + 22
        out.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{VIO}" fill-opacity=".12" stroke="{VIO}" stroke-opacity=".45"/>'
                   f'<text x="{x+w/2:.0f}" y="{y+17.5}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{LAV}">{t(s)}</text>')
        x += w + 8
    return "".join(out)


def vis_wave(x, y):
    out = []
    for i in range(18):
        h = [10, 26, 40, 18, 34, 46, 22, 38, 14, 30, 44, 20, 36, 12, 28, 42, 16, 24][i]
        bx = x + i * 9
        vals = f"{h};{max(6, h//3)};{h+8};{h}"
        out.append(f'<rect x="{bx}" y="{y-h/2:.0f}" width="5" height="{h}" rx="2.5" fill="{TUR if i % 4 == 0 else VIO}">'
                   f'<animate attributeName="height" values="{vals}" dur="{1.2+(i%5)*.17:.2f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="y" values="{y-h/2:.0f};{y-max(6,h//3)/2:.0f};{y-(h+8)/2:.0f};{y-h/2:.0f}" dur="{1.2+(i%5)*.17:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(out)


def vis_chat(x, y):
    return f"""<rect x="{x}" y="{y-40}" width="120" height="34" rx="14" fill="{IND}" fill-opacity=".25" stroke="{IND}" stroke-opacity=".6"/>
<rect x="{x+12}" y="{y-28}" width="70" height="4" rx="2" fill="{LAV}" opacity=".7"/><rect x="{x+12}" y="{y-19}" width="46" height="4" rx="2" fill="{LAV}" opacity=".5"/>
<rect x="{x+56}" y="{y+2}" width="104" height="34" rx="14" fill="{VIO}" fill-opacity=".3" stroke="{VIO}" stroke-opacity=".7"/>
{''.join(f'<circle cx="{x+84+j*16}" cy="{y+19}" r="4" fill="{LAV}"><animate attributeName="opacity" values=".2;1;.2" dur="1.2s" begin="{j*.2:.1f}s" repeatCount="indefinite"/></circle>' for j in range(3))}
<text x="{x+124}" y="{y+24}" font-family="{MONO}" font-size="11" fill="{TUR}">✓✓</text>"""


def vis_cycle(x, y, pairs, size=30):
    n = len(pairs)
    dur = n * 2.0
    out = []
    for i, s in enumerate(pairs):
        vals = ";".join("1" if j == i else "0" for j in range(n)) + (";1" if i == 0 else ";0")
        out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{SANS}" font-size="{size}" font-weight="700" fill="url(#ink)" opacity="{1 if i == 0 else 0}">{t(s)}'
                   f'<animate attributeName="opacity" values="{vals}" calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/></text>')
    return "".join(out)


def card(name, num, tag, status, title, l1, l2, metric, mlabel, chip_items, vis):
    W, H = 580, 330
    sw = len(status) * 7.4 + 34
    body = f"""<defs>{defs_common()}
  <radialGradient id="g" cx="1" cy="0" r=".9"><stop offset="0" stop-color="{VIO}" stop-opacity=".35"/><stop offset="1" stop-color="{VIO}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <rect x="330" width="250" height="160" fill="url(#girih)" opacity=".07"/>
  <text x="32" y="46" font-family="{MONO}" font-size="12.5" letter-spacing="2.5" fill="{TUR}">{num} · {t(tag)}</text>
  <rect x="{W-32-sw:.0f}" y="28" width="{sw:.0f}" height="26" rx="13" fill="#000" fill-opacity=".35" stroke="{LAV}" stroke-opacity=".35"/>
  <circle cx="{W-32-sw+14:.0f}" cy="41" r="3.5" fill="{TUR}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
  <text x="{W-32-sw+24:.0f}" y="45.5" font-family="{MONO}" font-size="11.5" letter-spacing="1.5" fill="{LAV}">{t(status)}</text>
  <text x="30" y="104" font-family="{SANS}" font-size="34" font-weight="800" fill="url(#ink)">{t(title)}</text>
  <text x="32" y="140" font-family="{SANS}" font-size="16" fill="{MUTED}">{t(l1)}</text>
  <text x="32" y="164" font-family="{SANS}" font-size="16" fill="{MUTED}">{t(l2)}</text>
  <text x="30" y="232" font-family="{SANS}" font-size="46" font-weight="800" fill="{INK}">{t(metric)}</text>
  <text x="33" y="256" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{DIM}">{t(mlabel.upper())}</text>
  {vis}
  {chips(chip_items, 32, 280)}
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="none" stroke="url(#edge)" stroke-width="1.5"/>"""
    write(f"card-{name}.svg", svg(W, H, body, title))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 230
    bars = []
    n = 90
    for i in range(n):
        x = 60 + i * (W - 120) / (n - 1)
        env = math.sin(math.pi * i / (n - 1)) ** 2
        h = 4 + env * random.randint(16, 60)
        lo = 4 + env * 8
        dur = random.uniform(1.2, 2.4)
        y0 = 70
        bars.append(f'<rect x="{x:.1f}" y="{y0-h/2:.1f}" width="4" height="{h:.0f}" rx="2" fill="{TUR if i % 7 == 0 else VIO}" opacity="{.35+.6*env:.2f}">'
                    f'<animate attributeName="height" values="{h:.0f};{lo:.0f};{h:.0f}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="y" values="{y0-h/2:.1f};{y0-lo/2:.1f};{y0-h/2:.1f}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    body = f"""<defs>{defs_common()}<clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#girih)" opacity=".05"/>
  <rect width="{W}" height="3" fill="url(#rule)"/>
  {''.join(bars)}
  {star8(W/2, 140, 11, stroke=TUR, sw=1.4)}
  <text x="{W/2}" y="186" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="600" fill="url(#ink)">Build it. Test it. Ship it — in Uzbek.</text>
  <text x="{W/2}" y="212" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{DIM}">— END OF TRANSMISSION —</text>
</g>"""
    write("footer.svg", svg(W, H, body, "Build it. Test it. Ship it — in Uzbek."))


if __name__ == "__main__":
    header()
    about()
    pipeline()
    impact()
    for args in [
        ("about", "01", "About", "WHOAMI"),
        ("impact", "02", "Impact", "NUMBERS THAT MATTER"),
        ("projects", "03", "Featured Projects", "BUILT END TO END"),
        ("ai", "04", "AI / ML", "VOICE · LANGUAGE · LLMS"),
        ("stack", "05", "Tech Stack", "TOOLS I SHIP WITH"),
        ("analytics", "06", "GitHub Activity", "LIVE FROM GITHUB"),
        ("focus", "07", "Current Focus", "WHAT'S NEXT"),
        ("connect", "08", "Connect", "SAY SALOM"),
    ]:
        section(*args)
    card("jarvis", "01", "VOICE AI", "PRIVATE", "Jarvis",
         "Personal AI voice assistant for Windows and Telegram.",
         "Custom wake word «Xey Jarvis», natural Uzbek speech.",
         "1,700+", "offline automated tests",
         ["Python", "Gemini", "ONNX", "Vosk", "PySide6", "aiogram"], vis_wave(380, 222))
    card("mytelegram", "02", "DESKTOP CLIENT", "PRIVATE", "MyTelegram",
         "A Telegram client for Windows, built from scratch",
         "on TDLib. Uzbek UI, DPAPI-encrypted storage.",
         "80+", "offline automated tests",
         ["Python", "TDLib", "PySide6", "Windows API"], vis_chat(380, 222))
    card("alifbo", "03", "LANGUAGE TECH", "OPEN SOURCE · MIT", "Yangi Alifbo",
         "Converts Uzbek text into the new alphabet.",
         "A 17 MB Word file in about 1 second, fully offline.",
         "50+", "end-to-end tests",
         ["C#", ".NET", "WebView2", "JavaScript", "HTML"],
         vis_cycle(460, 236, ["Oʻ → Ö", "Gʻ → Ğ", "Sh → Ş", "Ch → Ç"], 34))
    card("tutor", "04", "EDTECH BOT", "TELEGRAM BOT", "AI Russian Tutor",
         "Helps Uzbek speakers learn Russian on Telegram.",
         "Translation, grammar checks, 128 quizzes, audio.",
         "400+", "automated tests",
         ["Python", "aiogram 3", "Gemini", "SQLite", "edge-tts"],
         vis_cycle(460, 236, ["иду", "еду", "лечу"], 34))
    footer()
