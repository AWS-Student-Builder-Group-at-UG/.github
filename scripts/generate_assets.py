"""Generate custom animated SVGs (dark & light) for the AWS Student Builder Group at UG
organization profile README (.github/profile/README.md).

Design synthesis:
- Modular dark/light animated SVG architecture inspired by Dass-19/scripts/generate_assets.py
- Official AWS Builder design tool visual system (awsbuildercommunitydesign.manyone.com):
  Hairline structural grid, dashed pills, 5x5 pixel mosaic mark, geometric glyph tiles,
  and the exact Builder palette:
    Green #6EE750 | Blue #0578FF | Purple #B052FF | Pink #FF4D8B | Orange #FF6200
- Official AWS SBG microchip icon (#161d26 / #42b4ff) preserved unmodified from clubUG.

Zero external dependencies. Run:
    python scripts/generate_assets.py
"""

from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
SCRIPTS_DIR = Path(__file__).resolve().parent


def img_data_uri(filename: str) -> str:
    img_path = SCRIPTS_DIR / filename
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    mime = "image/jpeg" if img_path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
    return f"data:{mime};base64,{b64}"

FONT = "'SF Mono', 'Fira Code', 'Cascadia Code', ui-monospace, Menlo, Consolas, monospace"
FONT_SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"

# Official AWS Builder Design Tool Palette (from clubUG/frontend/src/constants/colors.js)
BUILDER = {
    "orange": "#FF6200",
    "green": "#6EE750",
    "blue": "#0578FF",
    "purple": "#B052FF",
    "pink": "#FF4D8B",
    "orange_dark": "#A6360D",
    "green_dark": "#3B4400",
    "blue_dark": "#013357",
    "purple_dark": "#580E98",
    "pink_dark": "#8F0A3E",
    "ug_blue": "#0F47AD",
}

THEMES = {
    "dark": {
        "card_bg": "#000000",
        "surface": "#0A0C12",
        "border": "#2D3340",
        "border_soft": "#1C212B",
        "grid_line": "#13161E",
        "dot": "#252B36",
        "text": "#FFFFFF",
        "subtext": "#D1D5DB",
        "muted": "#9CA3AF",
        "dim": "#6B7280",
        "tag_bg": "#0E1118",
        "tag_border": "#2D3340",
        "tag_text": "#CBD5E1",
        "bar_track": "#171B24",
        "orange": "#FF6200",
        "green": "#6EE750",
        "blue": "#3894FF",
        "purple": "#C075FF",
        "pink": "#FF5C96",
        "ug_blue": "#3B82F6",
    },
    "light": {
        "card_bg": "#FFFFFF",
        "surface": "#F6F7FA",
        "border": "#CBD5E1",
        "border_soft": "#E2E8F0",
        "grid_line": "#EFF2F7",
        "dot": "#D8DEE8",
        "text": "#0F172A",
        "subtext": "#334155",
        "muted": "#475569",
        "dim": "#64748B",
        "tag_bg": "#F8FAFC",
        "tag_border": "#CBD5E1",
        "tag_text": "#334155",
        "bar_track": "#E2E8F0",
        "orange": "#D94F00",
        "green": "#2E8B1B",
        "blue": "#0560CC",
        "purple": "#8329D4",
        "pink": "#CC2161",
        "ug_blue": "#0F47AD",
    },
}

KPI_DATA = [
    ("+200", "ESTUDIANTES GUIADOS", "blue"),
    ("9", "EVENTOS ORGANIZADOS", "orange"),
    ("7", "EVENTOS APOYADOS", "green"),
    ("8", "BADGES CREDLY", "purple"),
]

RECENT_EVENTS = [
    ("DIC '26", "Document Modeling con DocumentDB", "orange"),
    ("NOV '26", "Deep Dive: Building on AWS", "blue"),
    ("2026", "Serverless API con DynamoDB", "green"),
    ("2026", "Student Community Day Cuenca", "purple"),
    ("2026", "AWS Community Day Ecuador", "pink"),
]

FOCUS_AREAS = [
    ("CLOUD & SERVERLESS", 94, "blue"),
    ("IA · BEDROCK & AGENTES", 88, "purple"),
    ("CERTIFICACIONES AWS", 86, "orange"),
    ("BASES DE DATOS NOSQL", 78, "green"),
    ("OPEN SOURCE & DEVTOOLS", 92, "pink"),
]

PILLARS = [
    {
        "num": "01",
        "accent": "blue",
        "glyph": "arch",
        "title": "Hands-On Labs",
        "tags": ["aws-console", "simulaciones", "sin-costo"],
        "desc": "Práctica técnica directa en la consola de AWS y laboratorios interactivos guiados paso a paso.",
    },
    {
        "num": "02",
        "accent": "purple",
        "glyph": "ring",
        "title": "Certificaciones",
        "tags": ["study-jams", "simulacros", "vouchers"],
        "desc": "Rutas de estudio, microcredenciales y asesoría para alcanzar certificaciones oficiales de AWS.",
    },
    {
        "num": "03",
        "accent": "green",
        "glyph": "cross",
        "title": "Networking",
        "tags": ["aws-heroes", "builders", "industria"],
        "desc": "Conexión directa con AWS Heroes, Community Builders y profesionales del ecosistema tech.",
    },
    {
        "num": "04",
        "accent": "orange",
        "glyph": "sparkle",
        "title": "Innovación",
        "tags": ["serverless", "bedrock", "contenedores"],
        "desc": "Desarrollo colaborativo de arquitecturas modernas, IA generativa y prototipos open source.",
    },
]

