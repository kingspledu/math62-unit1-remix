"""Crisp inline SVG visual asset generators for Elementary Math 6-2 Unit 1 Remix."""


def svg_unit_intro_banner():
    return """<svg viewBox="0 0 520 76" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="516" height="72" rx="10" fill="#EEF1F9" stroke="#7C8EC4" stroke-width="1.5"/>
  <g font-family="Noto Sans KR, sans-serif">
    <rect x="18" y="16" width="108" height="44" rx="6" fill="#FFFFFF" stroke="#8C5A3C" stroke-width="1.2"/>
    <text x="72" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#8C5A3C">STEP 1 · A단계</text>
    <text x="72" y="50" text-anchor="middle" font-size="9" fill="#444">개념 원리 · 기본 연산</text>
    <path d="M132 38 L150 38 M145 33 L151 38 L145 43" stroke="#7C8EC4" stroke-width="1.8" fill="none"/>
    <rect x="156" y="16" width="114" height="44" rx="6" fill="#FFFFFF" stroke="#6BB045" stroke-width="1.2"/>
    <text x="213" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#3D7A32">STEP 2 · B단계</text>
    <text x="213" y="50" text-anchor="middle" font-size="9" fill="#444">24개 핵심 유형 완성</text>
    <path d="M276 38 L294 38 M289 33 L295 38 L289 43" stroke="#7C8EC4" stroke-width="1.8" fill="none"/>
    <rect x="300" y="16" width="104" height="44" rx="6" fill="#FFFFFF" stroke="#4A6FA5" stroke-width="1.2"/>
    <text x="352" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#2E4E7E">STEP 3 · C단계</text>
    <text x="352" y="50" text-anchor="middle" font-size="9" fill="#444">심화 · 서술 · 경시</text>
    <path d="M410 38 L428 38 M423 33 L429 38 L423 43" stroke="#7C8EC4" stroke-width="1.8" fill="none"/>
    <rect x="434" y="16" width="70" height="44" rx="6" fill="#4D5F96"/>
    <text x="469" y="34" text-anchor="middle" font-size="10" font-weight="700" fill="#FFF">8일 완성</text>
    <text x="469" y="50" text-anchor="middle" font-size="9" fill="#DDE4F7">118문항</text>
  </g>
</svg>"""


def svg_fraction_bar(total_parts, filled_parts, group_size=None, label_left="0", label_right="1", accent="#6BB045"):
    w = 240
    bar_x, bar_y, bar_w, bar_h = 16, 18, 208, 22
    step = bar_w / total_parts
    rects = []
    for i in range(total_parts):
        fill = "#DDF0D2" if i < filled_parts else "#FFFFFF"
        if accent == "#8C5A3C":
            fill = "#F3E1CE" if i < filled_parts else "#FFFFFF"
        rects.append(
            f'<rect x="{bar_x + i * step:.1f}" y="{bar_y}" width="{step:.1f}" height="{bar_h}" '
            f'fill="{fill}" stroke="#555" stroke-width="0.9"/>'
        )
    arcs = []
    if group_size and filled_parts >= group_size:
        groups = filled_parts // group_size
        for g in range(groups):
            x1 = bar_x + g * group_size * step + 1
            x2 = bar_x + (g + 1) * group_size * step - 1
            xm = (x1 + x2) / 2
            arcs.append(
                f'<path d="M{x1:.1f} {bar_y - 2} Q{xm:.1f} {bar_y - 13} {x2:.1f} {bar_y - 2}" '
                f'fill="none" stroke="{accent}" stroke-width="1.4"/>'
            )
    return (
        f'<svg viewBox="0 0 {w} 56" width="215" height="50" xmlns="http://www.w3.org/2000/svg">'
        + "".join(rects)
        + "".join(arcs)
        + f'<text x="{bar_x}" y="{bar_y + bar_h + 12}" text-anchor="middle" font-size="9" fill="#333">{label_left}</text>'
        + f'<text x="{bar_x + bar_w}" y="{bar_y + bar_h + 12}" text-anchor="middle" font-size="9" fill="#333">{label_right}</text>'
        + "</svg>"
    )


