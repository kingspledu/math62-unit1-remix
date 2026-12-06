"""Assemble, mathematically & structurally validate, and export data/unit_001_remix.json."""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from part1_intro_cycle1 import build_part1
from part2_cycle2 import build_part2
from part3_stage_c_closing import build_part3
from svg_assets import get_svg_registry


def check_latex_balance(text, ctx):
    if not isinstance(text, str):
        return []
    errs = []
    if text.count("$") % 2 != 0:
        errs.append(f"[{ctx}] Unbalanced '$' in: {text[:80]}")
    depth = 0
    for ch in text:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                errs.append(f"[{ctx}] Extra '}}' in: {text[:80]}")
                break
    if depth != 0:
        errs.append(f"[{ctx}] Unbalanced '{{}}' in: {text[:80]}")
    return errs


def walk_strings(obj, path="root"):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k == "svg_registry":
                continue
            yield from walk_strings(v, f"{path}.{k}")


def main():
    pages = build_part1() + build_part2() + build_part3()
    svgs = get_svg_registry()

    assert len(pages) == 28, f"Expected 28 pages, got {len(pages)}"
    page_nums = [p["page_number"] for p in pages]
    assert page_nums == list(range(7, 35)), f"Page numbers mismatch: {page_nums}"

    concepts = []
    types = []
    problems = []
    used_svgs = set()

    for p in pages:
        if p.get("svg_id"):
            used_svgs.add(p["svg_id"])
        if "concept" in p:
            concepts.append(p["concept"]["code"])
            if p["concept"].get("svg_id"):
                used_svgs.add(p["concept"]["svg_id"])
        for prob in p.get("problems", []):
            problems.append((p["page_number"], p["stage"], prob))
            if prob.get("svg_id"):
                used_svgs.add(prob["svg_id"])
        for col in p.get("columns", []):
            for item in col["items"]:
                if item["kind"] == "type_box":
                    types.append(item["data"]["type_num"])
                elif item["kind"] == "problem":
                    prob = item["data"]
                    problems.append((p["page_number"], p["stage"], prob))
                    if prob.get("svg_id"):
                        used_svgs.add(prob["svg_id"])

    assert concepts == ["1-1", "1-2", "1-3", "1-4", "1-5"], f"Concepts mismatch: {concepts}"
    assert types == [f"{i:03d}" for i in range(1, 25)], f"Types mismatch: {types}"
    prob_nums = [pr["number"] for _, _, pr in problems]
    assert prob_nums == [f"{i:03d}" for i in range(1, 119)], f"Problems mismatch: {len(prob_nums)}"

    missing_svgs = used_svgs - set(svgs.keys())
    assert not missing_svgs, f"Missing SVGs: {missing_svgs}"

    latex_errs = []
    for path, s in walk_strings(pages):
        latex_errs.extend(check_latex_balance(s, path))
    assert not latex_errs, "LaTeX errors:\n" + "\n".join(latex_errs[:20])

    for pnum, stage, pr in problems:
        assert pr["answer"].strip(), f"Empty answer for {pr['number']}"
        assert pr["solution"].strip(), f"Empty solution for {pr['number']}"

    out = {
        "meta": {
            "book_title": "초등수학 6-2 (정통 학습서 리믹스 판본)",
            "unit_number": 1,
            "unit_title": "1. 분수의 나눗셈",
            "page_range": "007~034",
            "total_pages": len(pages),
            "concepts_count": len(concepts),
            "types_count": len(types),
            "problems_count": len(problems),
            "svg_assets_count": len(used_svgs),
            "style": "orthodox_textbook",
        },
        "pages": pages,
        "svg_registry": svgs,
    }

    out_path = os.path.join(ROOT_DIR, "data", "unit_001_remix.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"SUCCESS: Built & verified {out_path}")
    print(f"  Pages: {len(pages)} (p.{page_nums[0]:03d}~{page_nums[-1]:03d})")
    print(f"  Concepts: {len(concepts)} | Types: {len(types)} | Problems: {len(problems)} + 1 closing activity")
    print(f"  SVG Assets: {len(used_svgs)} / {len(svgs)} verified | LaTeX errors: 0")


if __name__ == "__main__":
    main()
