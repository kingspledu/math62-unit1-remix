"""Math formatting and verification utilities for Elementary Math 6-2 Unit 1 Remix."""
from fractions import Fraction
from math import gcd, lcm


def F(n, d=1):
    return Fraction(n, d)


def MF(w, n, d):
    """Mixed number w + n/d as exact Fraction."""
    return Fraction(w * d + n, d)


def tex_frac(val, mixed=True, wrap=True):
    """Format Fraction or int as LaTeX string."""
    f = Fraction(val)
    if f.denominator == 1:
        s = str(f.numerator)
    elif mixed and abs(f.numerator) > f.denominator:
        sign = "-" if f.numerator < 0 else ""
        a = abs(f.numerator)
        w, r = divmod(a, f.denominator)
        s = f"{sign}{w}\\frac{{{r}}}{{{f.denominator}}}"
    else:
        sign = "-" if f.numerator < 0 else ""
        s = f"{sign}\\frac{{{abs(f.numerator)}}}{{{f.denominator}}}"
    return f"${s}$" if wrap else s


def tex_imp(val, wrap=True):
    """Format Fraction as improper fraction (never mixed)."""
    return tex_frac(val, mixed=False, wrap=wrap)


def raw_frac(n, d, wrap=True):
    """Unreduced fraction n/d as LaTeX string."""
    s = f"\\frac{{{n}}}{{{d}}}"
    return f"${s}$" if wrap else s


def raw_mixed(w, n, d, wrap=True):
    s = f"{w}\\frac{{{n}}}{{{d}}}"
    return f"${s}$" if wrap else s


def solve_same_denom(a, b, d):
    """(a/d) ÷ (b/d) exact answer + solution string."""
    ans = Fraction(a, b)
    ans_tex = tex_frac(ans, mixed=True)
    if a % b == 0:
        sol = f"$\\frac{{{a}}}{{{d}}} \\div \\frac{{{b}}}{{{d}}} = {a} \\div {b} = {a // b}$"
    else:
        g = gcd(a, b)
        base = f"$\\frac{{{a}}}{{{d}}} \\div \\frac{{{b}}}{{{d}}} = {a} \\div {b} = \\frac{{{a}}}{{{b}}}"
        if g > 1 or a > b:
            base += f" = {tex_frac(ans, mixed=True, wrap=False)}$"
        else:
            base += "$"
        sol = base
    return ans, ans_tex, sol


def solve_diff_denom(a, d1, b, d2):
    """(a/d1) ÷ (b/d2) via common denominator."""
    L = lcm(d1, d2)
    na = a * (L // d1)
    nb = b * (L // d2)
    ans = Fraction(na, nb)
    ans_tex = tex_frac(ans, mixed=True)
    sol = (
        f"$\\frac{{{a}}}{{{d1}}} \\div \\frac{{{b}}}{{{d2}}} "
        f"= \\frac{{{na}}}{{{L}}} \\div \\frac{{{nb}}}{{{L}}} "
        f"= {na} \\div {nb} = {tex_frac(ans, mixed=True, wrap=False)}$"
    )
    return ans, ans_tex, sol


def solve_nat_div_frac(n, a, d):
    """n ÷ (a/d) exact answer + solution string."""
    ans = Fraction(n * d, a)
    ans_tex = tex_frac(ans, mixed=True)
    if a == 1:
        sol = f"${n} \\div \\frac{{1}}{{{d}}} = {n} \\times {d} = {n * d}$"
    elif n % a == 0:
        sol = f"${n} \\div \\frac{{{a}}}{{{d}}} = ({n} \\div {a}) \\times {d} = {n // a} \\times {d} = {ans.numerator}$"
    else:
        sol = f"${n} \\div \\frac{{{a}}}{{{d}}} = {n} \\times \\frac{{{d}}}{{{a}}} = {tex_frac(ans, mixed=True, wrap=False)}$"
    return ans, ans_tex, sol


def solve_mult_method(f1, f2, show_mixed1=False, show_mixed2=False):
    """f1 ÷ f2 via reciprocal multiplication."""
    f1 = Fraction(f1)
    f2 = Fraction(f2)
    ans = f1 / f2
    ans_tex = tex_frac(ans, mixed=True)
    s1 = tex_frac(f1, mixed=show_mixed1, wrap=False)
    s2 = tex_frac(f2, mixed=show_mixed2, wrap=False)
    i1 = tex_imp(f1, wrap=False)
    i2 = tex_imp(f2, wrap=False)
    rec = tex_imp(Fraction(f2.denominator, f2.numerator), wrap=False)
    if show_mixed1 or show_mixed2:
        sol = f"${s1} \\div {s2} = {i1} \\div {i2} = {i1} \\times {rec} = {tex_frac(ans, mixed=True, wrap=False)}$"
    else:
        sol = f"${s1} \\div {s2} = {i1} \\times {rec} = {tex_frac(ans, mixed=True, wrap=False)}$"
    return ans, ans_tex, sol


def make_problem(
    num,
    difficulty,
    stem,
    answer,
    solution,
    badges=None,
    sub_items=None,
    narrative_steps=None,
    answer_unit="",
    answer_box=True,
    svg_id=None,
    condition_lines=None,
    note="",
):
    return {
        "number": f"{int(num):03d}",
        "difficulty": difficulty,
        "badges": badges or [],
        "stem": stem,
        "sub_items": sub_items or [],
        "condition_lines": condition_lines or [],
        "narrative_steps": narrative_steps or [],
        "answer_box": answer_box,
        "answer_unit": answer_unit,
        "svg_id": svg_id,
        "answer": answer,
        "solution": solution,
        "note": note,
    }


def make_type_box(type_num, title, concept_ref, bullets, example, is_focus=False, tag=""):
    return {
        "type_num": f"{int(type_num):03d}",
        "title": title,
        "concept_ref": concept_ref,
        "bullets": bullets,
        "example": example,
        "is_focus": is_focus,
        "tag": tag,
    }