def svg_number_line(ticks, markers, max_label="1"):
    """ticks: int divisions between 0 and max_label; markers: list of (idx, label)."""
    w = 240
    x0, x1, y = 18, 222, 32
    step = (x1 - x0) / ticks
    lines = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#333" stroke-width="1.3"/>']
    for i in range(ticks + 1):
        x = x0 + i * step
        th = 6 if i in (0, ticks) else 3.5
        lines.append(f'<line x1="{x:.1f}" y1="{y - th}" x2="{x:.1f}" y2="{y + th}" stroke="#333" stroke-width="1"/>')
    lines.append(f'<text x="{x0}" y="{y + 16}" text-anchor="middle" font-size="9.5" fill="#222">0</text>')
    lines.append(f'<text x="{x1}" y="{y + 16}" text-anchor="middle" font-size="9.5" fill="#222">{max_label}</text>')
    for idx, label in markers:
        x = x0 + idx * step
        lines.append(f'<circle cx="{x:.1f}" cy="{y}" r="3.2" fill="#D96652"/>')
        lines.append(
            f'<text x="{x:.1f}" y="{y - 10}" text-anchor="middle" font-size="10" font-weight="700" fill="#B94857">{label}</text>'
        )
    return f'<svg viewBox="0 0 {w} 54" width="220" height="50" xmlns="http://www.w3.org/2000/svg">{"".join(lines)}</svg>'


def svg_flow_box(left_txt, op_txt, right_txt="□"):
    return f"""<svg viewBox="0 0 230 46" width="205" height="42" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="12" width="58" height="26" rx="5" fill="#F3F8EE" stroke="#6BB045" stroke-width="1.2"/>
  <text x="37" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#222">{left_txt}</text>
  <line x1="70" y1="25" x2="148" y2="25" stroke="#555" stroke-width="1.3"/>
  <polygon points="148,25 141,21 141,29" fill="#555"/>
  <rect x="86" y="4" width="46" height="16" rx="3" fill="#FFFFFF" stroke="#9CC684" stroke-width="0.9"/>
  <text x="109" y="15" text-anchor="middle" font-size="9.5" font-weight="700" fill="#3D7A32">{op_txt}</text>
  <rect x="154" y="12" width="58" height="26" rx="5" fill="#FFFFFF" stroke="#6BB045" stroke-width="1.4" stroke-dasharray="3,2"/>
  <text x="183" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#6BB045">{right_txt}</text>
</svg>"""


def svg_number_cards(cards):
    gap = 40
    w = len(cards) * gap + 12
    items = []
    for i, c in enumerate(cards):
        x = 6 + i * gap
        items.append(
            f'<rect x="{x}" y="5" width="32" height="36" rx="5" fill="#FDF2F3" stroke="#DF6B77" stroke-width="1.4"/>'
            f'<text x="{x + 16}" y="28" text-anchor="middle" font-size="14" font-weight="800" fill="#B94857">{c}</text>'
        )
    return f'<svg viewBox="0 0 {w} 46" width="{w}" height="42" xmlns="http://www.w3.org/2000/svg">{"".join(items)}</svg>'


def svg_rectangle(width_label, height_label, area_label):
    return f"""<svg viewBox="0 0 210 88" width="185" height="78" xmlns="http://www.w3.org/2000/svg">
  <rect x="34" y="16" width="116" height="50" fill="#F3F8EE" stroke="#3D7A32" stroke-width="1.5"/>
  <text x="92" y="45" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2E4E7E">{area_label}</text>
  <text x="92" y="80" text-anchor="middle" font-size="10" font-weight="600" fill="#222">{width_label}</text>
  <text x="158" y="44" text-anchor="start" font-size="10" font-weight="600" fill="#222">{height_label}</text>
</svg>"""


