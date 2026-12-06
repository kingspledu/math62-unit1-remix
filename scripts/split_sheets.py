"""Auto-strip right 14% watermark margin for:
- single_hero sheets (1 full high-res image, ~1180x768, 1.54:1)
- scene_2x3 sheets (2 cols x 3 rows = 6 wide panoramic images, ~585x250, 2.34:1)
and update data/illustrations_manifest.json."""
import json
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROMPTS_PATH = os.path.join(ROOT, "data", "illustration_prompts.json")
RAW_DIR = os.path.join(ROOT, "assets", "raw_sheets")
OUT_DIR = os.path.join(ROOT, "assets", "illustrations")
MANIFEST_PATH = os.path.join(ROOT, "data", "illustrations_manifest.json")


def is_white_col(img, x, y0, y1, thresh=240, ratio=0.90):
    px = img.load()
    step = max(1, (y1 - y0) // 120)
    total = white = 0
    for y in range(y0, y1, step):
        r, g, b = px[x, y][:3]
        total += 1
        if r >= thresh and g >= thresh and b >= thresh:
            white += 1
    return total > 0 and (white / total) >= ratio


def is_white_row(img, y, x0, x1, thresh=240, ratio=0.90):
    px = img.load()
    step = max(1, (x1 - x0) // 120)
    total = white = 0
    for x in range(x0, x1, step):
        r, g, b = px[x, y][:3]
        total += 1
        if r >= thresh and g >= thresh and b >= thresh:
            white += 1
    return total > 0 and (white / total) >= ratio


def trim_white_edges(im, thresh=240, inset=5):
    w, h = im.size
    left, right, top, bottom = 0, w, 0, h
    while left < w * 0.15 and is_white_col(im, left, int(h * 0.1), int(h * 0.9), thresh):
        left += 1
    while right > w * 0.85 and is_white_col(im, right - 1, int(h * 0.1), int(h * 0.9), thresh):
        right -= 1
    while top < h * 0.15 and is_white_row(im, top, int(w * 0.1), int(w * 0.9), thresh):
        top += 1
    while bottom > h * 0.85 and is_white_row(im, bottom - 1, int(w * 0.1), int(w * 0.9), thresh):
        bottom -= 1
    left = min(left + inset, w // 4)
    right = max(right - inset, (w * 3) // 4)
    top = min(top + inset, h // 4)
    bottom = max(bottom - inset, (h * 3) // 4)
    return im.crop((left, top, right, bottom))


def strip_outer_and_right_margin(sheet_path):
    im = Image.open(sheet_path).convert("RGB")
    w, h = im.size
    y0, y1 = int(h * 0.08), int(h * 0.92)

    right_end = int(w * 0.91)
    while right_end > int(w * 0.65) and is_white_col(im, right_end - 1, y0, y1):
        right_end -= 1
    if right_end > int(w * 0.89):
        right_end = int(w * 0.86)

    left = 0
    while left < int(w * 0.15) and is_white_col(im, left, y0, y1):
        left += 1
    top = 0
    while top < int(h * 0.15) and is_white_row(im, top, left, right_end):
        top += 1
    bottom = h
    while bottom > int(h * 0.85) and is_white_row(im, bottom - 1, left, right_end):
        bottom -= 1

    return im.crop((left, top, right_end, bottom))


def crop_single_hero(sheet_path, panel_id):
    grid = strip_outer_and_right_margin(sheet_path)
    cleaned = trim_white_edges(grid, thresh=240, inset=5)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, f"{panel_id}.png")
    cleaned.save(out_path, "PNG", optimize=True)
    return out_path, cleaned.size


def find_divider_in_band(grid, axis, start_frac, end_frac):
    gw, gh = grid.size
    if axis == "x":
        cands = [
            x for x in range(int(gw * start_frac), int(gw * end_frac))
            if is_white_col(grid, x, int(gh * 0.05), int(gh * 0.95))
        ]
        return (cands[0] + cands[-1]) // 2 if cands else int(gw * (start_frac + end_frac) / 2)
    else:
        cands = [
            y for y in range(int(gh * start_frac), int(gh * end_frac))
            if is_white_row(grid, y, int(gw * 0.05), int(gw * 0.95))
        ]
        return (cands[0] + cands[-1]) // 2 if cands else int(gh * (start_frac + end_frac) / 2)


def split_2x3_right_margin(sheet_path, panel_ids):
    grid = strip_outer_and_right_margin(sheet_path)
    gw, gh = grid.size

    # 2 columns -> 1 vertical divider near 50% (43%..57%)
    vx = find_divider_in_band(grid, "x", 0.43, 0.57)
    # 3 rows -> 2 horizontal dividers near 33.3% (27%..39%) and 66.7% (61%..73%)
    hy1 = find_divider_in_band(grid, "y", 0.27, 0.39)
    hy2 = find_divider_in_band(grid, "y", 0.61, 0.73)

    boxes = [
        (0, 0, vx, hy1),      # Row 1, Left
        (vx, 0, gw, hy1),     # Row 1, Right
        (0, hy1, vx, hy2),    # Row 2, Left
        (vx, hy1, gw, hy2),   # Row 2, Right
        (0, hy2, vx, gh),     # Row 3, Left
        (vx, hy2, gw, gh),    # Row 3, Right
    ]

    os.makedirs(OUT_DIR, exist_ok=True)
    results = []
    for pid, box in zip(panel_ids, boxes):
        cleaned = trim_white_edges(grid.crop(box), thresh=240, inset=6)
        out_path = os.path.join(OUT_DIR, f"{pid}.png")
        cleaned.save(out_path, "PNG", optimize=True)
        results.append((pid, out_path, cleaned.size))
    return results


def main():
    with open(PROMPTS_PATH, encoding="utf-8") as f:
        spec = json.load(f)

    manifest = {"generated": {}, "by_page": {}, "by_problem": {}}
    total = 0

    def register(panel, sheet_id, size):
        nonlocal total
        pid = panel["id"]
        entry = {
            "id": pid,
            "sheet_id": sheet_id,
            "path": f"../assets/illustrations/{pid}.png",
            "width": size[0],
            "height": size[1],
            "ratio": round(size[0] / size[1], 2),
            "target_page": panel.get("target_page"),
            "target_slot": panel.get("target_slot"),
            "target_problem": panel.get("target_problem"),
        }
        manifest["generated"][pid] = entry
        if panel.get("target_slot"):
            manifest["by_page"][panel["target_slot"]] = entry
        if panel.get("target_problem"):
            manifest["by_problem"][panel["target_problem"]] = entry
        total += 1

    for h in spec.get("heroes", []):
        sid = h["sheet_id"]
        raw_path = os.path.join(RAW_DIR, f"{sid}.png")
        if not os.path.exists(raw_path):
            print(f"SKIP {sid}: not found")
            continue
        out_path, size = crop_single_hero(raw_path, h["panel"]["id"])
        register(h["panel"], sid, size)
        print(f"  HERO {h['panel']['id']} ({size[0]}x{size[1]}, {size[0]/size[1]:.2f}:1) -> {out_path}")

    for sh in spec.get("scene_sheets_2x3", []):
        sid = sh["sheet_id"]
        raw_path = os.path.join(RAW_DIR, f"{sid}.png")
        if not os.path.exists(raw_path):
            print(f"SKIP {sid}: not found")
            continue
        pids = [p["id"] for p in sh["panels"]]
        cropped = split_2x3_right_margin(raw_path, pids)
        for panel, (pid, out_path, size) in zip(sh["panels"], cropped):
            register(panel, sid, size)
            print(f"  2x3  {pid} ({size[0]}x{size[1]}, {size[0]/size[1]:.2f}:1) -> {out_path}")

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"Updated {MANIFEST_PATH}: {total} illustrations ready.")


if __name__ == "__main__":
    main()
