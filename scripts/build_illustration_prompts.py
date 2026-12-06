"""Build ratio-optimized prompts:
- 2 Single High-Res Heroes (16:9, left 86% artwork + right 14% white strip -> ~1180x768, 1.54:1)
- 3 Wide 2x3 Sheets (2 cols x 3 rows = 6 panels/sheet, left 86% + right 14% white strip -> ~585x250, 2.34:1)
Total: 5 sheets -> 20 crisp photorealistic illustrations with zero aspect-ratio distortion."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAR_PATH = os.path.join(ROOT, "data", "characters.json")
OUT_PATH = os.path.join(ROOT, "data", "illustration_prompts.json")

with open(CHAR_PATH, encoding="utf-8") as f:
    CHAR_DB = json.load(f)

CHAR_TOKENS = {c["id"]: c["prompt"] for c in CHAR_DB["characters"]}
COMMON_ANCHOR = CHAR_DB["common_anchor"]
NEG_RULES = (
    CHAR_DB["negative_rules"]
    + " Edge-to-edge full-bleed photographs inside each panel with NO inner white frames, NO double borders, NO polaroid margins."
)


def expand_chars(text, chars):
    for cid in chars:
        text = text.replace(f"{{{cid}}}", CHAR_TOKENS[cid])
    return text


def build_hero_prompt(hero):
    scene = expand_chars(hero["scene"], hero.get("chars", []))
    return (
        "Single photorealistic 35mm Kodak film editorial photograph on a 16:9 horizontal canvas. "
        "IMPORTANT LAYOUT: Place the single full-bleed rectangular photograph ONLY in the LEFT 86% of the canvas. "
        "Leave the RIGHTMOST 14% of the canvas completely empty solid pure white (#FFFFFF) vertical margin strip "
        "with zero artwork, zero border, and zero details inside that right white strip (reserved for watermark). "
        f"Common Style & Lighting: {COMMON_ANCHOR}. "
        f"{NEG_RULES} "
        f"Scene: {scene}"
    )


def build_2x3_sheet_prompt(sheet_id, panels):
    assert len(panels) == 6, f"{sheet_id} must have 6 panels (2 cols x 3 rows)"
    pos_labels = [
        "Panel 1 (Row 1, Left)",
        "Panel 2 (Row 1, Right)",
        "Panel 3 (Row 2, Left)",
        "Panel 4 (Row 2, Right)",
        "Panel 5 (Row 3, Left)",
        "Panel 6 (Row 3, Right)",
    ]
    panel_lines = []
    for lbl, p in zip(pos_labels, panels):
        desc = expand_chars(p["scene"], p.get("chars", []))
        panel_lines.append(f"{lbl}: {desc}")

    return (
        "Strict 2-column by 3-row (2x3, six wide horizontal rectangular panels) photorealistic 35mm Kodak film storyboard sheet on a 16:9 horizontal canvas. "
        "IMPORTANT LAYOUT: Place the entire 2-column by 3-row grid (six equal wide panoramic panels separated by thin clean solid white grid lines) "
        "ONLY in the LEFT 86% of the canvas. Leave the RIGHTMOST 14% of the canvas completely empty solid pure white (#FFFFFF) "
        "vertical margin strip with zero artwork, zero border, and zero details inside that right white strip (reserved for watermark). "
        "Compose every panel specifically for a wide 2.3:1 panoramic horizontal crop so all heads, hands, and key objects sit comfortably near the horizontal center with breathing room. "
        f"Common Style & Lighting: {COMMON_ANCHOR}. "
        f"{NEG_RULES} "
        + " ".join(panel_lines)
    )


HEROES = [
    {
        "sheet_id": "HERO_01",
        "kind": "single_hero",
        "panel": {
            "id": "ill_hero_01",
            "target_page": "PAGE_007",
            "target_slot": "intro_hero_photo",
            "chars": ["minsu", "jiyoon"],
            "scene": (
                "{minsu} and {jiyoon} smiling and studying math together at a bright wooden Korean classroom desk near a sunlit window, "
                "colorful wooden fraction tiles and clean blank open notebooks arranged neatly on the desk, warm 35mm editorial photography."
            ),
        },
    },
    {
        "sheet_id": "HERO_02",
        "kind": "single_hero",
        "panel": {
            "id": "ill_hero_02",
            "target_page": "PAGE_034",
            "target_slot": "closing_pond_bg",
            "chars": [],
            "scene": (
                "Serene sunlit clear turquoise-blue pond water viewed slightly from above with gentle concentric ripples, smooth river pebbles visible below, "
                "fresh green lily pads framing the far left and right edges, leaving a calm bright open water center, crisp peaceful nature photography."
            ),
        },
    },
]

SHEETS_2X3 = [
    {
        "sheet_id": "SH_2x3_01",
        "label": "A단계(1-1, 1-4) + B단계 [1] 문장제 4컷 (019, 026, 031, 046)",
        "panels": [
            {
                "id": "ill_w01",
                "target_page": "PAGE_008",
                "target_slot": "concept_1_1_photo",
                "chars": [],
                "scene": "Wide overhead tabletop shot of a freshly baked round berry tart neatly cut into equal triangular slices on a white ceramic plate beside a wooden server on light oak wood.",
            },
            {
                "id": "ill_w02",
                "target_page": "PAGE_019",
                "target_slot": "concept_1_4_photo",
                "chars": ["jiyoon"],
                "scene": "Wide medium shot of {jiyoon} in a bright sunlit kitchen pouring fresh orange juice from a clear glass pitcher into four identical small glasses lined across a clean wooden counter.",
            },
            {
                "id": "ill_w03",
                "target_page": "PAGE_013",
                "target_problem": "019",
                "chars": [],
                "scene": "Wide bright tabletop shot of organic brown rice being scooped with a small wooden scoop into a neat horizontal row of small kraft paper pouches on a light wood table.",
            },
            {
                "id": "ill_w04",
                "target_page": "PAGE_014",
                "target_problem": "026",
                "chars": ["jiyoon"],
                "scene": "Wide medium shot of {jiyoon} at a bright craft desk tying neat pastel coral satin ribbon bows beside a spool of coral ribbon and craft scissors.",
            },
            {
                "id": "ill_w05",
                "target_page": "PAGE_015",
                "target_problem": "031",
                "chars": ["minsu"],
                "scene": "Wide horizontal shot of {minsu} walking briskly along a sunlit tree-lined Korean riverside park path on a crisp autumn morning wearing a light daypack.",
            },
            {
                "id": "ill_w06",
                "target_page": "PAGE_017",
                "target_problem": "046",
                "chars": [],
                "scene": "Wide bright sewing table shot showing neatly folded sky-blue linen fabric, two finished cotton aprons, wooden thread spools, and dressmaking shears spread horizontally.",
            },
        ],
    },
    {
        "sheet_id": "SH_2x3_02",
        "label": "B단계 [2] 활용·집중공략 4컷 (064, 079, 095, 101) + C단계 2컷 (108, 110)",
        "panels": [
            {
                "id": "ill_w07",
                "target_page": "PAGE_022",
                "target_problem": "064",
                "chars": [],
                "scene": "Wide bright interior shot of a freshly painted soft mint-green wall beside a clean paint roller in a tray and an open paint can on a drop cloth.",
            },
            {
                "id": "ill_w08",
                "target_page": "PAGE_025",
                "target_problem": "079",
                "chars": ["jiyoon"],
                "scene": "Wide medium shot of {jiyoon} in a sunny kitchen arranging golden butter cookies into kraft gift boxes lined across a wooden table beside a butter dish.",
            },
            {
                "id": "ill_w09",
                "target_page": "PAGE_028",
                "target_problem": "095",
                "chars": ["minsu"],
                "scene": "Wide shot of {minsu} in a bright sunlit elementary school gymnasium dropping an orange rubber basketball as it bounces cleanly off the polished wooden court floor.",
            },
            {
                "id": "ill_w10",
                "target_page": "PAGE_029",
                "target_problem": "101",
                "chars": ["minsu"],
                "scene": "Wide medium shot of {minsu} sitting at a bright sunlit study desk thinking carefully with a wooden pencil over a clean blank white notebook.",
            },
            {
                "id": "ill_w11",
                "target_page": "PAGE_031",
                "target_problem": "108",
                "chars": [],
                "scene": "Wide panoramic space photograph of a compact silver-white lunar scientific rover and equipment case on sunlit gray Moon craters with deep starry sky and blue Earth in the distance.",
            },
            {
                "id": "ill_w12",
                "target_page": "PAGE_031",
                "target_problem": "110",
                "chars": [],
                "scene": "Wide crisp close-up of two gleaming stainless steel laboratory faucets pouring clear sparkling water streams simultaneously into a wide transparent glass tank.",
            },
        ],
    },
    {
        "sheet_id": "SH_2x3_03",
        "label": "C단계 경시 2컷 (116, 117) + 핵심 문장제 보강 4컷 (042, 081, 105, 113)",
        "panels": [
            {
                "id": "ill_w13",
                "target_page": "PAGE_033",
                "target_problem": "116",
                "chars": ["minsu", "jiyoon"],
                "scene": "Wide panoramic shot of a sunlit Korean riverside bike path where {minsu} on a blue bicycle rides left and {jiyoon} on a cream bicycle rides right in opposite directions from a central stone park marker.",
            },
            {
                "id": "ill_w14",
                "target_page": "PAGE_033",
                "target_problem": "117",
                "chars": [],
                "scene": "Wide panoramic documentary photo of a sleek white-and-blue modern Korean passenger train emerging horizontally from a concrete mountain railway tunnel surrounded by lush green trees.",
            },
            {
                "id": "ill_w15",
                "target_page": "PAGE_017",
                "target_problem": "042",
                "chars": [],
                "scene": "Wide bright craft bench photo of silver craft wire coils, neat circular wire rings lined in a row, and small round-nose pliers on a clean light wood desk.",
            },
            {
                "id": "ill_w16",
                "target_page": "PAGE_025",
                "target_problem": "081",
                "chars": ["minsu"],
                "scene": "Wide sunlit park trail shot of {minsu} riding a clean blue bicycle steadily along a tree-lined cycling path in bright morning sunlight.",
            },
            {
                "id": "ill_w17",
                "target_page": "PAGE_030",
                "target_problem": "105",
                "chars": [],
                "scene": "Wide sunlit kitchen counter shot of a clear glass water dispenser jar partially filled with fresh water beside two clean glass tumblers.",
            },
            {
                "id": "ill_w18",
                "target_page": "PAGE_032",
                "target_problem": "113",
                "chars": [],
                "scene": "Wide overhead craft desk shot of pastel paper tape rolls unrolled neatly in parallel strips beside clean metal scissors on a white desk mat.",
            },
        ],
    },
]


def main():
    hero_jobs = [
        {
            "sheet_id": h["sheet_id"],
            "kind": "single_hero",
            "panel": h["panel"],
            "prompt": build_hero_prompt(h["panel"]),
        }
        for h in HEROES
    ]
    sheet_jobs = [
        {
            "sheet_id": s["sheet_id"],
            "kind": "scene_2x3",
            "label": s["label"],
            "panels": s["panels"],
            "prompt": build_2x3_sheet_prompt(s["sheet_id"], s["panels"]),
        }
        for s in SHEETS_2X3
    ]

    payload = {
        "style_lock": CHAR_DB["style"],
        "watermark_margin_pct": 14,
        "heroes": hero_jobs,
        "scene_sheets_2x3": sheet_jobs,
    }
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_PATH}: {len(hero_jobs)} heroes + {len(sheet_jobs)} 2x3 sheets ({len(hero_jobs) + len(sheet_jobs)*6} total illustrations)")


if __name__ == "__main__":
    main()
