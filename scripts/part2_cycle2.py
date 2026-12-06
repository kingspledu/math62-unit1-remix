"""Part 2: PAGE_019~020 (Stage A [2]) + PAGE_021~029 (Stage B [2])."""
from math_utils import (
    F, MF, tex_frac, tex_imp,
    solve_mult_method,
    make_problem, make_type_box,
)


def _mult_drill(num, title, pairs, show_m1=False, show_m2=False):
    sub_items, ans_parts, sol_lines = [], [], []
    for idx, (f1, f2) in enumerate(pairs, 1):
        _, ans_tex, sol = solve_mult_method(f1, f2, show_m1, show_m2)
        e1 = tex_frac(f1, mixed=show_m1, wrap=False)
        e2 = tex_frac(f2, mixed=show_m2, wrap=False)
        sub_items.append({"label": f"({idx})", "expr": f"${e1} \\div {e2}$"})
        ans_parts.append(f"({idx}) {ans_tex}")
        sol_lines.append(f"({idx}) {sol}")
    return make_problem(
        num=num,
        difficulty="A",
        stem=title,
        sub_items=sub_items,
        answer_box=False,
        answer="  ".join(ans_parts),
        solution="\n".join(sol_lines),
    )


def build_part2():
    pages = []

    # ------------------------------------------------------------------
    # PAGE_019: STAGE A [2] - CONCEPT 1-4 (052~053)
    # ------------------------------------------------------------------
    p052 = _mult_drill(
        52,
        "분수의 곱셈으로 나타내어 계산해 보시오.",
        [(F(2, 5), F(3, 4)), (F(3, 7), F(2, 5)), (F(4, 9), F(5, 6)), (F(5, 8), F(3, 10)),
         (F(7, 9), F(2, 3)), (F(5, 6), F(5, 12)), (F(3, 8), F(9, 16)), (F(7, 10), F(14, 15))],
    )
    p053 = _mult_drill(
        53,
        "약분할 수 있는 수는 먼저 약분하여 계산해 보시오.",
        [(F(8, 15), F(4, 5)), (F(9, 14), F(3, 7)), (F(10, 21), F(5, 14)), (F(12, 25), F(8, 15))],
    )
    pages.append({
        "page_id": "PAGE_019",
        "page_number": 19,
        "stage": "A",
        "stage_label": "A단계 기본 다잡기 [2]",
        "page_type": "stage_a_concept",
        "layout_id": "LAYOUT_STAGE_A_SPLIT",
        "concept": {
            "code": "1-4",
            "title": "(분수)÷(분수)를 분수의 곱셈으로 나타내기",
            "type_links": "유형 012~014, 020, 022~024",
            "svg_id": "SVG_P019_CONCEPT",
            "notes": [
                {"label": "핵심 1", "text": "나눗셈 기호(÷)를 곱셈 기호(×)로 바꾸고, 나누는 분수의 분모와 분자를 서로 바꿉니다."},
                {"label": "핵심 2", "text": "곱셈으로 바꾼 뒤 분모와 분자를 미리 약분하면 계산이 훨씬 빠르고 정확합니다."},
            ],
            "rules": [
                {
                    "heading": "(1) (분수)÷(분수)를 분수의 곱셈으로 바꾸는 원리",
                    "body": "나누는 분수의 분모와 분자를 바꾼 분수를 곱하여 계산합니다.",
                    "example": r"예 $\frac{3}{5} \div \frac{2}{7} = \frac{3}{5} \times \frac{7}{2} = \frac{21}{10} = 2\frac{1}{10}$",
                },
                {
                    "heading": "(2) 약분을 활용한 간편한 계산",
                    "body": "곱셈으로 고친 상태에서 공약수로 약분한 뒤 분모는 분모끼리, 분자는 분자끼리 곱합니다.",
                    "example": r"예 $\frac{4}{9} \div \frac{2}{3} = \frac{4}{9} \times \frac{3}{2} = \frac{2}{3}$",
                },
            ],
        },
        "problems": [p052, p053],
    })

    # ------------------------------------------------------------------
    # PAGE_020: STAGE A [2] - CONCEPT 1-5 (054~055)
    # ------------------------------------------------------------------
    p054 = _mult_drill(
        54,
        "대분수를 가분수로 고쳐 계산해 보시오.",
        [(MF(1, 1, 2), F(3, 4)), (MF(1, 2, 3), F(5, 6)), (MF(2, 1, 4), F(3, 8)), (MF(2, 2, 5), F(4, 5)),
         (F(6), MF(1, 1, 2)), (F(5), MF(1, 2, 3)), (F(8), MF(2, 2, 5)), (F(7), MF(1, 3, 4))],
        show_m1=True, show_m2=True,
    )
    p055 = _mult_drill(
        55,
        "계산해 보시오.",
        [(MF(1, 3, 4), MF(1, 1, 6)), (MF(2, 1, 3), MF(1, 2, 5)), (MF(3, 1, 2), MF(1, 3, 4)), (MF(2, 5, 6), MF(1, 5, 12))],
        show_m1=True, show_m2=True,
    )
    pages.append({
        "page_id": "PAGE_020",
        "page_number": 20,
        "stage": "A",
        "stage_label": "A단계 기본 다잡기 [2]",
        "page_type": "stage_a_concept",
        "layout_id": "LAYOUT_STAGE_A_SPLIT",
        "concept": {
            "code": "1-5",
            "title": "대분수의 나눗셈",
            "type_links": "유형 015~024",
            "notes": [
                {"label": "핵심 1", "text": "대분수가 포함된 나눗셈은 먼저 모든 대분수를 가분수로 고친 뒤 계산합니다."},
                {"label": "핵심 2", "text": "가분수로 고친 뒤에는 나누는 수의 분모와 분자를 바꾸어 곱하고 약분합니다."},
            ],
            "rules": [
                {
                    "heading": "(1) 대분수를 가분수로 고쳐 곱셈으로 계산하기",
                    "body": "대분수를 가분수로 바꾼 다음, 분수의 곱셈으로 나타내어 계산합니다.",
                    "example": r"예 $2\frac{1}{3} \div 1\frac{1}{6} = \frac{7}{3} \div \frac{7}{6} = \frac{7}{3} \times \frac{6}{7} = 2$",
                },
                {
                    "heading": "(2) (자연수)÷(대분수) 계산하기",
                    "body": "나누는 대분수를 가분수로 고친 뒤 분모와 분자를 바꾸어 자연수에 곱합니다.",
                    "example": r"예 $5 \div 1\frac{2}{3} = 5 \div \frac{5}{3} = 5 \times \frac{3}{5} = 3$",
                },
            ],
        },
        "problems": [p054, p055],
    })

    # ------------------------------------------------------------------
    # PAGE_021: STAGE B [2] - TYPE 012 & TYPE 013 (056~061)
    # ------------------------------------------------------------------
    t012 = make_type_box(
        12,
        "(분수)÷(분수)를 분수의 곱셈으로 나타내기",
        "019쪽 1-4",
        [r"$\frac{\text{ㄱ}}{\blacksquare} \div \frac{\text{ㄴ}}{\blacktriangle} = \frac{\text{ㄱ}}{\blacksquare} \times \frac{\blacktriangle}{\text{ㄴ}}$"],
        r"예 $\frac{4}{5} \div \frac{3}{7} = \frac{4}{5} \times \frac{7}{3}$",
    )
    t013 = make_type_box(
        13,
        "분수의 곱셈으로 나타내어 계산하기",
        "019쪽 1-4",
        ["나눗셈을 곱셈으로 바꾼 뒤 약분하여 계산합니다.", "결과가 가분수이면 대분수로 정리합니다."],
        r"예 $\frac{6}{7} \div \frac{4}{5} = \frac{6}{7} \times \frac{5}{4} = \frac{15}{14} = 1\frac{1}{14}$",
    )
    a056, t056, s056 = solve_mult_method(F(5, 6), F(2, 7))
    a057, t057, s057 = solve_mult_method(F(3, 8), F(5, 9))
    a058, t058, s058 = solve_mult_method(F(7, 12), F(5, 8))
    a059, t059, s059 = solve_mult_method(F(8, 15), F(2, 5))
    a060, t060, s060 = solve_mult_method(F(9, 10), F(6, 7))
    a061, t061, s061 = solve_mult_method(F(11, 14), F(3, 7))

    pages.append({
        "page_id": "PAGE_021",
        "page_number": 21,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t012},
                    {"kind": "problem", "data": make_problem(
                        56, "B-",
                        r"그림을 보고 $\square$ 안에 알맞은 수를 써넣어 곱셈식으로 나타내고, 계산 결과를 구하시오.",
                        f"$\\frac{{7}}{{2}}$, {t056}",
                        f"$\\frac{{5}}{{6}} \\div \\frac{{2}}{{7}} = \\frac{{5}}{{6}} \\times \\frac{{7}}{{2}} = {tex_frac(a056, wrap=False)}$",
                        badges=["대표 문제"], svg_id="SVG_P021_056"
                    )},
                    {"kind": "problem", "data": make_problem(
                        57, "B0",
                        r"나눗셈을 곱셈으로 바르게 나타낸 것을 찾아 기호를 쓰시오."
                        + "\n" + r"㉠ $\frac{3}{8} \div \frac{5}{9} = \frac{8}{3} \times \frac{5}{9} \quad$ ㉡ $\frac{3}{8} \div \frac{5}{9} = \frac{3}{8} \times \frac{9}{5}$",
                        "㉡",
                        r"나누는 분수 $\frac{5}{9}$의 분모와 분자를 바꾸어 $\frac{3}{8} \times \frac{9}{5}$로 나타내야 하므로 ㉡입니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        58, "B0",
                        r"$\frac{7}{12} \div \frac{5}{8}$을 분수의 곱셈으로 나타내어 계산하시오.",
                        t058, s058
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t013},
                    {"kind": "problem", "data": make_problem(
                        59, "B0",
                        r"분수의 곱셈으로 나타내어 계산하시오." + "\n" + r"$\frac{8}{15} \div \frac{2}{5}$",
                        t059, s059, badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        60, "B0",
                        r"두 분수의 나눗셈 $\frac{9}{10} \div \frac{6}{7}$의 몫을 구하시오.",
                        t060, s060
                    )},
                    {"kind": "problem", "data": make_problem(
                        61, "B0",
                        r"$\frac{11}{14}$을 $\frac{3}{7}$로 나눈 몫을 기약분수 또는 대분수로 구하시오.",
                        t061, s061
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_022: STAGE B [2] - TYPE 014 (062~067)
    # ------------------------------------------------------------------
    t014 = make_type_box(
        14,
        "(분수)÷(분수)의 활용 ; 분수의 곱셈으로 계산",
        "019쪽 1-4",
        ["문제에서 구하려는 기준량(1 m, 1 kg, 1시간 등)을 파악하여 나눗셈 식을 세웁니다.", "분수의 곱셈으로 바꾸어 빠르고 정확하게 계산합니다."],
        r"예 철사 $\frac{3}{4}\text{ m}$의 무게가 $\frac{9}{10}\text{ kg}$ → $1\text{ m}$ 무게: $\frac{9}{10} \div \frac{3}{4} = 1\frac{1}{5}\text{ kg}$",
        tag="문해력",
    )
    a062, t062, s062 = solve_mult_method(F(4, 5), F(2, 9))    # 3 3/5
    a063, t063, s063 = solve_mult_method(F(7, 8), F(5, 12))   # 2 1/10 kg
    a064, t064, s064 = solve_mult_method(F(5, 6), F(3, 8))    # 2 2/9 -> 2L씩? let's ask 몇 배
    a065, t065, s065 = solve_mult_method(F(9, 14), F(3, 7))   # 1 1/2 m^2
    a066, t066, s066 = solve_mult_method(F(11, 15), F(4, 9))  # 1 13/20 L
    a067, t067, s067 = solve_mult_method(F(5, 9), F(5, 12))   # 1 1/3 km

    pages.append({
        "page_id": "PAGE_022",
        "page_number": 22,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t014},
                    {"kind": "problem", "data": make_problem(
                        62, "B0",
                        r"식용유 $\frac{4}{5}\text{ L}$를 한 병에 $\frac{2}{9}\text{ L}$씩 나누어 담으려고 합니다. 식용유의 전체 양은 한 병에 담는 양의 몇 배입니까?",
                        f"{t062}배", s062, badges=["대표 문제"], answer_unit="배"
                    )},
                    {"kind": "problem", "data": make_problem(
                        63, "B+",
                        r"굵기가 일정한 쇠막대 $\frac{5}{12}\text{ m}$의 무게가 $\frac{7}{8}\text{ kg}$입니다. 이 쇠막대 $1\text{ m}$의 무게는 몇 $\text{kg}$입니까?",
                        f"{t063} $\\text{{kg}}$", s063, answer_unit="kg"
                    )},
                    {"kind": "problem", "data": make_problem(
                        64, "B+",
                        r"페인트 $\frac{3}{8}\text{ L}$로 벽면 $\frac{5}{6}\text{ m}^2$를 칠할 수 있습니다. 페인트 $1\text{ L}$로는 벽면 몇 $\text{m}^2$를 칠할 수 있습니까?",
                        f"{t064} $\\text{{m}}^2$", s064, answer_unit="m²"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        65, "B0",
                        r"밭 $\frac{3}{7}\text{ m}^2$에 씨앗을 심는 데 물 $\frac{9}{14}\text{ L}$를 주었습니다. 밭 $1\text{ m}^2$에 필요한 물은 몇 $\text{L}$입니까?",
                        f"{t065} $\\text{{L}}$", s065, answer_unit="L"
                    )},
                    {"kind": "problem", "data": make_problem(
                        66, "B0",
                        r"어떤 자동차가 $\frac{4}{9}$시간 동안 휘발유 $\frac{11}{15}\text{ L}$를 사용했습니다. 이 자동차가 $1$시간 동안 사용하는 휘발유는 몇 $\text{L}$입니까?",
                        f"{t066} $\\text{{L}}$", s066, answer_unit="L"
                    )},
                    {"kind": "problem", "data": make_problem(
                        67, "B0",
                        r"지윤이는 일정한 빠르기로 $\frac{5}{12}$시간 동안 $\frac{5}{9}\text{ km}$를 걸었습니다. $1$시간 동안 걸은 거리는 몇 $\text{km}$인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{t067} $\\text{{km}}$", s067,
                        badges=["서술형"],
                        narrative_steps=["1단계: 1시간 동안 걸은 거리를 구하는 식 세우기", "2단계: 분수의 곱셈으로 바꾸어 약분 후 답 구하기"],
                        answer_unit="km"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_023: STAGE B [2] - TYPE 015 (068~073)
    # ------------------------------------------------------------------
    t015 = make_type_box(
        15,
        "대분수의 나눗셈 ; (자연수)÷(대분수)",
        "020쪽 1-5",
        ["나누는 대분수를 먼저 가분수로 고칩니다.", "나눗셈을 곱셈으로 바꾸고 약분하여 계산합니다."],
        r"예 $6 \div 1\frac{1}{2} = 6 \div \frac{3}{2} = 6 \times \frac{2}{3} = 4$",
    )
    a068, t068, s068 = solve_mult_method(F(5), MF(1, 2, 3), False, True)   # 3
    a069, t069, s069 = solve_mult_method(F(9), MF(1, 4, 5), False, True)   # 5
    a070, t070, s070 = solve_mult_method(F(7), MF(2, 1, 3), False, True)   # 3
    a071, t071, s071 = solve_mult_method(F(8), MF(1, 3, 5), False, True)   # 5
    a072, t072, s072 = solve_mult_method(F(10), MF(2, 2, 3), False, True)  # 3 3/4
    a073, t073, s073 = solve_mult_method(F(11), MF(1, 5, 6), False, True)  # 6

    pages.append({
        "page_id": "PAGE_023",
        "page_number": 23,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t015},
                    {"kind": "problem", "data": make_problem(
                        68, "B0",
                        "그림을 보고 빈 곳에 알맞은 수를 써넣으시오.",
                        t068, s068, badges=["대표 문제"], svg_id="SVG_P023_068"
                    )},
                    {"kind": "problem", "data": make_problem(
                        69, "B+",
                        r"계산 결과가 가장 작은 것을 찾아 기호를 쓰시오."
                        + "\n" + r"㉠ $9 \div 1\frac{4}{5} \qquad$ ㉡ $8 \div 1\frac{1}{3} \qquad$ ㉢ $7 \div 1\frac{1}{6}$",
                        "㉠",
                        f"㉠ {s069}\n㉡ $8 \\div \\frac{{4}}{{3}} = 6$\n㉢ $7 \\div \\frac{{7}}{{6}} = 6$\n따라서 ㉠이 가장 작습니다.",
                    )},
                    {"kind": "problem", "data": make_problem(
                        70, "B+",
                        r"$7\text{ m}$ 길이의 나무 막대를 $2\frac{1}{3}\text{ m}$씩 똑같이 자르면 모두 몇 도막이 됩니까?",
                        f"{t070}도막", s070, answer_unit="도막"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        71, "B0",
                        r"$8$은 $1\frac{3}{5}$의 몇 배인지 구하시오.",
                        f"{t071}배", s071, answer_unit="배"
                    )},
                    {"kind": "problem", "data": make_problem(
                        72, "B0",
                        r"계산해 보시오." + "\n" + r"$10 \div 2\frac{2}{3}$",
                        t072, s072
                    )},
                    {"kind": "problem", "data": make_problem(
                        73, "B0",
                        r"밀가루 $11\text{ kg}$을 한 봉지에 $1\frac{5}{6}\text{ kg}$씩 나누어 담으면 몇 봉지가 되는지 구하시오.",
                        f"{t073}봉지", s073, answer_unit="봉지"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_024: STAGE B [2] - TYPE 016 & TYPE 017 (074~078)
    # ------------------------------------------------------------------
    t016 = make_type_box(
        16,
        "대분수의 나눗셈 ; (대분수)÷(진분수)",
        "020쪽 1-5",
        ["나누어지는 대분수를 가분수로 고칩니다.", "나누는 진분수의 분모와 분자를 바꾸어 곱합니다."],
        r"예 $1\frac{3}{5} \div \frac{4}{7} = \frac{8}{5} \times \frac{7}{4} = \frac{14}{5} = 2\frac{4}{5}$",
    )
    t017 = make_type_box(
        17,
        "대분수의 나눗셈 ; (대분수)÷(대분수)",
        "020쪽 1-5",
        ["두 대분수를 모두 가분수로 고친 뒤 분수의 곱셈으로 계산합니다."],
        r"예 $3\frac{1}{2} \div 1\frac{3}{4} = \frac{7}{2} \div \frac{7}{4} = \frac{7}{2} \times \frac{4}{7} = 2$",
    )
    a074, t074, s074 = solve_mult_method(MF(2, 1, 4), F(3, 5), True, False)       # 3 3/4
    a075, t075, s075 = solve_mult_method(MF(3, 1, 3), F(5, 6), True, False)       # 4
    a076, t076, s076 = solve_mult_method(MF(4, 1, 2), MF(1, 4, 5), True, True)    # 2 1/2
    a077, t077, s077 = solve_mult_method(MF(5, 1, 4), MF(1, 3, 4), True, True)    # 3
    a078, t078, s078 = solve_mult_method(MF(3, 3, 5), MF(1, 4, 5), True, True)    # 2

    pages.append({
        "page_id": "PAGE_024",
        "page_number": 24,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t016},
                    {"kind": "problem", "data": make_problem(
                        74, "B0",
                        r"계산해 보시오." + "\n" + r"$2\frac{1}{4} \div \frac{3}{5}$",
                        t074, s074, badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        75, "B0",
                        r"$3\frac{1}{3} \div \frac{5}{6}$의 몫을 구하시오.",
                        t075, s075
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t017},
                    {"kind": "problem", "data": make_problem(
                        76, "B0",
                        r"계산해 보시오." + "\n" + r"$4\frac{1}{2} \div 1\frac{4}{5}$",
                        t076, s076, badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        77, "B0",
                        r"두 수의 크기를 비교하여 큰 수를 작은 수로 나눈 몫을 구하시오."
                        + "\n" + r"$1\frac{3}{4}, \qquad 5\frac{1}{4}$",
                        t077,
                        f"$5\\frac{{1}}{{4}} > 1\\frac{{3}}{{4}}$이므로\n{s077}",
                    )},
                    {"kind": "problem", "data": make_problem(
                        78, "B0",
                        r"$3\frac{3}{5} \div 1\frac{4}{5}$의 몫을 풀이 과정을 쓰고, 답을 구하시오.",
                        t078, s078,
                        badges=["서술형"],
                        narrative_steps=["1단계: 두 대분수를 가분수로 고치기", "2단계: 곱셈으로 바꾸어 약분 후 몫 구하기"],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_025: STAGE B [2] - TYPE 018 (079~084)
    # ------------------------------------------------------------------
    t018 = make_type_box(
        18,
        "대분수의 나눗셈의 활용",
        "020쪽 1-5",
        ["문장제에서 전체 양과 1단위 양을 구별하여 나눗셈 식을 세웁니다.", "모든 대분수를 가분수로 고쳐 곱셈으로 계산합니다."],
        r"예 빵 $1$개에 밀가루 $\frac{5}{6}\text{ kg}$ 필요 → $4\frac{1}{6}\text{ kg}$으로 $4\frac{1}{6} \div \frac{5}{6} = 5$(개)",
        tag="문해력",
    )
    a079, t079, s079 = solve_mult_method(MF(4, 2, 3), F(7, 9), True, False)      # 6개
    a080, t080, s080 = solve_mult_method(MF(6, 3, 4), MF(1, 1, 8), True, True)   # 6병
    a081, t081, s081 = solve_mult_method(MF(11, 1, 4), MF(1, 7, 8), True, True)  # 6 km
    a082, t082, s082 = solve_mult_method(MF(5, 5, 6), MF(1, 2, 3), True, True)   # 3 1/2 kg
    a083, t083, s083 = solve_mult_method(MF(7, 1, 5), MF(1, 1, 2), True, True)   # 4 4/5 -> 최대 4개, 남는 양 7 1/5 - 6 = 1 1/5
    assert MF(7, 1, 5) - 4 * MF(1, 1, 2) == MF(1, 1, 5)
    a084, t084, s084 = solve_mult_method(MF(8, 2, 5), MF(1, 2, 5), True, True)   # 6시간

    pages.append({
        "page_id": "PAGE_025",
        "page_number": 25,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t018},
                    {"kind": "problem", "data": make_problem(
                        79, "B0",
                        r"쿠키 한 상자를 만드는 데 버터가 $\frac{7}{9}\text{ kg}$ 필요합니다. 버터 $4\frac{2}{3}\text{ kg}$으로 만들 수 있는 쿠키는 모두 몇 상자입니까?",
                        f"{t079}상자", s079, badges=["대표 문제"], answer_unit="상자"
                    )},
                    {"kind": "problem", "data": make_problem(
                        80, "B0",
                        r"오렌지 주스 $6\frac{3}{4}\text{ L}$를 한 병에 $1\frac{1}{8}\text{ L}$씩 나누어 담으면 모두 몇 병이 됩니까?",
                        f"{t080}병", s080, answer_unit="병"
                    )},
                    {"kind": "problem", "data": make_problem(
                        81, "B0",
                        r"어느 자전거가 일정한 빠르기로 $1\frac{7}{8}$시간 동안 $11\frac{1}{4}\text{ km}$를 달렸습니다. 이 자전거가 $1$시간 동안 달린 거리는 몇 $\text{km}$입니까?",
                        f"{t081} $\\text{{km}}$", s081, answer_unit="km"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        82, "B0",
                        r"구리선 $1\frac{2}{3}\text{ m}$의 무게가 $5\frac{5}{6}\text{ kg}$입니다. 이 구리선 $1\text{ m}$의 무게는 몇 $\text{kg}$입니까?",
                        f"{t082} $\\text{{kg}}$", s082, answer_unit="kg"
                    )},
                    {"kind": "problem", "data": make_problem(
                        83, "B+",
                        r"끈 $7\frac{1}{5}\text{ m}$를 $1\frac{1}{2}\text{ m}$씩 자르면 최대 몇 도막이 되고, 남는 끈은 몇 $\text{m}$입니까?",
                        r"$4$도막, $1\frac{1}{5}\text{ m}$",
                        f"{s083}이므로 최대 $4$도막입니다.\n남는 끈: $7\\frac{{1}}{{5}} - 1\\frac{{1}}{{2}} \\times 4 = 7\\frac{{1}}{{5}} - 6 = 1\\frac{{1}}{{5}}(\\text{{m}})$",
                    )},
                    {"kind": "problem", "data": make_problem(
                        84, "B0",
                        r"1시간에 $1\frac{2}{5}\text{ L}$의 물이 나오는 수도꼭지로 빈 물통에 $8\frac{2}{5}\text{ L}$의 물을 채우려고 합니다. 물을 모두 채우는 데 걸리는 시간은 몇 시간인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{t084}시간", s084,
                        badges=["서술형"],
                        narrative_steps=["1단계: 걸리는 시간을 구하는 나눗셈 식 세우기", "2단계: 대분수를 가분수로 고쳐 계산하기"],
                        answer_unit="시간"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_026: STAGE B [2] - TYPE 019 (085~090)
    # ------------------------------------------------------------------
    t019 = make_type_box(
        19,
        "도형의 변의 길이 구하기",
        "010쪽 1-3, 020쪽 1-5",
        ["직사각형: (가로) = (넓이) ÷ (세로)", "평행사변형: (높이) = (넓이) ÷ (밑변)", "삼각형: (밑변) = (넓이) × 2 ÷ (높이)"],
        r"예 넓이가 $2\frac{1}{4}\text{ m}^2$, 세로가 $\frac{3}{4}\text{ m}$인 직사각형의 가로: $2\frac{1}{4} \div \frac{3}{4} = 3\text{ m}$",
    )
    a085, t085, s085 = solve_mult_method(MF(2, 1, 10), F(3, 4), True, False)     # 2 4/5 m
    a086, t086, s086 = solve_mult_method(MF(3, 3, 5), MF(1, 1, 5), True, True)   # 3 m
    # 087: triangle area = 2 2/5, height = 1 3/5 -> base = (2 2/5 * 2) ÷ 1 3/5 = 24/5 ÷ 8/5 = 3 cm
    a087 = (MF(2, 2, 5) * 2) / MF(1, 3, 5)
    assert a087 == 3
    # 088: triangle area = 3 3/8, base = 2 1/4 -> height = (3 3/8 * 2) ÷ 2 1/4 = 27/4 ÷ 9/4 = 3 m
    a088 = (MF(3, 3, 8) * 2) / MF(2, 1, 4)
    assert a088 == 3
    # 089: parallelogram area = 4 1/2, base = 2 1/4 -> height = 2 m
    a089, t089, s089 = solve_mult_method(MF(4, 1, 2), MF(2, 1, 4), True, True)   # 2 m
    # 090: trapezoid or rectangle: rectangle area = 5 1/4, width = 2 5/8 -> height = 2 m, perimeter = (2 5/8 + 2)*2 = 9 1/4 m
    h090 = MF(5, 1, 4) / MF(2, 5, 8)
    assert h090 == 2
    p090 = (MF(2, 5, 8) + h090) * 2
    assert p090 == MF(9, 1, 4)

    pages.append({
        "page_id": "PAGE_026",
        "page_number": 26,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t019},
                    {"kind": "problem", "data": make_problem(
                        85, "B0",
                        r"그림과 같은 직사각형에서 $\square$ 안에 알맞은 수를 구하시오.",
                        t085, s085, badges=["대표 문제"], svg_id="SVG_P026_085", answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        86, "B0",
                        r"넓이가 $3\frac{3}{5}\text{ m}^2$이고 가로가 $1\frac{1}{5}\text{ m}$인 직사각형의 세로는 몇 $\text{m}$입니까?",
                        f"{t086} $\\text{{m}}$", s086, answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        87, "B+",
                        r"그림과 같은 삼각형에서 밑변의 길이($\square$)를 구하시오.",
                        "$3\\text{ cm}$",
                        r"(밑변) $= 2\frac{2}{5} \times 2 \div 1\frac{3}{5} = \frac{24}{5} \div \frac{8}{5} = 3(\text{cm})$",
                        svg_id="SVG_P026_087", answer_unit="cm"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        88, "B+",
                        r"넓이가 $3\frac{3}{8}\text{ m}^2$이고 밑변이 $2\frac{1}{4}\text{ m}$인 삼각형의 높이는 몇 $\text{m}$입니까?",
                        "$3\\text{ m}$",
                        r"(높이) $= 3\frac{3}{8} \times 2 \div 2\frac{1}{4} = \frac{27}{4} \div \frac{9}{4} = 3(\text{m})$",
                        answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        89, "B0",
                        r"그림과 같은 평행사변형에서 높이($\square$)를 구하시오.",
                        f"{t089} $\\text{{m}}$", s089, svg_id="SVG_P026_089", answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        90, "B0",
                        r"넓이가 $5\frac{1}{4}\text{ m}^2$이고 가로가 $2\frac{5}{8}\text{ m}$인 직사각형의 둘레는 몇 $\text{m}$인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{tex_frac(p090)} $\\text{{m}}$",
                        r"(세로) $= 5\frac{1}{4} \div 2\frac{5}{8} = \frac{21}{4} \times \frac{8}{21} = 2(\text{m})$"
                        + "\n" + r"(둘레) $= \left(2\frac{5}{8} + 2\right) \times 2 = 4\frac{5}{8} \times 2 = 9\frac{1}{4}(\text{m})$",
                        badges=["서술형"],
                        narrative_steps=["1단계: 직사각형의 세로 길이 구하기", "2단계: 가로와 세로를 이용해 둘레 구하기"],
                        answer_unit="m"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_027: STAGE B [2] - FOCUS TYPE 020 (091~094)
    # ------------------------------------------------------------------
    t020 = make_type_box(
        20,
        "약속에 따라 식을 세워 계산하기",
        "019쪽 1-4, 020쪽 1-5",
        [
            "[1단계] 주어진 기호의 약속에 앞의 수(㉮)와 뒤의 수(㉯)를 정확히 대입합니다.",
            "[2단계] 괄호와 연산 순서를 지켜 분수의 나눗셈·사칙연산을 계산합니다.",
        ],
        r"예 ㉮ ★ ㉯ $= \text{㉮} \div \text{㉯} + 1$일 때 $\frac{5}{6} \text{ ★ } \frac{5}{12} = 2 + 1 = 3$",
        is_focus=True,
    )
    # 091: 가 ★ 나 = 가 ÷ 나 + 1/2 -> 3/4 ★ 5/8 = 6/5 + 1/2 = 17/10 = 1 7/10
    a091 = F(3, 4) / F(5, 8) + F(1, 2)
    assert a091 == F(17, 10)
    # 092: 가 ◆ 나 = (가 + 나) ÷ 나 -> 2 1/4 ◆ 3/4 = 3 ÷ 3/4 = 4
    a092 = (MF(2, 1, 4) + F(3, 4)) / F(3, 4)
    assert a092 == 4
    # 093: 가 ◎ 나 = 가 ÷ (나 - 1/3) -> 2 1/2 ◎ 1 1/6 = 5/2 ÷ 5/6 = 3
    a093 = MF(2, 1, 2) / (MF(1, 1, 6) - F(1, 3))
    assert a093 == 3
    # 094: 가 △ 나 = 가 ÷ 나 × 2 -> (1 3/5 △ 4/5) △ 1 1/3 = (2 × 2) △ 4/3 = 4 ÷ 4/3 × 2 = 6
    step1_094 = (MF(1, 3, 5) / F(4, 5)) * 2
    assert step1_094 == 4
    a094 = (step1_094 / MF(1, 1, 3)) * 2
    assert a094 == 6

    pages.append({
        "page_id": "PAGE_027",
        "page_number": 27,
        "stage": "B_FOCUS",
        "stage_label": "B단계 유형 뽀개기 [2] · 집중 공략",
        "page_type": "stage_b_focus",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t020},
                    {"kind": "problem", "data": make_problem(
                        91, "B0",
                        r"기호 ★에 대하여 $\text{㉮} \text{ ★ } \text{㉯} = \text{㉮} \div \text{㉯} + \frac{1}{2}$로 약속할 때, $\frac{3}{4} \text{ ★ } \frac{5}{8}$의 값을 구하시오.",
                        tex_frac(a091),
                        r"$\frac{3}{4} \div \frac{5}{8} + \frac{1}{2} = \frac{3}{4} \times \frac{8}{5} + \frac{1}{2} = \frac{6}{5} + \frac{1}{2} = \frac{12}{10} + \frac{5}{10} = 1\frac{7}{10}$",
                        badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        92, "B+",
                        r"기호 ◆에 대하여 $\text{㉮} \text{ ◆ } \text{㉯} = (\text{㉮} + \text{㉯}) \div \text{㉯}$로 약속할 때, $2\frac{1}{4} \text{ ◆ } \frac{3}{4}$의 값을 구하시오.",
                        tex_frac(a092),
                        r"$\left(2\frac{1}{4} + \frac{3}{4}\right) \div \frac{3}{4} = 3 \div \frac{3}{4} = 3 \times \frac{4}{3} = 4$",
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        93, "B0",
                        r"기호 ◎에 대하여 $\text{㉮} \text{ ◎ } \text{㉯} = \text{㉮} \div \left(\text{㉯} - \frac{1}{3}\right)$로 약속할 때, $2\frac{1}{2} \text{ ◎ } 1\frac{1}{6}$의 값을 구하시오.",
                        tex_frac(a093),
                        r"$1\frac{1}{6} - \frac{1}{3} = \frac{7}{6} - \frac{2}{6} = \frac{5}{6}$"
                        + "\n" + r"$2\frac{1}{2} \div \frac{5}{6} = \frac{5}{2} \times \frac{6}{5} = 3$",
                    )},
                    {"kind": "problem", "data": make_problem(
                        94, "B+",
                        r"기호 △에 대하여 $\text{㉮} \text{ △ } \text{㉯} = \text{㉮} \div \text{㉯} \times 2$로 약속할 때, $\left(1\frac{3}{5} \text{ △ } \frac{4}{5}\right) \text{ △ } 1\frac{1}{3}$의 값을 풀이 과정을 쓰고, 답을 구하시오.",
                        tex_frac(a094),
                        r"① $1\frac{3}{5} \text{ △ } \frac{4}{5} = \frac{8}{5} \div \frac{4}{5} \times 2 = 2 \times 2 = 4$"
                        + "\n" + r"② $4 \text{ △ } 1\frac{1}{3} = 4 \div \frac{4}{3} \times 2 = 3 \times 2 = 6$",
                        badges=["서술형"],
                        narrative_steps=["1단계: 괄호 안의 약속 식을 먼저 계산하기", "2단계: 구한 결과로 두 번째 약속 식 계산하기"],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_028: STAGE B [2] - TYPE 021 & TYPE 022 (095~098)
    # ------------------------------------------------------------------
    t021 = make_type_box(
        21,
        "처음 공을 떨어뜨린 높이 구하기",
        "020쪽 1-5",
        ["(튀어 오른 높이) = (처음 높이) × (튀어 오르는 비율)", "따라서 (처음 높이) = (튀어 오른 높이) ÷ (튀어 오르는 비율)"],
        r"예 높이의 $\frac{2}{5}$만큼 튀어 오르는 공이 $1\frac{1}{5}\text{ m}$ 튀어 올랐을 때 처음 높이: $1\frac{1}{5} \div \frac{2}{5} = 3\text{ m}$",
    )
    t022 = make_type_box(
        22,
        "도형 전체의 넓이 구하기",
        "019쪽 1-4, 020쪽 1-5",
        ["색칠한 부분이 전체의 몇 분의 몇인지 분수로 나타냅니다.", "(전체 넓이) = (색칠한 부분의 넓이) ÷ (색칠한 부분이 차지하는 비율)"],
        r"예 전체의 $\frac{3}{8}$의 넓이가 $1\frac{1}{2}\text{ m}^2$ → 전체 넓이: $1\frac{1}{2} \div \frac{3}{8} = 4\text{ m}^2$",
    )
    # 095: 3/5 bounce, 1st bounce = 2 2/5 m -> initial = 2 2/5 ÷ 3/5 = 4 m
    a095 = MF(2, 2, 5) / F(3, 5)
    assert a095 == 4
    # 096: 2/3 bounce, 2nd bounce = 1 1/3 m -> 1st = 1 1/3 ÷ 2/3 = 2 m -> initial = 2 ÷ 2/3 = 3 m
    a096 = MF(1, 1, 3) / F(2, 3) / F(2, 3)
    assert a096 == 3
    # 097: shaded 5/12, area = 2 1/12 m^2 -> total = 25/12 ÷ 5/12 = 5 m^2
    a097 = MF(2, 1, 12) / F(5, 12)
    assert a097 == 5
    # 098: shaded 3/10, area = 1 4/5 m^2 -> total = 9/5 ÷ 3/10 = 6 m^2
    a098 = MF(1, 4, 5) / F(3, 10)
    assert a098 == 6

    pages.append({
        "page_id": "PAGE_028",
        "page_number": 28,
        "stage": "B",
        "stage_label": "B단계 유형 뽀개기 [2]",
        "page_type": "stage_b_type",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t021},
                    {"kind": "problem", "data": make_problem(
                        95, "B0",
                        r"바닥에 닿으면 떨어뜨린 높이의 $\frac{3}{5}$만큼 수직으로 튀어 오르는 공이 있습니다. 이 공이 첫 번째로 튀어 오른 높이가 $2\frac{2}{5}\text{ m}$였을 때, 처음 공을 떨어뜨린 높이는 몇 $\text{m}$입니까?",
                        f"{tex_frac(a095)} $\\text{{m}}$",
                        r"$2\frac{2}{5} \div \frac{3}{5} = \frac{12}{5} \div \frac{3}{5} = 4(\text{m})$",
                        badges=["대표 문제"], answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        96, "B+",
                        r"바닥에 닿으면 직전 높이의 $\frac{2}{3}$만큼 튀어 오르는 공이 있습니다. 두 번째로 튀어 오른 높이가 $1\frac{1}{3}\text{ m}$였을 때, 처음 떨어뜨린 높이는 몇 $\text{m}$입니까?",
                        f"{tex_frac(a096)} $\\text{{m}}$",
                        r"(첫 번째 높이) $= 1\frac{1}{3} \div \frac{2}{3} = 2(\text{m})$"
                        + "\n" + r"(처음 높이) $= 2 \div \frac{2}{3} = 3(\text{m})$",
                        answer_unit="m"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t022},
                    {"kind": "problem", "data": make_problem(
                        97, "B0",
                        r"그림과 같이 똑같이 나눈 직사각형에서 색칠한 부분의 넓이가 $2\frac{1}{12}\text{ m}^2$일 때, 직사각형 전체의 넓이는 몇 $\text{m}^2$입니까?",
                        f"{tex_frac(a097)} $\\text{{m}}^2$",
                        r"색칠한 부분은 전체의 $\frac{5}{12}$이므로 (전체 넓이) $= 2\frac{1}{12} \div \frac{5}{12} = \frac{25}{12} \div \frac{5}{12} = 5(\text{m}^2)$",
                        badges=["대표 문제"], svg_id="SVG_P028_097", answer_unit="m²"
                    )},
                    {"kind": "problem", "data": make_problem(
                        98, "B+",
                        r"그림에서 색칠한 부분의 넓이가 $1\frac{4}{5}\text{ m}^2$일 때, 직사각형 전체의 넓이는 몇 $\text{m}^2$입니까?",
                        f"{tex_frac(a098)} $\\text{{m}}^2$",
                        r"색칠한 부분은 전체의 $\frac{3}{10}$이므로 (전체 넓이) $= 1\frac{4}{5} \div \frac{3}{10} = \frac{9}{5} \times \frac{10}{3} = 6(\text{m}^2)$",
                        svg_id="SVG_P028_098", answer_unit="m²"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_029: STAGE B [2] - FOCUS TYPE 023 & TYPE 024 (099~102)
    # ------------------------------------------------------------------
    t023 = make_type_box(
        23,
        "수 카드로 나눗셈 만들기",
        "019쪽 1-4, 020쪽 1-5",
        [
            "[1단계] 몫이 가장 크려면 (가장 큰 분수) ÷ (가장 작은 분수)로 만듭니다.",
            "[2단계] 몫이 가장 작으려면 (가장 작은 분수) ÷ (가장 큰 분수)로 만듭니다.",
        ],
        r"예 수 카드 [2], [5], [7] → 가장 큰 진분수 $\frac{5}{7}$, 가장 작은 진분수 $\frac{2}{7}$",
        is_focus=True,
    )
    t024 = make_type_box(
        24,
        "바르게 계산한 값 구하기",
        "019쪽 1-4, 020쪽 1-5",
        [
            "[1단계] 잘못 계산한 식에서 거꾸로 계산하여 '어떤 수'를 먼저 구합니다.",
            "[2단계] 구한 '어떤 수'를 원래의 바른 식에 대입하여 계산합니다.",
        ],
        r"예 $\square \times \frac{2}{3} = 4 \rightarrow \square = 6 \rightarrow$ 바른 값: $6 \div \frac{2}{3} = 9$",
        is_focus=True,
    )
    # 099: cards [2],[5],[7] -> max quotient of (□/7) ÷ (□/7) using 2 cards -> (5/7) ÷ (2/7) = 2 1/2
    a099 = F(5, 7) / F(2, 7)
    assert a099 == F(5, 2)
    # 100: cards [3],[4],[7],[9] -> pick 4 cards once each for (□/□) ÷ (□/□) (proper fractions) -> max = (7/9) ÷ (3/4)? Wait: compare 7/9 ÷ 3/4 = 28/27 vs 4/7 ÷ 3/9 = 12/7 vs 7/9 ÷ 3/4 vs 3/4 ÷ 7/9. Let's check ALL permutations of (a/b) ÷ (c/d) with a<b and c<d!
    from itertools import permutations
    best_100 = max(
        (F(a, b) / F(c, d), a, b, c, d)
        for a, b, c, d in permutations([3, 4, 7, 9])
        if a < b and c < d
    )
    # best_100: (a/b)/(c/d) = (a*d)/(b*c) -> maximize a*d, minimize b*c -> a=7, d=9, b=4? No a<b -> (3/4)÷(7/9)=27/28, (4/7)÷(3/9)=12/7, (7/9)÷(3/4)=28/27, (4/9)÷(3/7)=28/27, (3/7)÷(4/9)=27/28
    # Let's verify what best_100 actually is!
    a100, ba, bb, bc, bd = best_100
    assert a100 == F(4, 7) / F(3, 9)  # = 12/7 = 1 5/7! Because 3/9 = 1/3 is smallest proper fraction and 4/7 is remaining!
    # 101: 어떤 수 ÷ 1 1/3 해야 할 것을 잘못하여 곱했더니 3 1/3 -> 어떤 수 = 10/3 ÷ 4/3 = 5/2 = 2 1/2 -> 바른 값 = 5/2 ÷ 4/3 = 15/8 = 1 7/8
    x101 = MF(3, 1, 3) / MF(1, 1, 3)
    a101 = x101 / MF(1, 1, 3)
    assert x101 == F(5, 2) and a101 == F(15, 8)
    # 102: 어떤 수 × 2/5 해야 할 것을 잘못하여 나누었더니 6 1/4 -> 어떤 수 = 25/4 × 2/5 = 5/2 -> 바른 값 = 5/2 × 2/5 = 1
    x102 = MF(6, 1, 4) * F(2, 5)
    a102 = x102 * F(2, 5)
    assert x102 == F(5, 2) and a102 == 1

    pages.append({
        "page_id": "PAGE_029",
        "page_number": 29,
        "stage": "B_FOCUS",
        "stage_label": "B단계 유형 뽀개기 [2] · 집중 공략",
        "page_type": "stage_b_focus",
        "layout_id": "LAYOUT_STAGE_B_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "type_box", "data": t023},
                    {"kind": "problem", "data": make_problem(
                        99, "B0",
                        r"수 카드 $3$장 중 $2$장을 골라 $\square$ 안에 한 번씩만 써넣어 몫이 가장 큰 나눗셈을 만들고 그 몫을 구하시오."
                        + "\n" + r"$\frac{\square}{7} \div \frac{\square}{7}$",
                        tex_frac(a099),
                        r"분모가 $7$로 같으므로 분자가 가장 큰 $\frac{5}{7}$을 가장 작은 $\frac{2}{7}$로 나누어야 몫이 가장 큽니다."
                        + "\n" + r"$\frac{5}{7} \div \frac{2}{7} = 5 \div 2 = 2\frac{1}{2}$",
                        badges=["대표 문제"], svg_id="SVG_P029_099"
                    )},
                    {"kind": "problem", "data": make_problem(
                        100, "B+",
                        r"수 카드 $4$장을 한 번씩 모두 사용하여 (진분수)÷(진분수) 식을 만들 때, 가장 큰 몫을 구하시오.",
                        tex_frac(a100),
                        r"$\frac{a}{b} \div \frac{c}{d} = \frac{a \times d}{b \times c}$에서 분자가 크고 분모가 작아야 합니다. 두 진분수를 $\frac{4}{7}$과 $\frac{3}{9}$로 놓으면 $\frac{4}{7} \div \frac{3}{9} = \frac{4}{7} \times \frac{9}{3} = \frac{12}{7} = 1\frac{5}{7}$로 가장 큽니다.",
                        svg_id="SVG_P029_100"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "type_box", "data": t024},
                    {"kind": "problem", "data": make_problem(
                        101, "B0",
                        r"어떤 수를 $1\frac{1}{3}$로 나누어야 할 것을 잘못하여 곱했더니 $3\frac{1}{3}$이 되었습니다. 바르게 계산한 값을 구하시오.",
                        tex_frac(a101),
                        r"① (어떤 수) $= 3\frac{1}{3} \div 1\frac{1}{3} = \frac{10}{3} \div \frac{4}{3} = \frac{5}{2} = 2\frac{1}{2}$"
                        + "\n" + r"② (바르게 계산한 값) $= \frac{5}{2} \div 1\frac{1}{3} = \frac{5}{2} \times \frac{3}{4} = \frac{15}{8} = 1\frac{7}{8}$",
                        badges=["대표 문제"]
                    )},
                    {"kind": "problem", "data": make_problem(
                        102, "B+",
                        r"어떤 수에 $\frac{2}{5}$를 곱해야 할 것을 잘못하여 나누었더니 $6\frac{1}{4}$이 되었습니다. 바르게 계산한 값을 풀이 과정을 쓰고, 답을 구하시오.",
                        tex_frac(a102),
                        r"① (어떤 수) $= 6\frac{1}{4} \times \frac{2}{5} = \frac{25}{4} \times \frac{2}{5} = \frac{5}{2} = 2\frac{1}{2}$"
                        + "\n" + r"② (바르게 계산한 값) $= \frac{5}{2} \times \frac{2}{5} = 1$",
                        badges=["서술형"],
                        narrative_steps=["1단계: 잘못 계산한 식에서 어떤 수 구하기", "2단계: 바르게 계산한 값 구하기"],
                    )},
                ]
            },
        ],
    })

    return pages