ADVISOR = {
    "initials": "MB",
    "name": "Dr. Miguel Botto-Tobar, Ph.D.",
    "role": "Faculty Advisor · Mención de Honor · Director CDIA (FCMF)",
}

TEAM_MEMBERS = [
    ("MB", "Magno Barco", "AWS SBG Leader", "Lambda · Architecture", "LEAD", "orange"),
    ("KE", "Kristel Echeverría", "Event Coordinator", "Bedrock · SageMaker", "EVENTS", "purple"),
    ("DS", "Daniel Suárez", "Technical Lead", "Amazon Bedrock", "TECH", "blue"),
    ("KP", "Kathia Parrales", "Director of Marketing", "Amazon EventBridge", "MEDIA", "pink"),
    ("FB", "Fernando Baque", "Technical Advisor", "IAM · CloudWatch", "TECH", "green"),
    ("IL", "Ian López", "Director of Events", "Amplify · DynamoDB", "EVENTS", "blue"),
    ("AC", "Allison Castro", "Operations & Data Lead", "S3 · CloudFront", "OPS", "orange"),
    ("DP", "Daniela Pincay", "Community Outreach", "SES · AWS Educate", "MEDIA", "purple"),
    ("PR", "Paul Rizo", "Cloud Club Captain · Speaker", "CloudFormation · EC2", "FOUNDER", "green"),
]