def svg_triangle(base_label, height_label, area_label):
    return f"""<svg viewBox="0 0 210 92" width="185" height="82" xmlns="http://www.w3.org/2000/svg">
  <polygon points="36,70 160,70 96,16" fill="#F3F8EE" stroke="#3D7A32" stroke-width="1.5"/>
  <line x1="96" y1="16" x2="96" y2="70" stroke="#D96652" stroke-width="1.1" stroke-dasharray="3,2"/>
  <rect x="96" y="63" width="7" height="7" fill="none" stroke="#D96652" stroke-width="1"/>
  <text x="98" y="84" text-anchor="middle" font-size="10" font-weight="600" fill="#222">{base_label}</text>
  <text x="108" y="45" text-anchor="start" font-size="9.5" font-weight="600" fill="#B94857">{height_label}</text>
  <text x="166" y="34" text-anchor="start" font-size="9.5" font-weight="700" fill="#2E4E7E">{area_label}</text>
</svg>"""


def svg_parallelogram(base_label, height_label, area_label):
    return f"""<svg viewBox="0 0 215 90" width="190" height="80" xmlns="http://www.w3.org/2000/svg">
  <polygon points="48,18 164,18 142,68 26,68" fill="#EFF4FA" stroke="#4A6FA5" stroke-width="1.5"/>
  <line x1="48" y1="18" x2="48" y2="68" stroke="#D96652" stroke-width="1.1" stroke-dasharray="3,2"/>
  <rect x="48" y="61" width="7" height="7" fill="none" stroke="#D96652" stroke-width="1"/>
  <text x="88" y="83" text-anchor="middle" font-size="10" font-weight="600" fill="#222">{base_label}</text>
  <text x="56" y="46" text-anchor="start" font-size="9.5" font-weight="600" fill="#B94857">{height_label}</text>
  <text x="115" y="47" text-anchor="middle" font-size="9.5" font-weight="700" fill="#2E4E7E">{area_label}</text>
</svg>"""


def svg_shaded_grid(rows, cols, shaded_cells, caption=""):
    cell = 20
    gw, gh = cols * cell, rows * cell
    w, h = gw + 24, gh + (24 if caption else 12)
    rects = []
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            fill = "#CDE5BF" if idx in shaded_cells else "#FFFFFF"
            rects.append(
                f'<rect x="{12 + c * cell}" y="6" width="{cell}" height="{cell}" '
                f'transform="translate(0,{r * cell})" fill="{fill}" stroke="#3D7A32" stroke-width="1.1"/>'
            )
    cap = f'<text x="{w / 2}" y="{gh + 20}" text-anchor="middle" font-size="9.5" fill="#333">{caption}</text>' if caption else ""
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{"".join(rects)}{cap}</svg>'


def svg_closing_fishing_puzzle(left_exprs, right_vals):
    """Closing activity: Match 6 fraction division buoys to 6 fish quotients."""
    w, h = 520, 290
    items = [
        '<rect x="4" y="4" width="512" height="282" rx="12" fill="#F2F8FD" stroke="#7C8EC4" stroke-width="1.5"/>',
        '<path d="M4 172 Q80 158 160 172 T320 172 T516 172 L516 286 L4 286 Z" fill="#DDEEFB" opacity="0.7"/>',
    ]
    xs = [52, 134, 216, 298, 380, 462]
    labels = ["①", "②", "③", "④", "⑤", "⑥"]
    letters = ["ㄱ", "ㄴ", "ㄷ", "ㄹ", "ㅁ", "ㅂ"]
    for i, (x, expr) in enumerate(zip(xs, left_exprs)):
        items.append(
            f'<rect x="{x - 36}" y="26" width="72" height="44" rx="8" fill="#FFFFFF" stroke="#4A6FA5" stroke-width="1.4"/>'
            f'<text x="{x}" y="42" text-anchor="middle" font-size="9.5" font-weight="700" fill="#4A6FA5">{labels[i]}</text>'
            f'<text x="{x}" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#222">{expr}</text>'
            f'<circle cx="{x}" cy="76" r="4" fill="#4A6FA5"/>'
        )
    for i, (x, val) in enumerate(zip(xs, right_vals)):
        items.append(
            f'<circle cx="{x}" cy="204" r="4" fill="#DF6B77"/>'
            f'<ellipse cx="{x}" cy="236" rx="32" ry="20" fill="#FFFFFF" stroke="#DF6B77" stroke-width="1.5"/>'
            f'<polygon points="{x + 30},236 {x + 42},225 {x + 42},247" fill="#FAD4D8" stroke="#DF6B77" stroke-width="1.2"/>'
            f'<text x="{x - 2}" y="232" text-anchor="middle" font-size="9" font-weight="700" fill="#B94857">{letters[i]}</text>'
            f'<text x="{x - 2}" y="246" text-anchor="middle" font-size="11" font-weight="800" fill="#222">{val}</text>'
        )
    items.append(
        '<text x="260" y="142" text-anchor="middle" font-size="10.5" font-weight="600" fill="#4D5F96">'
        '▲ 위 나눗셈 식의 몫과 알맞은 아래 물고기를 선으로 이어 보세요. ▲</text>'
    )
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg">{"".join(items)}</svg>'


