"""Part 3: PAGE_030~033 (Stage C Challenge, 103~118) + PAGE_034 (Closing Math Playground)."""
from math import gcd, lcm
from math_utils import F, MF, tex_frac, make_problem


def build_part3():
    pages = []

    # ------------------------------------------------------------------
    # PAGE_030: STAGE C - 103~106
    # ------------------------------------------------------------------
    # 103: (□ + 1 1/4) ÷ 5/6 = 4 1/5 -> □ + 5/4 = 21/5 * 5/6 = 7/2 -> □ = 7/2 - 5/4 = 9/4 = 2 1/4
    a103 = MF(4, 1, 5) * F(5, 6) - MF(1, 1, 4)
    assert a103 == MF(2, 1, 4)

    # 104: pattern: 1/2 ÷ 1/3, 2/3 ÷ 2/4, 3/4 ÷ 3/5, ... -> nth term = (n/(n+1)) ÷ (n/(n+2)) = (n+2)/(n+1)
    # 10th term: (10/11) ÷ (10/12) = 12/11 = 1 1/11
    a104 = F(10, 11) / F(10, 12)
    assert a104 == MF(1, 1, 11)

    # 105: 물통에 물이 가득 차 있었는데 첫날 2/5를 쓰고, 둘째 날 남은 물의 3/4을 썼더니 1 1/2 L가 남았다. 처음 물의 양?
    # remaining = x * (3/5) * (1/4) = (3/20)x = 3/2 -> x = 10 L
    a105 = MF(1, 1, 2) / (F(3, 5) * F(1, 4))
    assert a105 == 10

    # 106 [서술형]: 어떤 분수의 분모는 12이고, 이 분수를 3/8으로 나눈 몫이 2 2/9일 때 어떤 분수를 기약분수로 구하시오.
    # x ÷ 3/8 = 20/9 -> x = 20/9 * 3/8 = 5/6 (wait: denominator 12 -> 10/12, reduced 5/6!)
    a106 = MF(2, 2, 9) * F(3, 8)
    assert a106 == F(5, 6)

    pages.append({
        "page_id": "PAGE_030",
        "page_number": 30,
        "stage": "C",
        "stage_label": "C단계 응용 도전하기",
        "page_type": "stage_c_challenge",
        "layout_id": "LAYOUT_STAGE_C_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        103, "C",
                        r"$\square$ 안에 알맞은 대분수를 구하시오." + "\n" + r"$\left(\square + 1\frac{1}{4}\right) \div \frac{5}{6} = 4\frac{1}{5}$",
                        tex_frac(a103),
                        r"$\square + 1\frac{1}{4} = 4\frac{1}{5} \times \frac{5}{6} = \frac{21}{5} \times \frac{5}{6} = \frac{7}{2} = 3\frac{1}{2}$"
                        + "\n" + r"$\square = 3\frac{1}{2} - 1\frac{1}{4} = 3\frac{2}{4} - 1\frac{1}{4} = 2\frac{1}{4}$",
                    )},
                    {"kind": "problem", "data": make_problem(
                        104, "C",
                        r"다음 나눗셈의 규칙을 찾아 $10$번째에 놓일 식의 몫을 대분수로 구하시오."
                        + "\n" + r"$\frac{1}{2} \div \frac{1}{3}, \quad \frac{2}{3} \div \frac{2}{4}, \quad \frac{3}{4} \div \frac{3}{5}, \quad \cdots$",
                        tex_frac(a104),
                        r"$n$번째 식은 $\frac{n}{n+1} \div \frac{n}{n+2} = \frac{n+2}{n+1}$입니다."
                        + "\n" + r"$10$번째 식: $\frac{10}{11} \div \frac{10}{12} = \frac{12}{11} = 1\frac{1}{11}$",
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        105, "C",
                        r"물통에 물이 가득 들어 있었습니다. 어제 전체 물의 $\frac{2}{5}$를 사용하고, 오늘 남은 물의 $\frac{3}{4}$을 사용했더니 물통에 $1\frac{1}{2}\text{ L}$의 물이 남았습니다. 처음 물통에 들어 있던 물은 몇 $\text{L}$입니까?",
                        f"{tex_frac(a105)} $\\text{{L}}$",
                        r"어제 쓰고 남은 물은 전체의 $1 - \frac{2}{5} = \frac{3}{5}$이고, 오늘 쓰고 남은 물은 전체의 $\frac{3}{5} \times \left(1 - \frac{3}{4}\right) = \frac{3}{20}$입니다."
                        + "\n" + r"(처음 물의 양) $= 1\frac{1}{2} \div \frac{3}{20} = \frac{3}{2} \times \frac{20}{3} = 10(\text{L})$",
                        answer_unit="L"
                    )},
                    {"kind": "problem", "data": make_problem(
                        106, "C",
                        r"어떤 분수를 $\frac{3}{8}$으로 나눈 몫이 $2\frac{2}{9}$입니다. 이 분수를 기약분수로 구하는 풀이 과정을 쓰고, 답을 구하시오.",
                        tex_frac(a106),
                        r"(어떤 분수) $= 2\frac{2}{9} \times \frac{3}{8} = \frac{20}{9} \times \frac{3}{8} = \frac{5}{6}$",
                        badges=["서술형"],
                        narrative_steps=["1단계: 나눗셈과 곱셈의 관계를 이용해 식 세우기", "2단계: 약분하여 기약분수로 답 구하기"],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_031: STAGE C - 107~110
    # ------------------------------------------------------------------
    # 107: number line ticks=15, 가=4/15, 나=13/15 -> (나 - 가) ÷ 가 = (9/15) ÷ (4/15) = 9/4 = 2 1/4
    a107 = (F(13, 15) - F(4, 15)) / F(4, 15)
    assert a107 == MF(2, 1, 4)

    # 108 [통합교과]: 지구 무게의 1/6이 달의 무게. 달에서 5 1/4 kg인 물체는 지구에서 몇 kg? -> 5 1/4 ÷ 1/6 = 31 1/2 kg
    a108 = MF(5, 1, 4) / F(1, 6)
    assert a108 == MF(31, 1, 2)

    # 109: 지호는 어떤 일의 3/8을 하는 데 1 1/2시간, 수아는 같은 일의 2/5를 하는 데 1 1/5시간 걸림. 둘이 함께 전체 일을 끝내는 데 걸리는 시간?
    # 지호 1시간: (3/8) ÷ (3/2) = 1/4, 수아 1시간: (2/5) ÷ (6/5) = 1/3 -> 함께 1시간: 1/4 + 1/3 = 7/12 -> 전체: 1 ÷ 7/12 = 1 5/7시간
    r_jiho = F(3, 8) / MF(1, 1, 2)
    r_sua = F(2, 5) / MF(1, 1, 5)
    a109 = F(1) / (r_jiho + r_sua)
    assert r_jiho == F(1, 4) and r_sua == F(1, 3) and a109 == MF(1, 5, 7)

    # 110: A, B 두 수도꼭지. A는 1시간에 2 1/3 L, B는 1시간에 1 5/6 L. 두 수도꼭지를 동시에 열어 25 L를 채우는 데 걸리는 시간?
    # 2 1/3 + 1 5/6 = 4 1/6 = 25/6 -> 25 ÷ 25/6 = 6시간
    a110 = F(25) / (MF(2, 1, 3) + MF(1, 5, 6))
    assert a110 == 6

    pages.append({
        "page_id": "PAGE_031",
        "page_number": 31,
        "stage": "C",
        "stage_label": "C단계 응용 도전하기",
        "page_type": "stage_c_challenge",
        "layout_id": "LAYOUT_STAGE_C_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        107, "C",
                        "수직선에서 두 수 ㉮, ㉯의 차는 ㉮의 몇 배인지 대분수로 구하시오.",
                        f"{tex_frac(a107)}배",
                        r"㉮ $= \frac{4}{15}$, ㉯ $= \frac{13}{15}$이므로 ㉯ $-$ ㉮ $= \frac{9}{15}$입니다."
                        + "\n" + r"$\frac{9}{15} \div \frac{4}{15} = 9 \div 4 = 2\frac{1}{4}$(배)",
                        svg_id="SVG_P031_107", answer_unit="배"
                    )},
                    {"kind": "problem", "data": make_problem(
                        108, "C",
                        r"달에서 물체의 무게는 지구에서 잰 무게의 $\frac{1}{6}$입니다. 달에서 무게가 $5\frac{1}{4}\text{ kg}$인 탐사 장비의 지구에서의 무게는 몇 $\text{kg}$입니까?",
                        f"{tex_frac(a108)} $\\text{{kg}}$",
                        r"$5\frac{1}{4} \div \frac{1}{6} = \frac{21}{4} \times 6 = \frac{63}{2} = 31\frac{1}{2}(\text{kg})$",
                        badges=["통합교과"], answer_unit="kg"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        109, "C",
                        r"지호는 어떤 일의 $\frac{3}{8}$을 하는 데 $1\frac{1}{2}$시간이 걸리고, 수아는 같은 일의 $\frac{2}{5}$를 하는 데 $1\frac{1}{5}$시간이 걸립니다. 두 사람이 함께 이 일 전체를 끝내는 데 걸리는 시간은 몇 시간입니까?",
                        f"{tex_frac(a109)}시간",
                        r"지호가 $1$시간에 하는 일: $\frac{3}{8} \div 1\frac{1}{2} = \frac{1}{4}$, 수아가 $1$시간에 하는 일: $\frac{2}{5} \div 1\frac{1}{5} = \frac{1}{3}$"
                        + "\n" + r"함께 $1$시간에 하는 일: $\frac{1}{4} + \frac{1}{3} = \frac{7}{12}$"
                        + "\n" + r"전체 걸리는 시간: $1 \div \frac{7}{12} = 1\frac{5}{7}$(시간)",
                        answer_unit="시간"
                    )},
                    {"kind": "problem", "data": make_problem(
                        110, "C",
                        r"가 수도꼭지에서는 $1$시간에 $2\frac{1}{3}\text{ L}$, 나 수도꼭지에서는 $1$시간에 $1\frac{5}{6}\text{ L}$의 물이 나옵니다. 두 수도꼭지를 동시에 열어 빈 수조에 $25\text{ L}$의 물을 채우려면 몇 시간이 걸립니까?",
                        f"{tex_frac(a110)}시간",
                        r"두 수도꼭지에서 $1$시간에 나오는 물: $2\frac{1}{3} + 1\frac{5}{6} = 4\frac{1}{6}(\text{L})$"
                        + "\n" + r"$25 \div 4\frac{1}{6} = 25 \div \frac{25}{6} = 6$(시간)",
                        answer_unit="시간"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_032: STAGE C - 111~114
    # ------------------------------------------------------------------
    # 111: 직사각형 가로를 1 1/4배, 세로를 4/5배 했을 때 바뀐 넓이가 12 m^2이면 처음 넓이는?
    # 5/4 * 4/5 = 1 -> too trivial; let's use 가로 1 1/2배, 세로 4/5배 -> 비율 6/5 -> 바뀐 넓이 15 m^2 -> 처음 넓이 = 15 ÷ 6/5 = 12 1/2 m^2
    a111 = F(15) / (MF(1, 1, 2) * F(4, 5))
    assert a111 == MF(12, 1, 2)

    # 112: 밀가루 10 1/2 kg을 한 봉지에 1 2/5 kg씩 나누어 담고 남은 밀가루는?
    # 10 1/2 ÷ 1 2/5 = 21/2 ÷ 7/5 = 15/2 = 7 1/2 -> 7봉지, 남는 밀가루 = 21/2 - 7*(7/5) = 21/2 - 49/5 = (105-98)/10 = 7/10 kg
    q112 = MF(10, 1, 2) / MF(1, 2, 5)
    r112 = MF(10, 1, 2) - 7 * MF(1, 2, 5)
    assert q112 == F(15, 2) and r112 == F(7, 10)

    # 113: 소금물이나 색종이 대신: 어떤 색 테이프의 3/7을 쓰고 남은 부분의 2/5를 또 썼더니 처음보다 4 4/5 m가 줄어들었다. 처음 테이프 길이?
    # 사용한 비율 = 3/7 + (4/7)*(2/5) = 3/7 + 8/35 = 23/35 -> messy. Let's use 1/3 쓰고, 남은 것의 3/4을 썼더니 사용한 길이가 5 5/6 m!
    # 사용 비율 = 1/3 + (2/3)*(3/4) = 1/3 + 1/2 = 5/6 -> 처음 길이 = 5 5/6 ÷ 5/6 = 7 m! Super clean!
    used_ratio_113 = F(1, 3) + F(2, 3) * F(3, 4)
    a113 = MF(5, 5, 6) / used_ratio_113
    assert used_ratio_113 == F(5, 6) and a113 == 7

    # 114 [서술형]: 일정한 빠르기로 3/4시간에 2 5/8 km를 가는 사람이 5 1/4 km를 가는 데 걸리는 시간?
    # 1시간 거리 = 21/8 ÷ 3/4 = 7/2 km -> 시간 = 21/4 ÷ 7/2 = 1 1/2시간
    v114 = MF(2, 5, 8) / F(3, 4)
    a114 = MF(5, 1, 4) / v114
    assert v114 == F(7, 2) and a114 == MF(1, 1, 2)

    pages.append({
        "page_id": "PAGE_032",
        "page_number": 32,
        "stage": "C",
        "stage_label": "C단계 응용 도전하기",
        "page_type": "stage_c_challenge",
        "layout_id": "LAYOUT_STAGE_C_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        111, "C",
                        r"어떤 직사각형의 가로를 처음의 $1\frac{1}{2}$배, 세로를 처음의 $\frac{4}{5}$배로 바꿨더니 넓이가 $15\text{ m}^2$가 되었습니다. 처음 직사각형의 넓이는 몇 $\text{m}^2$입니까?",
                        f"{tex_frac(a111)} $\\text{{m}}^2$",
                        r"바뀐 넓이는 처음 넓이의 $1\frac{1}{2} \times \frac{4}{5} = \frac{3}{2} \times \frac{4}{5} = \frac{6}{5}$배입니다."
                        + "\n" + r"(처음 넓이) $= 15 \div \frac{6}{5} = 15 \times \frac{5}{6} = 12\frac{1}{2}(\text{m}^2)$",
                        answer_unit="m²"
                    )},
                    {"kind": "problem", "data": make_problem(
                        112, "C",
                        r"밀가루 $10\frac{1}{2}\text{ kg}$을 한 봉지에 $1\frac{2}{5}\text{ kg}$씩 최대한 많이 나누어 담으려고 합니다. 몇 봉지에 담을 수 있고, 남는 밀가루는 몇 $\text{kg}$입니까?",
                        r"$7$봉지, $\frac{7}{10}\text{ kg}$",
                        r"$10\frac{1}{2} \div 1\frac{2}{5} = \frac{21}{2} \times \frac{5}{7} = 7\frac{1}{2}$이므로 $7$봉지에 담을 수 있습니다."
                        + "\n" + r"남는 밀가루: $10\frac{1}{2} - 1\frac{2}{5} \times 7 = \frac{21}{2} - \frac{49}{5} = \frac{105 - 98}{10} = \frac{7}{10}(\text{kg})$",
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        113, "C",
                        r"색 테이프 전체의 $\frac{1}{3}$을 사용하고, 남은 테이프의 $\frac{3}{4}$을 또 사용했습니다. 지금까지 사용한 테이프의 길이가 모두 $5\frac{5}{6}\text{ m}$일 때, 처음 테이프의 길이는 몇 $\text{m}$입니까?",
                        f"{tex_frac(a113)} $\\text{{m}}$",
                        r"사용한 테이프는 전체의 $\frac{1}{3} + \left(1 - \frac{1}{3}\right) \times \frac{3}{4} = \frac{1}{3} + \frac{1}{2} = \frac{5}{6}$입니다."
                        + "\n" + r"(처음 길이) $= 5\frac{5}{6} \div \frac{5}{6} = \frac{35}{6} \div \frac{5}{6} = 7(\text{m})$",
                        answer_unit="m"
                    )},
                    {"kind": "problem", "data": make_problem(
                        114, "C",
                        r"일정한 빠르기로 $\frac{3}{4}$시간 동안 $2\frac{5}{8}\text{ km}$를 걷는 사람이 있습니다. 이 사람이 같은 빠르기로 $5\frac{1}{4}\text{ km}$를 걷는 데 걸리는 시간은 몇 시간인지 풀이 과정을 쓰고, 답을 구하시오.",
                        f"{tex_frac(a114)}시간",
                        r"① $1$시간 동안 걷는 거리: $2\frac{5}{8} \div \frac{3}{4} = \frac{21}{8} \times \frac{4}{3} = 3\frac{1}{2}(\text{km})$"
                        + "\n" + r"② $5\frac{1}{4}\text{ km}$를 걷는 시간: $5\frac{1}{4} \div 3\frac{1}{2} = \frac{21}{4} \times \frac{2}{7} = 1\frac{1}{2}$(시간)",
                        badges=["서술형"],
                        narrative_steps=["1단계: 1시간 동안 걷는 거리 구하기", "2단계: 5 1/4 km를 걷는 데 걸리는 시간 구하기"],
                        answer_unit="시간"
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_033: STAGE C - 115~118 (경시수준 포함)
    # ------------------------------------------------------------------
    # 115: 전체 학생의 5/12가 남학생, 남학생의 3/5이 운동부. 운동부 남학생이 15명일 때 전체 학생 수?
    # 5/12 * 3/5 = 1/4 -> 15 ÷ 1/4 = 60명
    a115 = F(15) / (F(5, 12) * F(3, 5))
    assert a115 == 60

    # 116: 자전거 A는 1/3시간에 4 1/2 km, B는 2/5시간에 4 4/5 km. 두 자전거가 같은 지점에서 반대 방향으로 출발해 38 1/4 km 떨어지려면 몇 시간?
    # vA = 9/2 ÷ 1/3 = 27/2 = 13.5 km/h, vB = 24/5 ÷ 2/5 = 12 km/h -> vA+vB = 51/2 km/h -> 153/4 ÷ 51/2 = 3/2 = 1 1/2시간
    vA = MF(4, 1, 2) / F(1, 3)
    vB = MF(4, 4, 5) / F(2, 5)
    a116 = MF(38, 1, 4) / (vA + vB)
    assert vA == F(27, 2) and vB == 12 and a116 == MF(1, 1, 2)

    # 117 [경시수준]: 길이가 1/4 km인 열차가 일정한 빠르기로 1/20시간에 3 km를 달림(시속 60 km). 길이가 1 1/4 km인 터널을 완전히 통과하는 데 걸리는 시간(분)?
    # 총 이동 거리 = 1/4 + 1 1/4 = 1 1/2 km. 속력 = 3 ÷ 1/20 = 60 km/h (분속 1 km). 걸리는 시간 = 3/2 ÷ 60 = 1/40시간 = 1 1/2분!
    v_train = F(3) / F(1, 20)
    dist_117 = F(1, 4) + MF(1, 1, 4)
    t_hr = dist_117 / v_train
    a117_min = t_hr * 60
    assert v_train == 60 and a117_min == MF(1, 1, 2)

    # 118 [경시수준]: 조건 박스 — 4/9으로 나누면 몫이 자연수, 6/15(=2/5) -> let's use 4/9 and 6/25? No, 4/9 and 5/6!
    # 조건: • 4/9로 나누면 몫이 자연수, • 6/15(no, reduced: 5/6)으로 나누어도 몫이 자연수.
    # 가장 작은 분수 = lcm(4, 5) / gcd(9, 6) = 20 / 3 = 6 2/3!
    # Verify: (20/3) ÷ (4/9) = 15 (natural!), (20/3) ÷ (5/6) = 8 (natural!), gcd(15, 8) = 1 -> minimal!
    num_118 = lcm(4, 5)
    den_118 = gcd(9, 6)
    a118 = F(num_118, den_118)
    assert (a118 / F(4, 9)).denominator == 1 and (a118 / F(5, 6)).denominator == 1
    assert gcd((a118 / F(4, 9)).numerator, (a118 / F(5, 6)).numerator) == 1

    pages.append({
        "page_id": "PAGE_033",
        "page_number": 33,
        "stage": "C",
        "stage_label": "C단계 응용 도전하기",
        "page_type": "stage_c_challenge",
        "layout_id": "LAYOUT_STAGE_C_2COL",
        "columns": [
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        115, "C",
                        r"어느 학교 $6$학년 전체 학생의 $\frac{5}{12}$는 남학생이고, 남학생의 $\frac{3}{5}$은 운동부에 가입해 있습니다. 운동부에 가입한 남학생이 $15$명일 때, $6$학년 전체 학생은 몇 명입니까?",
                        f"{tex_frac(a115)}명",
                        r"운동부 남학생은 전체 학생의 $\frac{5}{12} \times \frac{3}{5} = \frac{1}{4}$입니다."
                        + "\n" + r"(전체 학생 수) $= 15 \div \frac{1}{4} = 60$(명)",
                        answer_unit="명"
                    )},
                    {"kind": "problem", "data": make_problem(
                        116, "C",
                        r"일정한 빠르기로 달리는 자전거 A는 $\frac{1}{3}$시간에 $4\frac{1}{2}\text{ km}$, 자전거 B는 $\frac{2}{5}$시간에 $4\frac{4}{5}\text{ km}$를 갑니다. 두 자전거가 같은 지점에서 서로 반대 방향으로 동시에 출발하여 $38\frac{1}{4}\text{ km}$만큼 떨어지려면 몇 시간이 걸립니까?",
                        f"{tex_frac(a116)}시간",
                        r"A의 시속: $4\frac{1}{2} \div \frac{1}{3} = 13\frac{1}{2}(\text{km})$, B의 시속: $4\frac{4}{5} \div \frac{2}{5} = 12(\text{km})$"
                        + "\n" + r"$1$시간에 멀어지는 거리: $13\frac{1}{2} + 12 = 25\frac{1}{2}(\text{km})$"
                        + "\n" + r"걸리는 시간: $38\frac{1}{4} \div 25\frac{1}{2} = \frac{153}{4} \times \frac{2}{51} = 1\frac{1}{2}$(시간)",
                        answer_unit="시간"
                    )},
                ]
            },
            {
                "items": [
                    {"kind": "problem", "data": make_problem(
                        117, "C",
                        r"길이가 $\frac{1}{4}\text{ km}$인 열차가 일정한 빠르기로 $\frac{1}{20}$시간 동안 $3\text{ km}$를 달립니다. 이 열차가 길이가 $1\frac{1}{4}\text{ km}$인 터널에 들어가기 시작하여 완전히 빠져나오는 데 걸리는 시간은 몇 분입니까?",
                        f"{tex_frac(a117_min)}분",
                        r"열차의 $1$시간 이동 거리: $3 \div \frac{1}{20} = 60(\text{km})$"
                        + "\n" + r"완전히 통과할 때 이동 거리: $\frac{1}{4} + 1\frac{1}{4} = 1\frac{1}{2}(\text{km})$"
                        + "\n" + r"걸리는 시간: $1\frac{1}{2} \div 60 = \frac{1}{40}$(시간) $= \frac{1}{40} \times 60 = 1\frac{1}{2}$(분)",
                        badges=["경시수준"], answer_unit="분"
                    )},
                    {"kind": "problem", "data": make_problem(
                        118, "C",
                        "다음 조건을 모두 만족하는 가장 작은 기약분수를 대분수로 구하시오.",
                        tex_frac(a118),
                        r"구하는 분수를 $\frac{\text{분자}}{\text{분모}}$라 하면 $\frac{\text{분자}}{\text{분모}} \times \frac{9}{4}$와 $\frac{\text{분자}}{\text{분모}} \times \frac{6}{5}$이 모두 자연수여야 합니다."
                        + "\n" + r"분자는 $4$와 $5$의 최소공배수인 $20$, 분모는 $9$와 $6$의 최대공약수인 $3$이므로 $\frac{20}{3} = 6\frac{2}{3}$입니다.",
                        badges=["경시수준"],
                        condition_lines=[
                            r"$\frac{4}{9}$으로 나누면 몫이 자연수입니다.",
                            r"$\frac{5}{6}$로 나누어도 몫이 자연수입니다.",
                        ],
                    )},
                ]
            },
        ],
    })

    # ------------------------------------------------------------------
    # PAGE_034: CLOSING ACTIVITY (수학 놀이터 +)
    # ------------------------------------------------------------------
    # 6 distinct quotients:
    # ① 8/9 ÷ 2/9 = 4 (ㄷ)
    # ② 3/4 ÷ 1/8 = 6 (ㄱ)
    # ③ 5 ÷ 5/7 = 7 (ㄹ)
    # ④ 2 1/4 ÷ 3/4 = 3 (ㄴ)
    # ⑤ 5/6 ÷ 1/6 = 5 (ㅂ)
    # ⑥ 2 1/2 ÷ 1 1/4 = 2 (ㅁ)
    checks = [
        ("①", F(8, 9) / F(2, 9), 4, "ㄷ"),
        ("②", F(3, 4) / F(1, 8), 6, "ㄱ"),
        ("③", F(5) / F(5, 7), 7, "ㄹ"),
        ("④", MF(2, 1, 4) / F(3, 4), 3, "ㄴ"),
        ("⑤", F(5, 6) / F(1, 6), 5, "ㅂ"),
        ("⑥", MF(2, 1, 2) / MF(1, 1, 4), 2, "ㅁ"),
    ]
    for _, val, expected, _ in checks:
        assert val == expected

    pages.append({
        "page_id": "PAGE_034",
        "page_number": 34,
        "stage": "CLOSING",
        "stage_label": "수학 놀이터 +",
        "page_type": "unit_closing",
        "layout_id": "LAYOUT_UNIT_CLOSING_PLAYGROUND",
        "title": "분수의 나눗셈 물고기 짝짓기",
        "instruction": "아래 6개의 분수의 나눗셈 식을 계산하여 몫이 같은 물고기와 선으로 이어 보세요. 1단원을 모두 마친 자신에게 칭찬 도장을 찍어 보세요!",
        "svg_id": "SVG_P034_PLAY",
        "answer": "①-ㄷ($4$),  ②-ㄱ($6$),  ③-ㄹ($7$),  ④-ㄴ($3$),  ⑤-ㅂ($5$),  ⑥-ㅁ($2$)",
        "solution": (
            r"① $\frac{8}{9} \div \frac{2}{9} = 4$ (ㄷ)  "
            r"② $\frac{3}{4} \div \frac{1}{8} = 6$ (ㄱ)  "
            r"③ $5 \div \frac{5}{7} = 7$ (ㄹ)" + "\n" +
            r"④ $2\frac{1}{4} \div \frac{3}{4} = 3$ (ㄴ)  "
            r"⑤ $\frac{5}{6} \div \frac{1}{6} = 5$ (ㅂ)  "
            r"⑥ $2\frac{1}{2} \div 1\frac{1}{4} = 2$ (ㅁ)"
        ),
        "problems": [],
    })

    return pages
