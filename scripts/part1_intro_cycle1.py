"""Part 1: PAGE_007 (Unit Intro) + PAGE_008~010 (Stage A [1]) + PAGE_011~018 (Stage B [1])."""
from math_utils import (
    F, MF, tex_frac, tex_imp, raw_frac,
    solve_same_denom, solve_diff_denom, solve_nat_div_frac,
    make_problem, make_type_box,
)


def _drill_problem(num, title, items, solver_fn):
    """Build Stage A drill problem with sub-items (1)~(k) and exact verified answers/solutions."""
    sub_items = []
    ans_parts = []
    sol_lines = []
    for idx, args in enumerate(items, 1):
        expr, ans_tex, sol_tex = solver_fn(*args)
        sub_items.append({"label": f"({idx})", "expr": expr})
        ans_parts.append(f"({idx}) {ans_tex}")
        sol_lines.append(f"({idx}) {sol_tex}")
    return make_problem(
        num=num,
        difficulty="A",
        stem=title,
        sub_items=sub_items,
        answer_box=False,
        answer="  ".join(ans_parts),
        solution="\n".join(sol_lines),
    )


def _same_denom_item(a, b, d):
    _, ans_tex, sol = solve_same_denom(a, b, d)
    return f"$\\frac{{{a}}}{{{d}}} \\div \\frac{{{b}}}{{{d}}}$", ans_tex, sol


def _diff_denom_item(a, d1, b, d2):
    _, ans_tex, sol = solve_diff_denom(a, d1, b, d2)
    return f"$\\frac{{{a}}}{{{d1}}} \\div \\frac{{{b}}}{{{d2}}}$", ans_tex, sol


def _nat_div_item(n, a, d):
    _, ans_tex, sol = solve_nat_div_frac(n, a, d)
    return f"${n} \\div \\frac{{{a}}}{{{d}}}$", ans_tex, sol