def get_svg_registry():
    """Map of svg_id -> inline SVG string."""
    return {
        "SVG_INTRO_BANNER": svg_unit_intro_banner(),
        "SVG_P010_CONCEPT": svg_fraction_bar(9, 9, 3, "0", "3", "#8C5A3C"),
        "SVG_P011_007": svg_flow_box("12/19", "÷ 4/19", "□"),
        "SVG_P011_009": svg_number_line(11, [(3, "㉮"), (9, "㉯")], "1"),
        "SVG_P011_011": svg_fraction_bar(13, 10, 3, "0", "1", "#6BB045"),
        "SVG_P012_015": svg_number_line(12, [(2, "㉮"), (9, "㉯")], "1"),
        "SVG_P014_027": svg_fraction_bar(12, 11, 2, "0", "1", "#6BB045"),
        "SVG_P016_036": svg_flow_box("6", "÷ 3/5", "□"),
        "SVG_P016_038": svg_number_line(10, [(4, "2/5")], "1"),
        "SVG_P018_049": svg_flow_box("□", "× 3/8", "9/10"),
        "SVG_P019_CONCEPT": svg_fraction_bar(10, 8, 2, "0", "1", "#8C5A3C"),
        "SVG_P021_056": svg_flow_box("5/6", "÷ 2/7", "5/6 × □/□"),
        "SVG_P023_068": svg_flow_box("5", "÷ 1 2/3", "□"),
        "SVG_P026_085": svg_rectangle("□ m", "3/4 m", "넓이 2 1/10 m²"),
        "SVG_P026_087": svg_triangle("□ cm", "1 3/5 cm", "넓이 2 2/5 cm²"),
        "SVG_P026_089": svg_parallelogram("2 1/4 m", "□ m", "넓이 4 1/2 m²"),
        "SVG_P028_097": svg_shaded_grid(3, 4, {0, 1, 2, 4, 5}, "색칠한 부분: 5/12"),
        "SVG_P028_098": svg_shaded_grid(2, 5, {0, 1, 5}, "색칠한 부분: 3/10"),
        "SVG_P029_099": svg_number_cards(["2", "5", "7"]),
        "SVG_P029_100": svg_number_cards(["3", "4", "7", "9"]),
        "SVG_P031_107": svg_number_line(15, [(4, "㉮"), (13, "㉯")], "1"),
        "SVG_P034_PLAY": svg_closing_fishing_puzzle(
            ["8/9 ÷ 2/9", "3/4 ÷ 1/8", "5 ÷ 5/7", "2 1/4 ÷ 3/4", "5/6 ÷ 1/6", "2 1/2 ÷ 1 1/4"],
            ["6", "3", "4", "7", "2", "5"],
        ),
    }