RESOURCES_GRID = [
    {
        "idx": "01",
        "accent": "blue",
        "title": "PORTAL & STUDENT REWARDS",
        "items": ["aws-sbg-ug.tech", "/rewards", "guía paso a paso", "checklist", "cursos recomendados"],
    },
    {
        "idx": "02",
        "accent": "orange",
        "title": "OFICIAL DE AWS",
        "items": ["builder center", "skill builder", "certificaciones aws", "aws for students", "credly badges"],
    },
    {
        "idx": "03",
        "accent": "green",
        "title": "COMUNIDAD & REDES",
        "items": ["whatsapp", "meetup", "linkedin", "instagram", "tiktok", "youtube"],
    },
    {
        "idx": "04",
        "accent": "purple",
        "title": "CÓMO PARTICIPAR",
        "items": ["explorar repos", "asistir a meetups", "study jams", "abrir issues", "pull requests"],
    },
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def write_svg(name: str, content: str) -> None:
    (ASSETS / name).write_text(content.strip() + "\n", encoding="utf-8")


def hero_badges_bar(mode: str, border_soft: str) -> str:
    """Render Cloud Club (bronze/silver/gold) + SBG (leader/spark/ignite/surge/flare) badges."""
    out = []
    # Cloud Club heptagons (36x36)
    x = 220
    for name in ("badge_bronze", "badge_silver", "badge_gold"):
        out.append(f'<image href="{img_data_uri(name + ".png")}" x="{x}" y="252" width="36" height="36"/>')
        x += 41
    # Subtle divider between eras
    x += 4
    out.append(f'<line x1="{x}" y1="258" x2="{x}" y2="282" stroke="{border_soft}" stroke-width="1"/>')
    x += 12
    # SBG square pixel badges (32x32 with subtle border)
    for idx, name in enumerate(("badge_leader", "badge_spark", "badge_ignite", "badge_surge", "badge_flare")):
        cid = f"sbgb-{mode}-{idx}"
        out.append(
            f'<clipPath id="{cid}"><rect x="{x}" y="254" width="32" height="32" rx="3"/></clipPath>'
            f'<image href="{img_data_uri(name + ".png")}" x="{x}" y="254" width="32" height="32" clip-path="url(#{cid})"/>'
            f'<rect x="{x}" y="254" width="32" height="32" rx="3" fill="none" stroke="{border_soft}" stroke-width="0.8"/>'
        )
        x += 38
    return "\n  ".join(out)


# Official untouchable AWS SBG Chip Icon (#161d26 / #42b4ff from clubUG/frontend/public/images/aws_ug_chip.svg)
def aws_chip_svg(x: float, y: float, size: float) -> str:
    scale = size / 400.0
    return f"""
  <g transform="translate({x:.1f}, {y:.1f}) scale({scale:.4f})">
    <rect width="400" height="400" rx="32" fill="#161d26"/>
    <g transform="translate(56, 56)" fill="#42b4ff">
      <rect x="64" y="0" width="32" height="32"/>
      <rect x="128" y="0" width="32" height="32"/>
      <rect x="192" y="0" width="32" height="32"/>
      <rect x="64" y="32" width="160" height="32"/>
      <rect x="32" y="64" width="32" height="160"/>
      <rect x="0" y="64" width="32" height="32"/>
      <rect x="0" y="128" width="32" height="32"/>
      <rect x="0" y="192" width="32" height="32"/>
      <rect x="224" y="64" width="32" height="160"/>
      <rect x="256" y="64" width="32" height="32"/>
      <rect x="256" y="128" width="32" height="32"/>
      <rect x="256" y="192" width="32" height="32"/>
      <rect x="64" y="224" width="160" height="32"/>
      <rect x="64" y="256" width="32" height="32"/>
      <rect x="128" y="256" width="32" height="32"/>
      <rect x="192" y="256" width="32" height="32"/>
    </g>
  </g>"""


# Authentic AWS Builder Design Tool geometric glyph tile
def glyph_tile(kind: str, x: float, y: float, w: float, h: float, bg: str) -> str:
    cx = x + w / 2.0
    cy = y + h / 2.0
    s = min(w, h)
    if kind == "sparkle":
        r = s * 0.34
        ir = s * 0.05
        shape = (
            f'<path d="M {cx:.1f} {cy - r:.1f} '
            f'Q {cx + ir:.1f} {cy - ir:.1f} {cx + r:.1f} {cy:.1f} '
            f'Q {cx + ir:.1f} {cy + ir:.1f} {cx:.1f} {cy + r:.1f} '
            f'Q {cx - ir:.1f} {cy + ir:.1f} {cx - r:.1f} {cy:.1f} '
            f'Q {cx - ir:.1f} {cy - ir:.1f} {cx:.1f} {cy - r:.1f} Z" fill="#000000"/>'
        )
    elif kind == "arch":
        aw = s * 0.56
        x0 = cx - aw / 2.0
        y0 = cy - aw / 2.0
        t = aw * 0.42
        shape = (
            f'<path d="M {x0:.1f} {y0 + aw:.1f} '
            f'L {x0:.1f} {y0 + aw * 0.65:.1f} '
            f'A {aw * 0.65:.1f} {aw * 0.65:.1f} 0 0 1 {x0 + aw * 0.65:.1f} {y0:.1f} '
            f'L {x0 + aw:.1f} {y0:.1f} '
            f'L {x0 + aw:.1f} {y0 + t:.1f} '
            f'L {x0 + aw * 0.65:.1f} {y0 + t:.1f} '
            f'A {aw * 0.65 - t:.1f} {aw * 0.65 - t:.1f} 0 0 0 {x0 + t:.1f} {y0 + aw * 0.65:.1f} '
            f'L {x0 + t:.1f} {y0 + aw:.1f} Z" fill="#000000"/>'
        )
    elif kind == "ring":
        shape = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * 0.31:.1f}" fill="#000000"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * 0.125:.1f}" fill="{bg}"/>'
        )
    elif kind == "cross":
        r = s * 0.165
        d = s * 0.195
        shape = (
            f'<rect x="{cx - s * 0.30:.1f}" y="{cy - s * 0.30:.1f}" '
            f'width="{s * 0.60:.1f}" height="{s * 0.60:.1f}" rx="{s * 0.16:.1f}" fill="#000000"/>'
            f'<circle cx="{cx - d * 1.15:.1f}" cy="{cy:.1f}" r="{r * 0.62:.1f}" fill="{bg}"/>'
            f'<circle cx="{cx + d * 1.15:.1f}" cy="{cy:.1f}" r="{r * 0.62:.1f}" fill="{bg}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy - d * 1.15:.1f}" r="{r * 0.62:.1f}" fill="{bg}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + d * 1.15:.1f}" r="{r * 0.62:.1f}" fill="{bg}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{s * 0.085:.1f}" fill="{bg}"/>'
        )
    else:  # dots3
        dr = s * 0.13
        shape = (
            f'<circle cx="{cx:.1f}" cy="{cy - s * 0.16:.1f}" r="{dr:.1f}" fill="#000000"/>'
            f'<circle cx="{cx - s * 0.19:.1f}" cy="{cy + s * 0.15:.1f}" r="{dr:.1f}" fill="#000000"/>'
            f'<circle cx="{cx + s * 0.19:.1f}" cy="{cy + s * 0.15:.1f}" r="{dr:.1f}" fill="#000000"/>'
        )
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{bg}"/>{shape}'


# Exact 5x5 SBG·UG Pixel Mosaic Mark from org avatar / Builder design tool
def mosaic_mark(x: float, y: float, size: float, label: str = "SBG·UG") -> str:
    c = size / 5.0
    row2 = (
        [BUILDER["orange_dark"], "#000000", "#000000", "#000000", BUILDER["pink_dark"]]
        if label
        else [BUILDER["orange_dark"], BUILDER["green"], BUILDER["blue_dark"], BUILDER["purple"], BUILDER["pink_dark"]]
    )
    rows = [
        [BUILDER["orange_dark"], BUILDER["green"], BUILDER["blue_dark"], BUILDER["purple"], BUILDER["pink_dark"]],
        [BUILDER["orange"], BUILDER["green_dark"], BUILDER["blue"], BUILDER["purple_dark"], BUILDER["pink"]],
        row2,
        [BUILDER["orange"], BUILDER["green_dark"], BUILDER["blue"], BUILDER["purple_dark"], BUILDER["pink"]],
        [BUILDER["orange_dark"], BUILDER["green"], BUILDER["blue_dark"], BUILDER["purple"], BUILDER["pink_dark"]],
    ]
    rects = []
    for r_idx, row in enumerate(rows):
        for c_idx, color in enumerate(row):
            rects.append(
                f'<rect x="{c_idx * c:.1f}" y="{r_idx * c:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{color}"/>'
            )
    text_el = ""
    if label:
        fs = max(11.0, size * 0.105)
        text_el = (
            f'<rect x="{c:.1f}" y="{2 * c:.1f}" width="{3 * c:.1f}" height="{c:.1f}" fill="#000000"/>'
            f'<text x="{size / 2:.1f}" y="{2.5 * c + fs * 0.35:.1f}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="{fs:.1f}" font-weight="700" fill="#FFFFFF" letter-spacing="0.4">{esc(label)}</text>'
        )
    return f'<g transform="translate({x:.1f}, {y:.1f})">{"".join(rects)}{text_el}</g>'