def build_part1():
    pages = []

    # ------------------------------------------------------------------
    # PAGE_007: UNIT INTRO & 8-DAY STUDY PLAN
    # ------------------------------------------------------------------
    pages.append({
        "page_id": "PAGE_007",
        "page_number": 7,
        "stage": "INTRO",
        "page_type": "unit_intro",
        "layout_id": "LAYOUT_UNIT_INTRO",
        "unit_number": "1",
        "unit_title": "분수의 나눗셈",
        "unit_subtitle": "분모가 같은 나눗셈부터 대분수의 나눗셈과 심화 활용까지 한 번에 완성합니다.",
        "svg_id": "SVG_INTRO_BANNER",
        "learning_goals": [
            "분모가 같은 (분수)÷(분수)와 분모가 다른 (분수)÷(분수)의 계산 원리를 이해하고 능숙하게 계산할 수 있다.",
            "(자연수)÷(분수)와 (분수)÷(분수)를 분수의 곱셈으로 나타내어 계산할 수 있다.",
            "대분수의 나눗셈을 가분수로 고쳐 계산하고, 도형·속력·비율 등 다양한 문장제에 적용할 수 있다.",
        ],
        "study_plan": [
            {"day": "1일차", "stage": "A단계 [1]", "content": "개념 1-1 ~ 1-3 기본 다잡기", "pages": "008 ~ 010쪽", "items": "001 ~ 006"},
            {"day": "2일차", "stage": "B단계 [1]", "content": "유형 001 ~ 004 (분수÷분수·활용)", "pages": "011 ~ 013쪽", "items": "007 ~ 024"},
            {"day": "3일차", "stage": "B단계 [1]", "content": "유형 005 ~ 008 (최소/최대·자연수÷분수)", "pages": "014 ~ 016쪽", "items": "025 ~ 041"},
            {"day": "4일차", "stage": "B단계 [1]", "content": "유형 009 ~ 011 (활용·미지수·집중 공략)", "pages": "017 ~ 018쪽", "items": "042 ~ 051"},
            {"day": "5일차", "stage": "A단계 [2]", "content": "개념 1-4 ~ 1-5 곱셈 변환·대분수 나눗셈", "pages": "019 ~ 020쪽", "items": "052 ~ 055"},
            {"day": "6일차", "stage": "B단계 [2]", "content": "유형 012 ~ 017 (곱셈 변환·대분수 유형)", "pages": "021 ~ 024쪽", "items": "056 ~ 078"},
            {"day": "7일차", "stage": "B단계 [2]", "content": "유형 018 ~ 024 (도형·약속·수 카드·오계산)", "pages": "025 ~ 029쪽", "items": "079 ~ 102"},
            {"day": "8일차", "stage": "C단계 · 마무리", "content": "응용 도전하기 · 경시수준 · 수학 놀이터 +", "pages": "030 ~ 034쪽", "items": "103 ~ 118"},
        ],
        "problems": [],
    })

    # ------------------------------------------------------------------
    # PAGE_008: STAGE A [1] - CONCEPT 1-1
    # ------------------------------------------------------------------
    p001 = _drill_problem(
        1,
        "계산해 보시오.",
        [(6, 2, 7), (8, 4, 9), (9, 3, 11), (10, 5, 13), (12, 3, 17), (14, 7, 15), (15, 5, 19), (16, 4, 21)],
        _same_denom_item,
    )
    p002 = _drill_problem(
        2,
        "계산해 보시오.",
        [(5, 2, 7), (7, 3, 8), (8, 5, 11), (9, 4, 13), (11, 6, 15), (13, 5, 16), (14, 9, 17), (17, 6, 19)],
        _same_denom_item,
    )
    pages.append({
        "page_id": "PAGE_008",
        "page_number": 8,
        "stage": "A",
        "stage_label": "A단계 기본 다잡기 [1]",
        "page_type": "stage_a_concept",
        "layout_id": "LAYOUT_STAGE_A_SPLIT",
        "concept": {
            "code": "1-1",
            "title": "분모가 같은 (분수)÷(분수)",
            "type_links": "유형 001, 002, 004, 005",
            "notes": [
                {"label": "핵심 1", "text": "분모가 같으면 단위분수의 개수끼리 나누는 것과 같으므로 분자끼리만 나누어 몫을 구합니다."},
                {"label": "핵심 2", "text": "분자끼리 나누어떨어지지 않을 때에는 몫을 분수로 나타내고, 가분수는 대분수로 고칩니다."},
            ],
            "rules": [
                {
                    "heading": "(1) 분자끼리 나누어떨어지는 경우",
                    "body": "분모가 같은 분수의 나눗셈은 분자끼리 나누어 계산합니다.",
                    "example": r"예 $\frac{8}{9} \div \frac{2}{9} = 8 \div 2 = 4$",
                },
                {
                    "heading": "(2) 분자끼리 나누어떨어지지 않는 경우",
                    "body": "분자끼리 나눈 몫을 분수로 나타내고, 기약분수 또는 대분수로 정리합니다.",
                    "example": r"예 $\frac{7}{10} \div \frac{3}{10} = 7 \div 3 = \frac{7}{3} = 2\frac{1}{3}$",
                },
            ],
        },
        "problems": [p001, p002],
    })

    # ------------------------------------------------------------------
    # PAGE_009: STAGE A [1] - CONCEPT 1-2
    # ------------------------------------------------------------------
    p003 = _drill_problem(
        3,
        "통분하여 계산해 보시오.",
        [(3, 4, 1, 8), (4, 5, 2, 15), (5, 6, 5, 12), (2, 3, 1, 9), (5, 7, 5, 14), (7, 8, 1, 4), (3, 5, 3, 20), (5, 9, 1, 3)],
        _diff_denom_item,
    )
    p004 = _drill_problem(
        4,
        "계산해 보시오.",
        [(2, 3, 3, 5), (3, 4, 2, 5), (5, 6, 3, 4), (4, 7, 2, 3), (5, 8, 2, 3), (7, 9, 5, 6), (5, 6, 4, 9), (7, 10, 3, 4)],
        _diff_denom_item,
    )
    pages.append({
        "page_id": "PAGE_009",
        "page_number": 9,
        "stage": "A",
        "stage_label": "A단계 기본 다잡기 [1]",
        "page_type": "stage_a_concept",
        "layout_id": "LAYOUT_STAGE_A_SPLIT",
        "concept": {
            "code": "1-2",
            "title": "분모가 다른 (분수)÷(분수)",
            "type_links": "유형 003~006, 010, 011",
            "notes": [
                {"label": "핵심 1", "text": "두 분모의 최소공배수를 공통분모로 하여 통분하면 계산이 가장 간단해집니다."},
                {"label": "핵심 2", "text": "통분한 뒤에는 분모가 같은 나눗셈과 동일하게 분자끼리 나누어 몫을 구합니다."},
            ],
            "rules": [
                {
                    "heading": "(1) 두 분수를 통분하여 분자끼리 나누기",
                    "body": "분모가 다른 두 분수를 먼저 통분한 다음 분자끼리 나누어 계산합니다.",
                    "example": r"예 $\frac{3}{4} \div \frac{3}{8} = \frac{6}{8} \div \frac{3}{8} = 6 \div 3 = 2$",
                },
                {
                    "heading": "(2) 몫이 분수인 경우 기약분수·대분수로 정리하기",
                    "body": "통분 후 분자끼리 나누어떨어지지 않으면 분수로 나타내고 약분합니다.",
                    "example": r"예 $\frac{4}{5} \div \frac{2}{3} = \frac{12}{15} \div \frac{10}{15} = 12 \div 10 = \frac{12}{10} = 1\frac{1}{5}$",
                },
            ],
        },
        "problems": [p003, p004],
    })

    # ------------------------------------------------------------------
    # PAGE_010: STAGE A [1] - CONCEPT 1-3
    # ------------------------------------------------------------------
    p005 = _drill_problem(
        5,
        "계산해 보시오.",
        [(3, 1, 4), (5, 1, 6), (4, 1, 7), (7, 1, 5), (6, 2, 5), (8, 4, 7), (9, 3, 8), (10, 5, 6)],
        _nat_div_item,
    )
    p006 = _drill_problem(
        6,
        "계산해 보시오.",
        [(4, 3, 5), (5, 2, 7), (7, 4, 9), (6, 5, 8), (9, 4, 5), (8, 5, 6), (11, 3, 4), (7, 6, 7)],
        _nat_div_item,
    )
    pages.append({
        "page_id": "PAGE_010",
        "page_number": 10,
        "stage": "A",
        "stage_label": "A단계 기본 다잡기 [1]",
        "page_type": "stage_a_concept",
        "layout_id": "LAYOUT_STAGE_A_SPLIT",
        "concept": {
            "code": "1-3",
            "title": "(자연수)÷(분수)",
            "type_links": "유형 007~011, 019",
            "svg_id": "SVG_P010_CONCEPT",
            "notes": [
                {"label": "핵심 1", "text": "자연수를 단위분수로 나누면 자연수에 분모를 곱한 값과 같습니다."},
                {"label": "핵심 2", "text": "자연수가 분자로 나누어떨어지지 않으면 분수의 분모와 분자를 바꾸어 곱합니다."},
            ],
            "rules": [
                {
                    "heading": "(1) (자연수)÷(단위분수) 계산하기",
                    "body": "자연수에 나누는 단위분수의 분모를 곱하여 계산합니다.",
                    "example": r"예 $3 \div \frac{1}{5} = 3 \times 5 = 15$",
                },
                {
                    "heading": "(2) (자연수)÷(진분수) 계산하기",
                    "body": "자연수를 분자로 먼저 나눈 뒤 분모를 곱하거나, 분모와 분자를 바꾸어 곱합니다.",
                    "example": r"예 $6 \div \frac{3}{4} = (6 \div 3) \times 4 = 8$, $\quad 5 \div \frac{3}{4} = 5 \times \frac{4}{3} = 6\frac{2}{3}$",
                },
            ],
        },
        "problems": [p005, p006],
    })

    # ------------------------------------------------------------------
    # PAGE_011: STAGE B [1] - TYPE 001 & TYPE 002 (007~012)
    # ------------------------------------------------------------------
    t001 = make_type_box(
        1,
        "분모가 같은 (분수)÷(분수) ; 나누어떨어지는 경우",
        "008쪽 1-1",
        ["분모가 같으면 분자끼리 나누어 몫을 구합니다.", "분자끼리 나누어떨어지면 몫은 자연수입니다."],
        r"예 $\frac{14}{15} \div \frac{2}{15} = 14 \div 2 = 7$",
    )
    t002 = make_type_box(
        2,
        "분모가 같은 (분수)÷(분수) ; 나누어떨어지지 않는 경우",
        "008쪽 1-1",
        ["분자끼리 나눈 몫을 분수로 나타냅니다.", "가분수는 대분수로, 약분할 수 있으면 기약분수로 고칩니다."],
        r"예 $\frac{9}{13} \div \frac{4}{13} = 9 \div 4 = \frac{9}{4} = 2\frac{1}{4}$",
    )
    # 007: 12/19 ÷ 4/19 = 3
    a007, t007, s007 = solve_same_denom(12, 4, 19)
    # 008: compare 14/15 ÷ 2/15 (=7) vs 18/19 ÷ 3/19 (=6) -> >
    a008_l, _, s008_l = solve_same_denom(14, 2, 15)
    a008_r, _, s008_r = solve_same_denom(18, 3, 19)
    assert a008_l > a008_r
    # 009: number line ticks=11, 가=3/11, 나=9/11 -> 나 ÷ 가 = 3
    a009, t009, s009 = solve_same_denom(9, 3, 11)
    # 010: □/17 ÷ 3/17 = 5 -> □ = 15
    assert F(15, 17) / F(3, 17) == 5
    # 011: 10/13 ÷ 3/13 = 3 1/3
    a011, t011, s011 = solve_same_denom(10, 3, 13)
    # 012: 11/16 ÷ 4/16 = 2 3/4
    a012, t012, s012 = solve_same_denom(11, 4, 16)

    pages.append({
        "page_id": "PAGE_011",
        "page_number": 11,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t001},
                    {"kind": "problem", "data": make_problem(
                        7, "B0",
                        "그림을 보고 빈 곳에 알맞은 수를 써넣으시오.",
                        t007, s007, badges=["대표 문제"], svg_id="SVG_P011_007"
                    )},
                    {"kind": "problem", "data": make_problem(
                        8, "B0",
                        r"두 나눗셈의 몫의 크기를 비교하여 $\bigcirc$ 안에 $>$, $=$, $<$를 알맞게 써넣으시오."
                        + "\n" + r"$\frac{14}{15} \div \frac{2}{15} \;\bigcirc\; \frac{18}{19} \div \frac{3}{19}$",
                        "$>$",
                        f"(왼쪽) {s008_l}\n(오른쪽) {s008_r}\n$7 > 6$이므로 $>$입니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        9, "B0",
                        "수직선에서 ㉯가 나타내는 수는 ㉮가 나타내는 수의 몇 배인지 구하시오.",
                        f"{t009}배",
                        f"㉮는 $\\frac{{3}}{{11}}$, ㉯는 $\\frac{{9}}{{11}}$입니다.\n{s009}이므로 $3$배입니다.",
                        svg_id="SVG_P011_009", answer_unit="배"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        10, "B+",
                        r"$\square$ 안에 알맞은 자연수를 구하시오." + "\n" + r"$\frac{\square}{17} \div \frac{3}{17} = 5$",
                        "$15$",
                        r"$\frac{\square}{17} \div \frac{3}{17} = \square \div 3 = 5$이므로 $\square = 5 \times 3 = 15$입니다.",
                    )},
                    {"kind": "type_box", "data": t002},
                    {"kind": "problem", "data": make_problem(
                        11, "B0",
                        r"그림을 보고 $\frac{10}{13} \div \frac{3}{13}$의 몫을 구하시오.",
                        t011, s011, badges=["대표 문제"], svg_id="SVG_P011_011"
                    )},
                    {"kind": "problem", "data": make_problem(
                        12, "B0",
                        r"몫이 가장 큰 나눗셈의 기호를 쓰시오."
                        + "\n" + r"㉠ $\frac{11}{16} \div \frac{4}{16} \qquad$ ㉡ $\frac{9}{14} \div \frac{4}{14} \qquad$ ㉢ $\frac{13}{15} \div \frac{5}{15}$",
                        "㉠",
                        r"㉠ $11 \div 4 = 2\frac{3}{4}$, ㉡ $9 \div 4 = 2\frac{1}{4}$, ㉢ $13 \div 5 = 2\frac{3}{5}$."
                        + "\n" + r"통분하면 $\frac{3}{4} = \frac{15}{20} > \frac{3}{5} = \frac{12}{20} > \frac{1}{4} = \frac{5}{20}$이므로 ㉠이 가장 큽니다.",
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_012: STAGE B [1] - TYPE 003 (013~018)
    # ------------------------------------------------------------------
    t003 = make_type_box(
        3,
        "분모가 다른 (분수)÷(분수)",
        "009쪽 1-2",
        ["두 분모의 최소공배수로 통분합니다.", "분모가 같아지면 분자끼리 나누어 몫을 구합니다."],
        r"예 $\frac{5}{6} \div \frac{5}{12} = \frac{10}{12} \div \frac{5}{12} = 10 \div 5 = 2$",
    )
    a013, t013, s013 = solve_diff_denom(4, 5, 2, 15)
    a014, t014, s014 = solve_diff_denom(5, 8, 3, 4)
    a015, t015, s015 = solve_diff_denom(9, 12, 2, 12)  # 나=9/12=3/4, 가=2/12=1/6
    a016, t016, s016 = solve_diff_denom(7, 10, 2, 5)
    a017, t017, s017 = solve_diff_denom(5, 6, 4, 9)
    a018, t018, s018 = solve_diff_denom(11, 12, 3, 8)

    pages.append({
        "page_id": "PAGE_012",
        "page_number": 12,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t003},
                    {"kind": "problem", "data": make_problem(
                        13, "B0",
                        r"통분하여 계산해 보시오." + "\n" + r"$\frac{4}{5} \div \frac{2}{15}$",
                        t013, s013, badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        14, "B0",
                        r"계산 결과가 $1$보다 작은 것을 찾아 기호를 쓰시오."
                        + "\n" + r"㉠ $\frac{5}{8} \div \frac{3}{4} \qquad$ ㉡ $\frac{7}{9} \div \frac{2}{3} \qquad$ ㉢ $\frac{5}{6} \div \frac{3}{5}$",
                        "㉠",
                        f"㉠ {s014} ($<1$)\n㉡ $\\frac{{7}}{{9}} \\div \\frac{{6}}{{9}} = 1\\frac{{1}}{{6}}$ ($>1$)\n㉢ $\\frac{{25}}{{30}} \\div \\frac{{18}}{{30}} = 1\\frac{{7}}{{18}}$ ($>1$)\n따라서 ㉠입니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        15, "B+",
                        "수직선에서 ㉯가 나타내는 수를 ㉮가 나타내는 수로 나눈 몫을 구하시오.",
                        t015,
                        r"㉮는 $\frac{2}{12}$, ㉯는 $\frac{9}{12}$입니다." + "\n" + s015,
                        svg_id="SVG_P012_015"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        16, "B0",
                        r"$\frac{7}{10}$은 $\frac{2}{5}$의 몇 배인지 구하시오.",
                        f"{t016}배", s016, answer_unit="배"
                    )},
                    {"kind": "problem", "data": make_problem(
                        17, "B0",
                        r"두 수의 크기를 비교하여 큰 수를 작은 수로 나눈 몫을 구하시오."
                        + "\n" + r"$\frac{5}{6}, \quad \frac{4}{9}$",
                        t017,
                        r"$\frac{5}{6} = \frac{15}{18}$, $\frac{4}{9} = \frac{8}{18}$이므로 큰 수는 $\frac{5}{6}$입니다." + "\n" + s017,
                    )},
                    {"kind": "problem", "data": make_problem(
                        18, "B0",
                        r"$\frac{11}{12} \div \frac{3}{8}$을 통분하여 계산하는 풀이 과정을 쓰고, 답을 구하시오.",
                        t018, s018,
                        badges=["서술형"],
                        narrative_steps=["1단계: 두 분수의 분모를 최소공배수로 통분하기", "2단계: 분자끼리 나누어 대분수로 나타내기"],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_013: STAGE B [1] - TYPE 004 (019~024)
    # ------------------------------------------------------------------
    t004 = make_type_box(
        4,
        "(분수)÷(분수)의 활용",
        "008쪽 1-1, 009쪽 1-2",
        ["전체 양을 한 번에 나누어 담는 양으로 나눕니다.", "(전체 양) ÷ (한 묶음의 양) = (묶음 수)"],
        r"예 보리 $\frac{12}{13}\text{ kg}$을 한 봉지에 $\frac{3}{13}\text{ kg}$씩 담으면 $\frac{12}{13} \div \frac{3}{13} = 4$(봉지)",
        tag="문해력",
    )
    a019, t019, s019 = solve_same_denom(15, 3, 16)
    a020, t020, s020 = solve_diff_denom(5, 6, 1, 12)
    a021, t021, s021 = solve_diff_denom(7, 8, 1, 4)
    a022, t022, s022 = solve_diff_denom(4, 5, 2, 15)
    a023, t023, s023 = solve_diff_denom(9, 10, 3, 20)
    a024, t024, s024 = solve_diff_denom(11, 12, 1, 6)

    pages.append({
        "page_id": "PAGE_013",
        "page_number": 13,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t004},
                    {"kind": "problem", "data": make_problem(
                        19, "B0",
                        r"현미 $\frac{15}{16}\text{ kg}$을 한 봉지에 $\frac{3}{16}\text{ kg}$씩 똑같이 나누어 담으려고 합니다. 몇 봉지에 담을 수 있습니까?",
                        f"{t019}봉지", s019, badges=["대표 문제"], answer_unit="봉지"
                    )},
                    {"kind": "problem", "data": make_problem(
                        20, "B0",
                        r"주스 $\frac{5}{6}\text{ L}$를 한 컵에 $\frac{1}{12}\text{ L}$씩 나누어 따르면 모두 몇 컵이 됩니까?",
                        f"{t020}컵", s020, answer_unit="컵"
                    )},
                    {"kind": "problem", "data": make_problem(
                        21, "B0",
                        r"길이가 $\frac{7}{8}\text{ m}$인 끈을 $\frac{1}{4}\text{ m}$씩 자르면 몇 도막이 되고, 몇 $\text{m}$가 남는지 구하지 않고 몇 배인지 분수로 나타내시오.",
                        f"{t021}배", s021, answer_unit="배"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        22, "B0",
                        r"물감 $\frac{4}{5}\text{ L}$를 한 통에 $\frac{2}{15}\text{ L}$씩 나누어 담으면 모두 몇 통이 됩니까?",
                        f"{t022}통", s022, answer_unit="통"
                    )},
                    {"kind": "problem", "data": make_problem(
                        23, "B0",
                        r"넓이가 $\frac{9}{10}\text{ m}^2$인 화단을 $\frac{3}{20}\text{ m}^2$씩 똑같이 나누어 꽃을 심으려고 합니다. 모두 몇 구역으로 나눌 수 있습니까?",
                        f"{t023}구역", s023, answer_unit="구역"
                    )},
                    {"kind": "problem", "data": make_problem(
                        24, "B0",
                        r"밀가루 $\frac{11}{12}\text{ kg}$이 있습니다. 쿠키 한 판을 굽는 데 밀가루 $\frac{1}{6}\text{ kg}$이 필요하다면, 가지고 있는 밀가루는 쿠키 한 판에 필요한 양의 몇 배인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{t024}배", s024,
                        badges=["서술형"],
                        narrative_steps=["1단계: 두 분수를 통분하여 나눗셈 식 세우기", "2단계: 몫을 대분수로 나타내어 답 구하기"],
                        answer_unit="배"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_014: STAGE B [1] - TYPE 005 (025~030)
    # ------------------------------------------------------------------
    t005 = make_type_box(
        5,
        "최소(최대)의 활용",
        "008쪽 1-1, 009쪽 1-2",
        ["나눗셈의 몫이 대분수(자연수 + 진분수)일 때 상황에 맞게 올림·버림합니다.", "모두 담는 데 필요한 최소 그릇 수 → 몫의 자연수 + 1", "완전하게 만들 수 있는 최대 개수 → 몫의 자연수 부분"],
        r"예 $\frac{7}{8} \div \frac{3}{16} = 4\frac{2}{3}$ → 최대 $4$개 완성, 모두 담으려면 최소 $5$통 필요",
    )
    a025, _, s025 = solve_diff_denom(5, 6, 3, 16)  # 40/9 = 4 4/9 -> 최소 5봉지
    assert a025 == F(40, 9)
    a026, _, s026 = solve_diff_denom(7, 8, 1, 5)   # 35/8 = 4 3/8 -> 최대 4개
    assert a026 == F(35, 8)
    a027, _, s027 = solve_same_denom(11, 2, 12)    # 5 1/2 -> 최대 5도막, 남는 끈 1/12 m
    assert a027 == F(11, 2)
    a028, _, s028 = solve_diff_denom(9, 10, 2, 7)  # 63/20 = 3 3/20 -> 최소 4병
    assert a028 == F(63, 20)
    a029, _, s029 = solve_diff_denom(11, 12, 3, 10)  # 55/18 = 3 1/18 -> 최대 3명, 남는 양 11/12 - 9/10 = 1/60
    assert F(11, 12) - 3 * F(3, 10) == F(1, 60)
    a030, _, s030 = solve_diff_denom(13, 15, 2, 9)  # 39/10 = 3 9/10 -> 최소 4개
    assert a030 == F(39, 10)

    pages.append({
        "page_id": "PAGE_014",
        "page_number": 14,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t005},
                    {"kind": "problem", "data": make_problem(
                        25, "B0",
                        r"설탕 $\frac{5}{6}\text{ kg}$을 한 봉지에 $\frac{3}{16}\text{ kg}$씩 나누어 담으려고 합니다. 설탕을 남김없이 모두 담으려면 봉지는 적어도 몇 장 필요합니까?",
                        "$5$장",
                        f"{s025}\n$4$봉지에 담고도 설탕이 남으므로 모두 담으려면 적어도 $4 + 1 = 5$(장) 필요합니다.",
                        badges=["대표 문제"], answer_unit="장"
                    )},
                    {"kind": "problem", "data": make_problem(
                        26, "B0",
                        r"리본 $\frac{7}{8}\text{ m}$로 매듭을 하나 만드는 데 $\frac{1}{5}\text{ m}$가 필요합니다. 이 리본으로 매듭을 최대 몇 개까지 만들 수 있습니까?",
                        "$4$개",
                        f"{s026}\n몫의 자연수 부분이 $4$이므로 최대 $4$개 만들 수 있습니다.",
                        answer_unit="개"
                    )},
                    {"kind": "problem", "data": make_problem(
                        27, "B+",
                        r"그림과 같이 길이가 $\frac{11}{12}\text{ m}$인 테이프를 $\frac{2}{12}\text{ m}$씩 자르면 최대 몇 도막이 되고, 몇 $\text{m}$가 남습니까?",
                        r"$5$도막, $\frac{1}{12}\text{ m}$",
                        f"{s027}\n최대 $5$도막이 되고, 남은 테이프의 길이는 $\\frac{{11}}{{12}} - \\frac{{10}}{{12}} = \\frac{{1}}{{12}}(\\text{{m}})$입니다.",
                        svg_id="SVG_P014_027"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        28, "B0",
                        r"우유 $\frac{9}{10}\text{ L}$를 한 병에 $\frac{2}{7}\text{ L}$씩 나누어 담으려고 합니다. 우유를 모두 담으려면 병은 최소 몇 개 필요합니까?",
                        "$4$개",
                        f"{s028}\n$3$병에 담고 남는 우유를 담을 병이 $1$개 더 필요하므로 최소 $4$개입니다.",
                        answer_unit="개"
                    )},
                    {"kind": "problem", "data": make_problem(
                        29, "B0",
                        r"포도 주스 $\frac{11}{12}\text{ L}$를 한 사람에게 $\frac{3}{10}\text{ L}$씩 나누어 주면 최대 몇 명에게 줄 수 있고, 남는 주스는 몇 $\text{L}$입니까?",
                        r"$3$명, $\frac{1}{60}\text{ L}$",
                        f"{s029}\n최대 $3$명에게 줄 수 있고, 남는 주스는 $\\frac{{11}}{{12}} - \\frac{{9}}{{10}} = \\frac{{55}}{{60}} - \\frac{{54}}{{60}} = \\frac{{1}}{{60}}(\\text{{L}})$입니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        30, "B+",
                        r"쌀 $\frac{13}{15}\text{ kg}$을 한 그릇에 $\frac{2}{9}\text{ kg}$씩 나누어 담으려고 합니다. 쌀을 남김없이 담는 데 필요한 그릇은 적어도 몇 개인지 풀이 과정을 쓰고, 답을 구하시오.",
                        "$4$개",
                        f"{s030}\n$3$그릇에 담고 남는 쌀을 담을 그릇이 $1$개 더 필요하므로 적어도 $4$개입니다.",
                        badges=["서술형"],
                        narrative_steps=["1단계: 전체 쌀의 양을 한 그릇의 양으로 나누기", "2단계: 남는 쌀을 고려하여 최소 그릇 수 구하기"],
                        answer_unit="개"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_015: STAGE B [1] - TYPE 006 & TYPE 007 (031~035)
    # ------------------------------------------------------------------
    t006 = make_type_box(
        6,
        "(분수)÷(분수)의 활용 ; 시간, 거리",
        "009쪽 1-2",
        ["같은 빠르기로 이동할 때 (1시간 동안 간 거리) = (간 거리) ÷ (걸린 시간)", "(1 km 가는 데 걸린 시간) = (걸린 시간) ÷ (간 거리)"],
        r"예 $\frac{3}{4}$시간 동안 $\frac{9}{10}\text{ km}$ 이동 → 1시간 거리: $\frac{9}{10} \div \frac{3}{4} = 1\frac{1}{5}\text{ km}$",
    )
    t007 = make_type_box(
        7,
        "(자연수)÷(단위분수)",
        "010쪽 1-3",
        [r"$\text{㉠} \div \frac{1}{\blacksquare} = \text{㉠} \times \blacksquare$"],
        r"예 $5 \div \frac{1}{6} = 5 \times 6 = 30$",
    )
    a031, t031, s031 = solve_diff_denom(7, 8, 3, 4)   # 1 1/6 km
    a032, t032, s032 = solve_diff_denom(5, 12, 5, 6)  # 1/2 시간
    a033, t033, s033 = solve_nat_div_frac(7, 1, 8)    # 56
    a034, t034, s034 = solve_nat_div_frac(6, 1, 9)    # 54
    # 035: 4 ÷ 1/□ = 28 -> □ = 7
    assert F(4) / F(1, 7) == 28

    pages.append({
        "page_id": "PAGE_015",
        "page_number": 15,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t006},
                    {"kind": "problem", "data": make_problem(
                        31, "B0",
                        r"민수는 일정한 빠르기로 $\frac{3}{4}$시간 동안 $\frac{7}{8}\text{ km}$를 걸었습니다. 민수가 $1$시간 동안 걸은 거리는 몇 $\text{km}$입니까?",
                        f"{t031} $\\text{{km}}$", s031, badges=["대표 문제"], answer_unit="km"
                    )},
                    {"kind": "problem", "data": make_problem(
                        32, "B+",
                        r"일정한 빠르기로 달리는 자전거가 $\frac{5}{6}\text{ km}$를 가는 데 $\frac{5}{12}$시간이 걸렸습니다. 이 자전거가 $1\text{ km}$를 가는 데 걸리는 시간은 몇 시간인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{t032}시간", s032,
                        badges=["서술형"],
                        narrative_steps=["1단계: 1 km 이동 시간을 구하는 나눗셈 식 세우기", "2단계: 통분하여 계산하고 기약분수로 답 구하기"],
                        answer_unit="시간"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t007},
                    {"kind": "problem", "data": make_problem(
                        33, "B0",
                        r"계산해 보시오." + "\n" + r"$7 \div \frac{1}{8}$",
                        t033, s033, badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        34, "B0",
                        r"사과 $6$개를 한 사람에게 $\frac{1}{9}$개씩 나누어 주면 모두 몇 명에게 줄 수 있습니까?",
                        f"{t034}명", s034, answer_unit="명"
                    )},
                    {"kind": "problem", "data": make_problem(
                        35, "B0",
                        r"$\square$ 안에 알맞은 자연수를 구하시오." + "\n" + r"$4 \div \frac{1}{\square} = 28$",
                        "$7$",
                        r"$4 \div \frac{1}{\square} = 4 \times \square = 28$이므로 $\square = 28 \div 4 = 7$입니다.",
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_016: STAGE B [1] - TYPE 008 (036~041)
    # ------------------------------------------------------------------
    t008 = make_type_box(
        8,
        "(자연수)÷(분수)",
        "010쪽 1-3",
        [r"$\text{㉠} \div \frac{\blacktriangle}{\blacksquare} = (\text{㉠} \div \blacktriangle) \times \blacksquare$", r"자연수가 분자로 나누어떨어지지 않으면 $\text{㉠} \times \frac{\blacksquare}{\blacktriangle}$으로 계산합니다."],
        r"예 $8 \div \frac{4}{5} = (8 \div 4) \times 5 = 10$",
    )
    a036, t036, s036 = solve_nat_div_frac(6, 3, 5)   # 10
    a037, t037, s037 = solve_nat_div_frac(9, 4, 7)   # 15 3/4
    a038, t038, s038 = solve_nat_div_frac(4, 2, 5)   # 10
    a039, t039, s039 = solve_nat_div_frac(12, 5, 6)  # 14 2/5
    a040, t040, s040 = solve_nat_div_frac(7, 3, 8)   # 18 2/3
    # 041: 10 ÷ 4/9 = 22 1/2, 8 ÷ 3/7 = 18 2/3 -> difference = 3 5/6
    a041_a, _, s041_a = solve_nat_div_frac(10, 4, 9)
    a041_b, _, s041_b = solve_nat_div_frac(8, 3, 7)
    a041 = a041_a - a041_b
    assert a041 == F(23, 6)

    pages.append({
        "page_id": "PAGE_016",
        "page_number": 16,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t008},
                    {"kind": "problem", "data": make_problem(
                        36, "B-",
                        "그림을 보고 빈 곳에 알맞은 수를 써넣으시오.",
                        t036, s036, badges=["대표 문제"], svg_id="SVG_P016_036"
                    )},
                    {"kind": "problem", "data": make_problem(
                        37, "B0",
                        r"계산해 보시오." + "\n" + r"$9 \div \frac{4}{7}$",
                        t037, s037
                    )},
                    {"kind": "problem", "data": make_problem(
                        38, "B0",
                        r"수직선에 표시된 분수 $\frac{2}{5}$로 자연수 $4$를 나눈 몫을 구하시오.",
                        t038, s038, svg_id="SVG_P016_038"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        39, "B0",
                        r"계산 결과가 가장 큰 것을 찾아 기호를 쓰시오."
                        + "\n" + r"㉠ $12 \div \frac{5}{6} \qquad$ ㉡ $10 \div \frac{5}{7} \qquad$ ㉢ $9 \div \frac{3}{4}$",
                        "㉠",
                        f"㉠ {s039}\n㉡ $10 \\div \\frac{{5}}{{7}} = 14$\n㉢ $9 \\div \\frac{{3}}{{4}} = 12$\n따라서 ㉠이 가장 큽니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        40, "B0",
                        r"$7$은 $\frac{3}{8}$의 몇 배입니까?",
                        f"{t040}배", s040, answer_unit="배"
                    )},
                    {"kind": "problem", "data": make_problem(
                        41, "B+",
                        r"두 나눗셈의 몫의 차를 구하시오."
                        + "\n" + r"$10 \div \frac{4}{9}, \qquad 8 \div \frac{3}{7}$",
                        tex_frac(a041),
                        f"{s041_a}, {s041_b}\n차: $22\\frac{{1}}{{2}} - 18\\frac{{2}}{{3}} = 22\\frac{{3}}{{6}} - 18\\frac{{4}}{{6}} = 3\\frac{{5}}{{6}}$",
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_017: STAGE B [1] - TYPE 009 (042~046)
    # ------------------------------------------------------------------
    t009 = make_type_box(
        9,
        "(자연수)÷(분수)의 활용",
        "010쪽 1-3",
        ["자연수로 주어진 전체 양을 분수로 주어진 기준 양으로 나눕니다.", "나누어떨어지지 않으면 문제에서 묻는 조건(최대/최소/남는 양)을 확인합니다."],
        r"예 끈 $6\text{ m}$를 $\frac{3}{4}\text{ m}$씩 자르면 $6 \div \frac{3}{4} = 8$(도막)",
        tag="문해력",
    )
    a042, t042, s042 = solve_nat_div_frac(8, 2, 5)   # 20개
    a043, t043, s043 = solve_nat_div_frac(5, 3, 8)   # 13 1/3 -> 최대 13봉지
    a044, t044, s044 = solve_nat_div_frac(9, 3, 7)   # 21시간
    a045, t045, s045 = solve_nat_div_frac(6, 4, 9)   # 13 1/2 -> 최소 14통
    a046, t046, s046 = solve_nat_div_frac(7, 5, 6)   # 8 2/5 -> 최대 8개, 남는 양 7 - 8*(5/6) = 1/3
    assert F(7) - 8 * F(5, 6) == F(1, 3)

    pages.append({
        "page_id": "PAGE_017",
        "page_number": 17,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_TWO_COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t009},
                    {"kind": "problem", "data": make_problem(
                        42, "B0",
                        r"철사 $\frac{2}{5}\text{ m}$로 고리 한 개를 만들 수 있습니다. 철사 $8\text{ m}$로는 똑같은 고리를 몇 개 만들 수 있습니까?",
                        f"{t042}개", s042, badges=["대표 문제"], answer_unit="개"
                    )},
                    {"kind": "problem", "data": make_problem(
                        43, "B0",
                        r"콩 $5\text{ kg}$을 한 봉지에 $\frac{3}{8}\text{ kg}$씩 담으면 가득 채운 봉지는 최대 몇 봉지입니까?",
                        "$13$봉지",
                        f"{s043}\n몫의 자연수 부분이 $13$이므로 가득 채운 봉지는 최대 $13$봉지입니다.",
                        answer_unit="봉지"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        44, "B0",
                        r"수도꼭지에서 $1$시간 동안 $\frac{3}{7}\text{ L}$의 물이 일정하게 나옵니다. 물 $9\text{ L}$를 받으려면 몇 시간이 걸립니까?",
                        f"{t044}시간", s044, answer_unit="시간"
                    )},
                    {"kind": "problem", "data": make_problem(
                        45, "B0",
                        r"페인트 $6\text{ L}$를 한 통에 $\frac{4}{9}\text{ L}$씩 나누어 담으려고 합니다. 페인트를 모두 담으려면 통은 적어도 몇 개 필요합니까?",
                        "$14$개",
                        f"{s045}\n$13$통에 담고 남는 페인트를 담을 통이 $1$개 더 필요하므로 적어도 $14$개입니다.",
                        answer_unit="개"
                    )},
                    {"kind": "problem", "data": make_problem(
                        46, "B+",
                        r"천 $7\text{ m}$로 앞치마를 만들려고 합니다. 앞치마 한 벌에 천 $\frac{5}{6}\text{ m}$가 필요하다면 최대 몇 벌 만들 수 있고, 남는 천은 몇 $\text{m}$인지 풀이 과정을 쓰고, 답을 구하시오.",
                        r"$8$벌, $\frac{1}{3}\text{ m}$",
                        f"{s046}이므로 최대 $8$벌 만들 수 있습니다.\n남는 천: $7 - \\frac{{5}}{{6}} \\times 8 = 7 - 6\\frac{{2}}{{3}} = \\frac{{1}}{{3}}(\\text{{m}})$",
                        badges=["서술형"],
                        narrative_steps=["1단계: 만들 수 있는 앞치마의 최대 벌 수 구하기", "2단계: 사용하고 남는 천의 길이 구하기"],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_018: STAGE B [1] - TYPE 010 & TYPE 011 [FOCUS] (047~051)
    # ------------------------------------------------------------------
    t010 = make_type_box(
        10,
        "□ 안에 들어갈 수 있는 수 구하기",
        "009쪽 1-2, 010쪽 1-3",
        ["나눗셈을 곱셈으로 고치거나 통분하여 □가 포함된 식을 간단히 합니다.", "부등식을 만족하는 자연수의 범위를 구해 가장 작은(큰) 수를 찾습니다."],
        r"예 $4 \div \frac{2}{\square} > 10 \rightarrow 2 \times \square > 10 \rightarrow \square > 5$ (가장 작은 자연수: $6$)",
    )
    t011 = make_type_box(
        11,
        "곱셈식에서 모르는 수 구하기",
        "009쪽 1-2, 010쪽 1-3",
        [r"[1단계] $\square \times \text{㉮} = \text{㉯}$에서 $\square = \text{㉯} \div \text{㉮}$로 식을 세웁니다.", "[2단계] 분수의 나눗셈을 계산하여 모르는 수를 구합니다."],
        r"예 $\square \times \frac{3}{8} = \frac{9}{10} \rightarrow \square = \frac{9}{10} \div \frac{3}{8} = 2\frac{2}{5}$",
        is_focus=True,
    )
    # 047: 6 ÷ (3/□) > 14 -> 2*□ > 14 -> □ > 7 -> min natural = 8
    assert F(6) / F(3, 8) == 16 and F(6) / F(3, 7) == 14
    # 048: 3/4 ÷ 3/□ < 3 -> □/4 < 3 -> □ < 12 -> 1~11 (11개)
    assert F(3, 4) / F(3, 11) < 3 and F(3, 4) / F(3, 12) == 3
    # 049: □ × 3/8 = 9/10 -> □ = 9/10 ÷ 3/8 = 12/5 = 2 2/5
    a049, t049, s049 = solve_diff_denom(9, 10, 3, 8)
    # 050: 5/6 × □ = 15/16 -> □ = 15/16 ÷ 5/6 = 9/8 = 1 1/8
    a050, t050, s050 = solve_diff_denom(15, 16, 5, 6)
    # 051: 어떤 수에 4/9를 곱해야 -> 어떤 수 × 4/9 = 8/15 -> 어떤 수 = 6/5 = 1 1/5
    a051, t051, s051 = solve_diff_denom(8, 15, 4, 9)

    pages.append({
        "page_id": "PAGE_018",
        "page_number": 18,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [1]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t010},
                    {"kind": "problem", "data": make_problem(
                        47, "B0",
                        r"$\square$ 안에 들어갈 수 있는 가장 작은 자연수를 구하시오." + "\n" + r"$6 \div \frac{3}{\square} > 14$",
                        "$8$",
                        r"$6 \div \frac{3}{\square} = (6 \div 3) \times \square = 2 \times \square > 14$이므로 $\square > 7$입니다. 따라서 가장 작은 자연수는 $8$입니다.",
                        badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        48, "B+",
                        r"$\square$ 안에 들어갈 수 있는 자연수는 모두 몇 개입니까?" + "\n" + r"$\frac{3}{4} \div \frac{3}{\square} < 3$",
                        "$11$개",
                        r"$\frac{3}{4} \div \frac{3}{\square} = \frac{3}{4} \times \frac{\square}{3} = \frac{\square}{4} < 3$이므로 $\square < 12$입니다. 자연수는 $1$부터 $11$까지 모두 $11$개입니다.",
                        answer_unit="개"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t011},
                    {"kind": "problem", "data": make_problem(
                        49, "B0",
                        r"그림을 보고 $\square$ 안에 알맞은 수를 구하시오.",
                        t049,
                        f"$\\square = \\frac{{9}}{{10}} \\div \\frac{{3}}{{8}}$\n{s049}",
                        badges=["대표 문제"], svg_id="SVG_P018_049"
                    )},
                    {"kind": "problem", "data": make_problem(
                        50, "B0",
                        r"$\square$ 안에 알맞은 기약분수 또는 대분수를 구하시오." + "\n" + r"$\frac{5}{6} \times \square = \frac{15}{16}$",
                        t050,
                        f"$\\square = \\frac{{15}}{{16}} \\div \\frac{{5}}{{6}}$\n{s050}",
                    )},
                    {"kind": "problem", "data": make_problem(
                        51, "B+",
                        r"어떤 수에 $\frac{4}{9}$를 곱했더니 $\frac{8}{15}$가 되었습니다. 어떤 수를 구하시오.",
                        t051,
                        f"(어떤 수) $= \\frac{{8}}{{15}} \\div \\frac{{4}}{{9}}$\n{s051}",
                    )},
                ]
            },
        ],
    })

    return pages