def builder_stripe(x: float, y: float, total_w: float, h: float, animated: bool = True) -> str:
    seg_w = total_w / 5.0
    colors = [BUILDER["orange"], BUILDER["green"], BUILDER["blue"], BUILDER["purple"], BUILDER["pink"]]
    out = []
    for i, col in enumerate(colors):
        cls = f' class="seg seg-{i}"' if animated else ""
        out.append(f'<rect{cls} x="{x + i * seg_w:.1f}" y="{y:.1f}" width="{seg_w:.1f}" height="{h:.1f}" fill="{col}"/>')
    return "".join(out)


# ---------------------------------------------------------------------------
# 1. HERO (Architectural Builder Grid + Mosaic + Chip + Animated Glyphs)
# ---------------------------------------------------------------------------
def build_hero(mode: str) -> str:
    t = THEMES[mode]
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 286" width="880" height="286" role="img" aria-label="AWS Student Builder Group — Universidad de Guayaquil" font-family="{FONT}">
  <defs>
    <style>
      .seg-0 {{ animation: segGlow 4.5s ease-in-out infinite 0.00s; }}
      .seg-1 {{ animation: segGlow 4.5s ease-in-out infinite 0.25s; }}
      .seg-2 {{ animation: segGlow 4.5s ease-in-out infinite 0.50s; }}
      .seg-3 {{ animation: segGlow 4.5s ease-in-out infinite 0.75s; }}
      .seg-4 {{ animation: segGlow 4.5s ease-in-out infinite 1.00s; }}
      @keyframes segGlow {{
        0%, 100% {{ opacity: 0.74; }}
        25%      {{ opacity: 1.00; }}
        55%      {{ opacity: 0.74; }}
      }}
      .sheen {{ animation: sweep 5.8s ease-in-out infinite; }}
      @keyframes sweep {{
        0%, 58%  {{ transform: translateX(-160px); opacity: 0; }}
        72%      {{ opacity: 0.30; }}
        92%      {{ transform: translateX(220px); opacity: 0; }}
        100%     {{ transform: translateX(220px); opacity: 0; }}
      }}
      .cursor {{ animation: blink 1.15s step-end infinite; }}
      @keyframes blink {{
        0%, 49%  {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @media (prefers-reduced-motion: reduce) {{
        .seg-0, .seg-1, .seg-2, .seg-3, .seg-4, .sheen, .cursor {{ animation: none; }}
      }}
    </style>

    <pattern id="h-grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid_line']}" stroke-width="1"/>
    </pattern>
    <pattern id="h-dots-{mode}" width="14" height="14" patternUnits="userSpaceOnUse">
      <circle cx="7" cy="7" r="0.9" fill="{t['dot']}"/>
    </pattern>
    <clipPath id="mosaic-clip-{mode}">
      <rect x="668" y="54" width="126" height="126"/>
    </clipPath>
    <linearGradient id="sheen-g-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <g transform="translate(0, -22)">
  <!-- Main card canvas -->
  <rect x="20" y="30" width="840" height="270" fill="{t['card_bg']}"/>
  <rect x="20" y="30" width="840" height="270" fill="url(#h-grid-{mode})"/>
  <rect x="602" y="30" width="258" height="172" fill="url(#h-dots-{mode})"/>

  <!-- Structural hairline grid (AWS Builder design tool style) -->
  <rect x="20" y="30" width="840" height="270" fill="none" stroke="{t['border']}" stroke-width="1"/>
  <line x1="68" y1="30" x2="68" y2="246" stroke="{t['border']}" stroke-width="1"/>
  <line x1="602" y1="30" x2="602" y2="246" stroke="{t['border']}" stroke-width="1"/>
  <line x1="20" y1="246" x2="860" y2="246" stroke="{t['border']}" stroke-width="1"/>

  <!-- Corner crosshairs -->
  <g stroke="{t['dim']}" stroke-width="1">
    <line x1="594" y1="38" x2="594" y2="46"/><line x1="590" y1="42" x2="598" y2="42"/>
    <line x1="850" y1="38" x2="850" y2="46"/><line x1="846" y1="42" x2="854" y2="42"/>
  </g>

  <!-- Left zone: dashed Builder topic pill -->
  <rect x="92" y="64" width="242" height="24" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" stroke-dasharray="4 3"/>
  <text x="104" y="80" font-size="10.5"><tspan fill="{t['dim']}">$ </tspan><tspan fill="{t['green']}">aws sbg-ug --community</tspan></text>

  <!-- Left zone: Headline & tagline -->
  <text x="92" y="132" font-size="29" font-weight="700" fill="{t['text']}" letter-spacing="-0.6">AWS Student Builder Group</text>
  <text x="92" y="164" font-family="{FONT_SANS}" font-size="17.5" font-weight="500" fill="{t['subtext']}">Universidad de Guayaquil</text>
  <text x="92" y="206" font-size="11.2" fill="{t['blue']}" letter-spacing="0.4">&gt; <tspan fill="{t['text']}">building cloud talent in Ecuador</tspan><tspan class="cursor" fill="{t['orange']}">_</tspan></text>

  <!-- Right zone: Framed 5x5 SBG·UG Pixel Mosaic with animated sheen -->
  <rect x="660" y="46" width="142" height="142" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="1"/>
  {mosaic_mark(668, 54, 126, "SBG·UG")}
  <g clip-path="url(#mosaic-clip-{mode})">
    <polygon class="sheen" points="650,40 695,40 665,190 620,190" fill="url(#sheen-g-{mode})"/>
  </g>

  <!-- Right zone: 4 Official Builder Glyph Tiles -->
  {glyph_tile("sparkle", 602, 202, 64.5, 44, BUILDER["orange"])}
  {glyph_tile("cross", 666.5, 202, 64.5, 44, BUILDER["green"])}
  {glyph_tile("arch", 731, 202, 64.5, 44, BUILDER["blue"])}
  {glyph_tile("ring", 795.5, 202, 64.5, 44, BUILDER["purple"])}

  <!-- Bottom lockup bar: Brand evolution sequence (Cloud Club -> SBG Chip -> SBG Mosaic) -->
  <clipPath id="cc-clip-{mode}">
    <rect x="34" y="254" width="32" height="32" rx="4"/>
  </clipPath>
  <image href="{img_data_uri(f'cloud_club_{mode}.png')}" x="34" y="254" width="32" height="32" clip-path="url(#cc-clip-{mode})"/>
  <rect x="34" y="254" width="32" height="32" rx="4" fill="none" stroke="{t['border_soft']}" stroke-width="0.9"/>

  <text x="80" y="274" text-anchor="middle" font-size="11" fill="{t['dim']}">→</text>

  {aws_chip_svg(94, 254, 32)}

  <text x="140" y="274" text-anchor="middle" font-size="11" fill="{t['dim']}">→</text>

  {mosaic_mark(154, 254, 32, "")}
  <rect x="154" y="254" width="32" height="32" fill="none" stroke="{t['border_soft']}" stroke-width="0.9"/>

  <line x1="204" y1="256" x2="204" y2="284" stroke="{t['border_soft']}" stroke-width="1"/>

  {hero_badges_bar(mode, t['border_soft'])}

  <text x="840" y="274" text-anchor="end" font-size="11.5" font-weight="600" fill="{t['text']}">aws-sbg-ug.tech</text>

  <!-- Bottom animated 5-color Builder accent bar -->
  {builder_stripe(20, 294, 840, 6, animated=True)}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# 2. SECTION HEADERS (Dass-19 numbered architectural divider)
# ---------------------------------------------------------------------------
def build_section_header(num: str, label: str, path_hint: str, accent_key: str, mode: str) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 42" width="880" height="42" role="img" aria-label="{num} {esc(label)}" font-family="{FONT}">
  <defs>
    <style>
      .pulse {{ animation: numGlow 4.2s ease-in-out infinite; }}
      @keyframes numGlow {{
        0%, 100% {{ opacity: 0.78; }}
        50%      {{ opacity: 1.00; }}
      }}
      @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; }} }}
    </style>
  </defs>
  <text class="pulse" x="20" y="29" font-size="22" font-weight="700" fill="{accent}" letter-spacing="1">{num}</text>
  <text x="64" y="26" font-size="11" font-weight="700" fill="{t['text']}" letter-spacing="2.8">{esc(label)}</text>
  <line x1="290" y1="22" x2="725" y2="22" stroke="{t['border']}" stroke-width="0.9" stroke-dasharray="4 3"/>
  <text x="860" y="26" text-anchor="end" font-size="10" fill="{t['dim']}" letter-spacing="0.8">{esc(path_hint)}</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 3. IMPACT & ECOSYSTEM TELEMETRY (KPIs + Recent Events + Focus Meters)
# ---------------------------------------------------------------------------
def build_telemetry(mode: str) -> str:
    t = THEMES[mode]
    kpi_cards = []
    cw = 201.0
    gap = 12.0
    for i, (val, label, acc) in enumerate(KPI_DATA):
        x = 20.0 + i * (cw + gap)
        color = BUILDER[acc]
        txt_acc = t[acc]
        kpi_cards.append(
            f'<rect x="{x:.1f}" y="44" width="{cw:.1f}" height="80" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<rect x="{x:.1f}" y="44" width="{cw:.1f}" height="4" fill="{color}"/>'
            f'<text x="{x + 18:.1f}" y="90" font-size="30" font-weight="700" fill="{txt_acc}" letter-spacing="-0.5">{esc(val)}</text>'
            f'<text x="{x + 18:.1f}" y="110" font-size="8.8" fill="{t["muted"]}" letter-spacing="1.2">{esc(label)}</text>'
        )

    ev_rows = []
    for i, (date_lbl, title, acc) in enumerate(RECENT_EVENTS):
        y = 194 + i * 28
        ev_rows.append(
            f'<rect x="40" y="{y - 10}" width="60" height="16" fill="{t["surface"]}" stroke="{t["border_soft"]}" stroke-width="0.8" stroke-dasharray="3 2"/>'
            f'<text x="70" y="{y + 1}" text-anchor="middle" font-size="8.2" font-weight="600" fill="{t[acc]}" letter-spacing="0.5">{esc(date_lbl)}</text>'
            f'<text x="114" y="{y + 1.5}" font-size="10.2" fill="{t["subtext"]}">{esc(title)}</text>'
        )

    meter_rows = []
    for i, (label, pct, acc) in enumerate(FOCUS_AREAS):
        y = 194 + i * 28
        tx = 640
        tw = 196
        fw = tw * (pct / 100.0)
        delay = f"{i * 0.35:.2f}s"
        meter_rows.append(
            f'<text x="472" y="{y + 1.5}" font-size="9.0" fill="{t["muted"]}" letter-spacing="0.7">{esc(label)}</text>'
            f'<rect x="{tx}" y="{y - 6}" width="{tw}" height="8" fill="{t["bar_track"]}" stroke="{t["border_soft"]}" stroke-width="0.6"/>'
            f'<rect class="tbar" style="animation-delay:{delay}" x="{tx}" y="{y - 6}" width="{fw:.1f}" height="8" fill="{BUILDER[acc]}"/>'
        )

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 316" width="880" height="316" role="img" aria-label="Impacto y Ecosistema — AWS SBG UG" font-family="{FONT}">
  <defs>
    <style>
      .tbar {{ animation: barGlow 4.6s ease-in-out infinite; }}
      @keyframes barGlow {{
        0%, 100% {{ opacity: 0.80; }}
        35%      {{ opacity: 1.00; }}
        70%      {{ opacity: 0.80; }}
      }}
      @media (prefers-reduced-motion: reduce) {{ .tbar {{ animation: none; }} }}
    </style>
  </defs>

  <g transform="translate(0, -36)">
  {"".join(kpi_cards)}

  <!-- Left panel: Recent Events -->
  <rect x="20" y="140" width="408" height="200" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.9"/>
  <text x="40" y="164" font-size="9.5" font-weight="700" fill="{t['text']}" letter-spacing="1.8">EVENTOS DESTACADOS</text>
  <line x1="40" y1="174" x2="408" y2="174" stroke="{t['border_soft']}" stroke-width="0.75"/>
  {"".join(ev_rows)}

  <!-- Right panel: Focus Areas -->
  <rect x="452" y="140" width="408" height="200" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.9"/>
  <text x="472" y="164" font-size="9.5" font-weight="700" fill="{t['text']}" letter-spacing="1.8">ÁREAS DE ENFOQUE</text>
  <line x1="472" y1="174" x2="840" y2="174" stroke="{t['border_soft']}" stroke-width="0.75"/>
  {"".join(meter_rows)}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# 4. PILLAR CARDS (Modular numbered cards with official Builder Glyph Tiles)
# ---------------------------------------------------------------------------
def build_pillar_card(pillar: dict, mode: str, idx: int) -> str:
    t = THEMES[mode]
    bg_hex = BUILDER[pillar["accent"]]
    txt_acc = t[pillar["accent"]]
    delay = f"{idx * 0.45:.2f}s"

    pills_svg = []
    cursor_x = 840.0
    for tag in reversed(pillar["tags"]):
        w = max(56.0, len(tag) * 6.4 + 16.0)
        cursor_x -= w
        pills_svg.append(
            f'<rect x="{cursor_x:.1f}" y="20" width="{w:.1f}" height="19" '
            f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="0.7" stroke-dasharray="3 2"/>'
            f'<text x="{cursor_x + w / 2:.1f}" y="33" text-anchor="middle" font-size="8.8" '
            f'fill="{t["tag_text"]}" letter-spacing="0.2">{esc(tag)}</text>'
        )
        cursor_x -= 7.0

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 94" width="880" height="94" role="img" aria-label="{esc(pillar['title'])}" font-family="{FONT}">
  <defs>
    <style>
      .bar-glow {{ animation: cardPulse 4.6s ease-in-out infinite {delay}; }}
      @keyframes cardPulse {{
        0%, 100% {{ opacity: 0.65; }}
        30%      {{ opacity: 1.00; }}
        60%      {{ opacity: 0.65; }}
      }}
      @media (prefers-reduced-motion: reduce) {{ .bar-glow {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="20" y="6" width="840" height="80" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.8"/>
  <rect class="bar-glow" x="20" y="6" width="4" height="80" fill="{bg_hex}"/>

  <!-- Builder geometric glyph tile -->
  {glyph_tile(pillar['glyph'], 40, 22, 48, 48, bg_hex)}

  <!-- Number + Title + Description -->
  <text x="106" y="34" font-size="11" font-weight="700" fill="{txt_acc}" letter-spacing="1.2">{pillar['num']}</text>
  <text x="134" y="34" font-size="14.5" font-weight="700" fill="{t['text']}" letter-spacing="0.2">{esc(pillar['title'])}</text>
  {"".join(pills_svg)}
  <text x="106" y="60" font-size="10.4" fill="{t['muted']}" letter-spacing="0.1">{esc(pillar['desc'])}</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 5. CORE TEAM & FACULTY ADVISOR (Pure-vector architectural UI cards)
# ---------------------------------------------------------------------------
def build_team(mode: str) -> str:
    t = THEMES[mode]

    # Top row: Faculty Advisor feature card
    advisor_svg = f"""
  <rect x="20" y="8" width="840" height="68" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.9"/>
  <rect x="20" y="8" width="4" height="68" fill="{BUILDER['ug_blue']}"/>
  <rect x="38" y="20" width="44" height="44" fill="{BUILDER['ug_blue']}"/>
  <text x="60" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF" letter-spacing="0.5">{ADVISOR['initials']}</text>
  <text x="98" y="38" font-size="13.5" font-weight="700" fill="{t['text']}">{esc(ADVISOR['name'])}</text>
  <text x="98" y="56" font-size="9.8" fill="{t['muted']}">{esc(ADVISOR['role'])}</text>
  <rect x="692" y="30" width="150" height="24" fill="{t['surface']}" stroke="{t['border']}" stroke-width="0.8" stroke-dasharray="3 2"/>
  <text x="767" y="45.5" text-anchor="middle" font-size="8.6" font-weight="700" fill="{t['ug_blue']}" letter-spacing="1.0">FACULTY ADVISOR</text>
"""

    # 3x3 separated modular Core Team cards (pure vector, clean hierarchy)
    gap = 12.0
    cw = (840.0 - gap * 2) / 3.0  # 272px
    ch = 92.0
    oy = 90.0
    cards = []

    for idx, (initials, name, role, fav, area_tag, acc) in enumerate(TEAM_MEMBERS):
        col = idx % 3
        row = idx // 3
        x = 20.0 + col * (cw + gap)
        y = oy + row * (ch + gap)
        accent_hex = BUILDER[acc]
        badge_fg = "#000000" if acc == "green" else "#FFFFFF"

        cards.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw:.1f}" height="3" fill="{accent_hex}"/>'
            # Monogram square
            f'<rect x="{x + 14:.1f}" y="{y + 15:.1f}" width="38" height="38" fill="{accent_hex}"/>'
            f'<text x="{x + 33:.1f}" y="{y + 39:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{badge_fg}" letter-spacing="0.4">{initials}</text>'
            # Corner index
            f'<text x="{x + cw - 12:.1f}" y="{y + 19:.1f}" text-anchor="end" font-size="7.8" fill="{t["dim"]}" letter-spacing="0.5">{idx + 1:02d}</text>'
            # Name & Role
            f'<text x="{x + 64:.1f}" y="{y + 32:.1f}" font-size="12.2" font-weight="700" fill="{t["text"]}">{esc(name)}</text>'
            f'<text x="{x + 64:.1f}" y="{y + 47:.1f}" font-size="8.6" font-weight="600" fill="{t[acc]}">{esc(role)}</text>'
            # Subtle bottom meta strip
            f'<line x1="{x + 14:.1f}" y1="{y + 64:.1f}" x2="{x + cw - 14:.1f}" y2="{y + 64:.1f}" stroke="{t["border_soft"]}" stroke-width="0.8"/>'
            f'<circle cx="{x + 18:.1f}" cy="{y + 77:.1f}" r="2.2" fill="{accent_hex}"/>'
            f'<text x="{x + 26:.1f}" y="{y + 80:.1f}" font-size="8.1" fill="{t["dim"]}">{esc(fav)}</text>'
            f'<text x="{x + cw - 14:.1f}" y="{y + 80:.1f}" text-anchor="end" font-size="7.4" font-weight="600" fill="{t["muted"]}" letter-spacing="0.8">{area_tag}</text>'
        )

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 398" width="880" height="398" role="img" aria-label="Core Team — AWS Student Builder Group at UG" font-family="{FONT}">
  {advisor_svg}
  {"".join(cards)}
</svg>
"""


# ---------------------------------------------------------------------------
# 5B. CAREER BANNER (Clickable link to https://ccidia.codeberg.page/)
# ---------------------------------------------------------------------------
def build_career_banner(mode: str) -> str:
    t = THEMES[mode]
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 86" width="880" height="86" role="img" aria-label="Carrera de Ciencia de Datos e Inteligencia Artificial — Universidad de Guayaquil" font-family="{FONT}">
  <defs>
    <pattern id="cb-dots-{mode}" width="14" height="14" patternUnits="userSpaceOnUse">
      <circle cx="7" cy="7" r="0.9" fill="{t['dot']}"/>
    </pattern>
  </defs>

  <rect x="20" y="8" width="840" height="70" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.9"/>
  <rect x="590" y="8" width="270" height="70" fill="url(#cb-dots-{mode})"/>
  <rect x="20" y="8" width="5" height="70" fill="{BUILDER['ug_blue']}"/>
  <line x1="590" y1="8" x2="590" y2="78" stroke="{t['border_soft']}" stroke-width="0.9"/>

  <!-- Main headline & subtitle -->
  <text x="44" y="38" font-family="{FONT_SANS}" font-size="18.5" font-weight="700" fill="{t['text']}">Ciencia de Datos e Inteligencia Artificial</text>
  <text x="44" y="59" font-size="10.0" fill="{t['muted']}">De esta carrera nacen el Leader y el Core Team actual de AWS SBG UG.</text>

  <!-- Right CTA pill -->
  <rect x="618" y="26" width="214" height="34" fill="{BUILDER['ug_blue']}"/>
  <text x="725" y="47" text-anchor="middle" font-size="11.0" font-weight="700" fill="#FFFFFF" letter-spacing="0.3">ccidia.codeberg.page ↗</text>
</svg>
"""


# ---------------------------------------------------------------------------
# 6. RESOURCES & LINKS 2x2 MATRIX (Dass-19 Stack Matrix style)
# ---------------------------------------------------------------------------
def build_resources(mode: str) -> str:
    t = THEMES[mode]
    coords = [(20, 10), (440, 10), (20, 134), (440, 134)]
    cells = []
    for (cx, cy), group in zip(coords, RESOURCES_GRID):
        accent = t[group["accent"]]
        cells.append(
            f'<text x="{cx + 20}" y="{cy + 29}" font-size="9.5" font-weight="700" fill="{accent}" letter-spacing="1.4">{group["idx"]}</text>'
            f'<text x="{cx + 42}" y="{cy + 29}" font-size="10.2" font-weight="700" fill="{t["text"]}" letter-spacing="1.6">{esc(group["title"])}</text>'
        )
        px = cx + 20
        py = cy + 47
        max_x = cx + 400
        for item in group["items"]:
            w = max(56.0, len(item) * 6.3 + 18.0)
            if px + w > max_x:
                px = cx + 20
                py += 29
            cells.append(
                f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="21" '
                f'fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="0.7" stroke-dasharray="3 2"/>'
                f'<text x="{px + w / 2:.1f}" y="{py + 13.5}" text-anchor="middle" font-size="9.1" '
                f'fill="{t["tag_text"]}" letter-spacing="0.2">{esc(item)}</text>'
            )
            px += w + 7

    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 268" width="880" height="268" role="img" aria-label="Recursos y Enlaces — AWS SBG UG" font-family="{FONT}">
  <rect x="20" y="10" width="840" height="248" fill="{t['card_bg']}" stroke="{t['border']}" stroke-width="0.9"/>
  <line x1="440" y1="10" x2="440" y2="258" stroke="{t['border_soft']}" stroke-width="0.9"/>
  <line x1="20" y1="134" x2="860" y2="134" stroke="{t['border_soft']}" stroke-width="0.9"/>
  {"".join(cells)}
</svg>
"""


# ---------------------------------------------------------------------------
# 7. FOOTER (Animated 5-segment Builder bar + minimal sign-off)
# ---------------------------------------------------------------------------
def build_footer(mode: str) -> str:
    t = THEMES[mode]
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 78" width="880" height="78" role="img" aria-label="build · learn · share — AWS SBG UG" font-family="{FONT}">
  <defs>
    <style>
      .seg-0 {{ animation: fGlow 4.5s ease-in-out infinite 0.00s; }}
      .seg-1 {{ animation: fGlow 4.5s ease-in-out infinite 0.25s; }}
      .seg-2 {{ animation: fGlow 4.5s ease-in-out infinite 0.50s; }}
      .seg-3 {{ animation: fGlow 4.5s ease-in-out infinite 0.75s; }}
      .seg-4 {{ animation: fGlow 4.5s ease-in-out infinite 1.00s; }}
      @keyframes fGlow {{
        0%, 100% {{ opacity: 0.65; }}
        25%      {{ opacity: 1.00; }}
        55%      {{ opacity: 0.65; }}
      }}
      @media (prefers-reduced-motion: reduce) {{ .seg-0,.seg-1,.seg-2,.seg-3,.seg-4 {{ animation: none; }} }}
    </style>
  </defs>
  {builder_stripe(20, 8, 840, 5, animated=True)}
  <text x="440" y="42" text-anchor="middle" font-size="13.5" font-weight="600" fill="{t['text']}" letter-spacing="0.8">build · learn · share</text>
  <text x="440" y="62" text-anchor="middle" font-size="9.2" fill="{t['dim']}" letter-spacing="1.6">AWS STUDENT BUILDER GROUP · UNIVERSIDAD DE GUAYAQUIL · ECUADOR</text>
</svg>
"""


def main() -> None:
    sections = [
        ("01", "COMUNIDAD & IMPACTO", "~/01-impacto", "blue"),
        ("02", "PILARES & ENFOQUE", "~/02-pilares", "purple"),
        ("03", "EQUIPO & COMUNIDAD", "~/03-equipo", "green"),
    ]

    for mode in ("dark", "light"):
        write_svg(f"hero-{mode}.svg", build_hero(mode))
        for num, label, hint, acc in sections:
            write_svg(f"sec-{num}-{mode}.svg", build_section_header(num, label, hint, acc, mode))
        write_svg(f"telemetry-{mode}.svg", build_telemetry(mode))
        for idx, pillar in enumerate(PILLARS):
            write_svg(f"pillar-{pillar['num']}-{mode}.svg", build_pillar_card(pillar, mode, idx))
        write_svg(f"team-{mode}.svg", build_team(mode))
        write_svg(f"career-{mode}.svg", build_career_banner(mode))
        write_svg(f"footer-{mode}.svg", build_footer(mode))

    svgs = sorted(ASSETS.glob("*.svg"))
    print(f"Generated {len(svgs)} SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()
