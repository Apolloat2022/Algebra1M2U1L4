# M3T2 Review Test (Tue Jan 12) + split Topic 2 tests (Part A Thu Dec 10, Part B Wed Jan 13).
# Every item mirrors the 11-item End of Topic 2 Assessment (assessment/M3 TOPIC 2/) item for item: same skill, type,
# context and layout; only numbers and answer letters change. Each set below (review, A, B) uses its own numbers, so the
# review never previews the tests and neither copies the district test.
#   Review: all 11 + 4 extra practice -> Module 3 topic 2/REVIEW/T2-Review-Test*.pdf (deployed; keys locked by lock_keys.py)
#           + online self-check m3t2-review-test.html (General / IEP / 504), AES-encrypted with PAGE_PW
#   Part A: Lessons 1-3 (systems of equations: test Q1, 3, 4, 5, 9, 10, 11) -> assessment/M3 TOPIC 2/M3T2-Test-A*.pdf
#   Part B: Lessons 4-5 (inequalities: test Q2, 6, 7, 8)                   -> assessment/M3 TOPIC 2/M3T2-Test-B*.pdf
#   (tests are git-ignored: they stay on this computer)
# Run:  $env:PAGE_PW = '...'; python scripts/make_m3t2_review_test.py     then lock the review keys with lock_keys.py.
import base64
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import make_t2_review_test as R  # shared helpers: fr, mc, blank, ans, B, c1, tip, grid, CSS, bold_keys

ROOT = Path(__file__).parent.parent
RED = R.RED

SETS = {
    "review": dict(
        who="Ava", fA=15, rA=8, fB=25, rB=4, pos1=1,
        line2=(3, 2, 12), pts2=[(0, 7), (-1, 8), (4, 0), (3, 4)],
        s3=3, k3=6, m3=2, d3=-3, t3=5,
        att=(900, 10, 700, 30),
        zoo=(12, 7, 31, 277),
        lap=(14, 16, 4, 6, 360),
        ineq=(2, 7, 2, 6),
        f9=(1.75, 2.5, [-4, -2, 2, 6]), g9=(-4, 3, [-2, 0, 3, 5]),
        shirt=(360, 9, 15),
        q11=(4, 1, -1, -9)),
    "A": dict(
        who="Liam", fA=12, rA=9, fB=30, rB=5, pos1=2,
        s3=1, k3=5, m3=3, d3=-7, t3=2,
        att=(950, 10, 650, 30),
        zoo=(11, 6, 25, 210),
        f9=(2.5, -1.5, [-3, -1, 2, 4]), g9=(-2, 5, [-4, 0, 2, 6]),
        shirt=(400, 8, 13),
        q11=(2, 3, -3, -7)),
    "B": dict(
        line2=(2, 3, 12), pts2=[(0, 5), (-2, 6), (4, 3), (6, 0)],
        lap=(15, 17, 5, 8, 400),
        ineq=(3, 5, 2, 4)),
}
PART = {"A": [1, 3, 4, 5, 9, 10, 11], "B": [2, 6, 7, 8]}


def N(v):  # number with a real minus sign, no trailing .0
    return f"{v:g}".replace("-", "−")


def term(c, v):  # c·v with signs: "+ 3x", "− x"
    s = "−" if c < 0 else "+"
    a = abs(c)
    return f"{s} {'' if a == 1 else N(a)}{v}"


def lin(m, b, x="<i>x</i>"):  # "mx + b"
    first = ("−" if m < 0 else "") + ("" if abs(m) == 1 else N(abs(m))) + x
    return first + (f" {term(b, '')}" if b else "")


def sysm(a, b):  # stacked system with a left brace
    return f'<span class="sys"><span>{a}</span><span>{b}</span></span>'


def clip(poly, f):  # keep the part of a convex polygon where f(x, y) >= 0
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        fp, fq = f(*p), f(*q)
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def g88(lines=(), pts=(), poly=None):
    svg = R.grid(-8, 8, 1, 2, lines, pts)
    if not poly:
        return svg
    s = 300 / 16
    p = " ".join(f"{(x + 8) * s},{(8 - y) * s}" for x, y in poly)
    return svg.replace("</svg>", f'<polygon points="{p}" fill="{RED}" fill-opacity=".18"/></svg>')


def qgrid(xr, yr, xs, ys, lines=(), dots=(), poly=None, labels=True, xlab="x", ylab="y", W=300, H=250):
    """Quadrant-I grid with its own scales. lines: ((x1,y1),(x2,y2),color,dash). dots: (x,y). poly: shaded region."""
    X = lambda v: (v - xr[0]) / (xr[1] - xr[0]) * W
    Y = lambda v: H - (v - yr[0]) / (yr[1] - yr[0]) * H
    o = [f'<svg class="g" viewBox="-46 -16 {W + 70} {H + 50}" width="{W + 70}">']
    nx, ny = round((xr[1] - xr[0]) / xs), round((yr[1] - yr[0]) / ys)
    for k in range(nx + 1):
        o.append(f'<line x1="{k * W / nx}" y1="0" x2="{k * W / nx}" y2="{H}" stroke="#000" stroke-width="{1.6 if k == 0 and labels else .5}"/>')
        if labels and k:
            o.append(f'<text x="{k * W / nx}" y="{H + 14}" font-size="10" text-anchor="middle">{xr[0] + k * xs:g}</text>')
    for k in range(ny + 1):
        o.append(f'<line x1="0" y1="{H - k * H / ny}" x2="{W}" y2="{H - k * H / ny}" stroke="#000" stroke-width="{1.6 if k == 0 and labels else .5}"/>')
        if labels and (k or yr[0]):
            o.append(f'<text x="-4" y="{H - k * H / ny + 3}" font-size="10" text-anchor="end">{yr[0] + k * ys:g}</text>')
    if labels:
        o.append(f'<text x="{W / 2}" y="{H + 30}" font-size="11" text-anchor="middle">{xlab}</text>'
                 f'<text transform="translate(-38 {H / 2}) rotate(-90)" font-size="11" text-anchor="middle">{ylab}</text>')
    if poly:
        o.append(f'<polygon points="{" ".join(f"{X(a)},{Y(b)}" for a, b in poly)}" fill="{RED}" fill-opacity=".18"/>')
    for (x1, y1), (x2, y2), color, dash in lines:
        o.append(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="{color}" stroke-width="2.4"'
                 + (' stroke-dasharray="7 5"' if dash else "") + "/>")
    for x, y in dots:
        o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="3.6" fill="#000"/>')
    return "".join(o) + "</svg>"


# ---------------------------------------------------------------- answers, computed from the numbers
def solve(P):
    a = {}
    if "s3" in P:
        x = (P["s3"] - P["d3"]) / (P["m3"] + 1)
        a[3] = (x, P["s3"] - x)
        A0, Ar, B0, Br = P["att"]
        x = (A0 - B0) / (Br - Ar)
        a[4] = (x, A0 + Ar * x)
        ad, ch, n, tot = P["zoo"]
        x = (tot - ch * n) / (ad - ch)
        a[5] = (x, n - x)
        S, c, p = P["shirt"]
        a[10] = S / (p - c)
        m1, b1, m2, b2 = P["q11"]
        x = (b2 - b1) / (m1 - m2)
        a[11] = (x, m1 * x + b1)
    if "line2" in P:
        p, q, c = P["line2"]
        a[2] = next(i for i, (x, y) in enumerate(P["pts2"]) if p * x + q * y <= c)
        _, _, h1, h2, H = P["lap"]
        a[7] = (H / h1, H / h2)
        A, C, k, C2 = P["ineq"]
        a[8] = ((C2 + k * C) / (1 + k * A), C - A * (C2 + k * C) / (1 + k * A))
    return a


def q1_choices(P, iep=False):
    x = "<i>x</i>"
    y = "<i>y</i>"
    fA, rA, fB, rB = P["fA"], P["rA"], P["fB"], P["rB"]
    right = sysm(f"{y} = {fB} + {rB}{x}", f"{y} = {fA} + {rA}{x}")
    wrong = [sysm(f"{y} = {rB}{x} + {fA}", f"{y} = {rA}{x} + {fB}"), sysm(f"{y} = {fA}{x} + {rA}", f"{y} = {fB}{x} + {rB}"),
             sysm(f"{y} = {fB} + {rA}{x}", f"{y} = {fA} + {rB}{x}")]
    if iep:
        wrong = wrong[1:]
    pos = P["pos1"] % (len(wrong) + 1)
    return wrong[:pos] + [right] + wrong[pos:], "ABCD"[pos]


def q2_choices(P, iep=False):
    pts, r = P["pts2"], solve(P)[2]
    keep = [i for i in range(4) if i == r or not iep or i != [j for j in range(4) if j != r][1]]
    return [f"({N(pts[i][0])}, {N(pts[i][1])})" for i in keep], keep.index(r)


def q8_poly(P):
    A, C, k, C2 = P["ineq"]
    sq = [(-8, -8), (8, -8), (8, 8), (-8, 8)]
    return clip(clip(sq, lambda x, y: y + A * x - C), lambda x, y: (x - C2) / k - y - 1e-9)


def q8_lines(P):
    A, C, k, C2 = P["ineq"]
    return [((0, C), (1, C - A), RED, False, ""), ((0, -C2 / k), (k, (k - C2) / k), RED, True, "")]


def q3_lines(P):
    s, m, d = P["s3"], P["m3"], P["d3"]
    return [((0, s), (1, s - 1), RED, False, ""), ((0, d), (1, m + d), RED, False, "")]


def q3_eqs(P):
    x, y = "<i>x</i>", "<i>y</i>"
    k, s, m, d, t = P["k3"], P["s3"], P["m3"], P["d3"], P["t3"]
    return f"{k}{x} = {N(k * s)} − {k}{y}", f"{N(t * m)}{x} − {t}{y} = {N(-t * d)}"


def attendance(P):
    A0, Ar, B0, Br = P["att"]
    lines = [((0, A0), (18, A0 + 18 * Ar), "#000", False), ((0, B0), (18, B0 + 18 * Br), "#000", False)]
    dots = [(x, A0 + Ar * x) for x in range(0, 18, 2)] + [(x, B0 + Br * x) for x in range(0, 18, 2)]
    return qgrid((0, 20), (600, 1400), 2, 100, lines, dots, xlab="Years", ylab="Average Attendance")


def laptops(P, key, iep=False):
    s1, s2, h1, h2, H = P["lap"]
    if not key and not iep:
        return qgrid((0, 20), (0, 20), 1, 1, labels=False, W=260, H=260)
    xi, yi = H / h1, H / h2
    return qgrid((0, 100), (0, 100), 10, 10, [((0, yi), (xi, 0), RED, False)] if key else [],
                 poly=[(0, 0), (0, yi), (xi, 0)] if key else None,
                 xlab=f"x = {s1}-inch laptops", ylab=f"y = {s2}-inch laptops", W=260, H=260)


def table(name, m, b, xs):
    x, y = "<i>x</i>", "<i>y</i>"
    return (f'<table class="t"><tr><th colspan="2">Line <i>{name}</i></th></tr><tr><th>{x}</th><th>{y}</th></tr>'
            + "".join(f"<tr><td>{N(v)}</td><td>{N(m * v + b)}</td></tr>" for v in xs) + "</table>")


def tables(P):
    return f'<div style="display:flex;gap:40px">{table("f", *P["f9"])}{table("g", *P["g9"])}</div>'


# ---------------------------------------------------------------- general items (also the 504 items)
def items(P, nums):
    i = lambda s: f"<i>{s}</i>"
    x, y = i("x"), i("y")
    key, A = R.KEY, solve(P)
    Q = {}
    if 1 in nums:
        ch, letter = q1_choices(P)
        Q[1] = f"""<p>{P["who"]} wants to sign up for a streaming service. Company A charges a one-time fee of ${P["fA"]} and
        costs ${P["rA"]} per month. Company B charges a one-time fee of ${P["fB"]} and costs ${P["rB"]} per month. If {x}
        represents the number of months using the service and {y} represents the total cost of the service, which system
        of equations represents this situation?</p>
        {R.mc(ch, letter)}
        {R.ans("", f"Total = one-time fee + (rate)(months). A: y = {P['fA']} + {P['rA']}x. B: y = {P['fB']} + {P['rB']}x.")}"""
    if 2 in nums:
        p, q, c = P["line2"]
        ch, r = q2_choices(P)
        test = "; ".join(f"({N(a)}, {N(b)}) → {N(p * a + q * b)}" for a, b in P["pts2"])
        Q[2] = f"""<p>The graph of {c} = {p}{x} + {q}{y} is shown on the grid.</p>
        {g88([((0, c / q), (c / p, 0), "#000", False, "")])}
        <p>Which ordered pair is in the solution set of {c} ≥ {p}{x} + {q}{y}?</p>
        {R.mc(ch, "FGHJ"[r], "FGHJ")}
        {R.ans("", f"Test each point in {p}x + {q}y: {test}. Only {ch[r]} gives {c} or less (≥ includes the line).")}"""
    if 3 in nums:
        e1, e2 = q3_eqs(P)
        sx, sy = A[3]
        Q[3] = f"""<p>Graph the system of equations. Determine the solution.</p><p>{sysm(e1, e2)}</p>
        {g88(q3_lines(P) if key else [], [(sx, sy, f"({N(sx)}, {N(sy)})")] if key else [])}
        {R.blank("Solution:", f"({N(sx)}, {N(sy)})", f"{e1} → y = {lin(-1, P['s3'], 'x')}. {e2} → y = {lin(P['m3'], P['d3'], 'x')}. "
                 f"The lines cross at ({N(sx)}, {N(sy)}).")}"""
    if 4 in nums:
        sx, sy = A[4]
        Q[4] = f"""<p>The graphed system of linear equations shows the average attendance for two schools. Estimate the
        solution to the system, and explain what it represents.</p>
        {attendance(P)}<div class="work" style="height:.6in"></div>
        {R.blank("Solution:", f"about ({N(sx)}, {N(sy)})", f"After about {N(sx)} years, both schools have the same average "
                 f"attendance, about {sy:,.0f} students.")}"""
    if 5 in nums:
        ad, chd, n, tot = P["zoo"]
        a, c = A[5]
        Q[5] = f"""<p>Admission to a zoo costs ${ad} for adults and ${chd} for children. A group of {n} people attending the
        zoo paid a total of ${tot} in admission fees. How many adults and children went to the zoo?</p><div class="work"></div>
        {R.blank("Answer:", f"{N(a)} adults and {N(c)} children",
                 f"a + c = {n} and {ad}a + {chd}c = {tot}. Substitute c = {n} − a: {ad - chd}a + {chd * n} = {tot} → a = {N(a)}, c = {N(c)}.")}"""
    if 6 in nums:
        s1, s2, h1, h2, H = P["lap"]
        Q[6] = f"""<p><b>Use the information given to answer Questions {nums.index(6) + 1} and {nums.index(6) + 2}.</b></p>
        <p>A company manufactures {s1}-inch laptops and {s2}-inch laptops. It takes {h1} hours to manufacture a {s1}-inch
        laptop and {h2} hours to manufacture a {s2}-inch laptop. The company has {H} hours of manufacturing time available.</p>
        <p>Write a linear inequality to model this scenario. Be sure to define your variables.</p><div class="work"></div>
        {R.blank("Inequality:", f"{h1}{x} + {h2}{y} ≤ {H}",
                 f"x = number of {s1}-inch laptops, y = number of {s2}-inch laptops. Hours used must be at most {H}.")}"""
    if 7 in nums:
        s1, s2, h1, h2, H = P["lap"]
        xi, yi = A[7]
        Q[7] = f"""<p>Graph the inequality that represents this scenario.</p>{laptops(P, key)}
        {R.ans(f"Solid line through (0, {N(yi)}) and ({N(xi)}, 0); shade below it, in Quadrant I only",
               f"Intercepts: x = {H} ÷ {h1} = {N(xi)}, y = {H} ÷ {h2} = {N(yi)}. ≤ → solid line, shade toward (0, 0). Laptops can't be negative.")}"""
    if 8 in nums:
        a, c, k, c2 = P["ineq"]
        cx, cy = A[8]
        Q[8] = f"""<p>Graph the solution set to this system of linear inequalities.</p>
        <p>{sysm(f"{N(a)}{x} + {y} ≥ {c}", f"{x} − {k}{y} &gt; {c2}")}</p>
        {g88(q8_lines(P) if key else [], poly=q8_poly(P) if key else None)}
        {R.ans(f"Solid y = {lin(-a, c, 'x')}, shade above; dashed y = (1/{k})x − {N(c2 / k)}, shade below; answer = the overlap",
               f"{a}x + y ≥ {c} → y ≥ {lin(-a, c, 'x')}. x − {k}y > {c2} → y < (1/{k})x − {N(c2 / k)} (dividing by −{k} flips the sign). "
               f"Lines cross at ({N(cx)}, {N(cy)}).")}"""
    if 9 in nums:
        (fm, fb, fx), (gm, gb, gx) = P["f9"], P["g9"]
        Q[9] = f"""<p>Write a system of equations in slope-intercept form that represents lines {i("f")} and {i("g")}.</p>
        {tables(P)}<div class="work"></div>
        {R.blank("System:", sysm(f"{y} = {lin(fm, fb)}", f"{y} = {lin(gm, gb)}") if key else "",
                 f"f: slope = change in y ÷ change in x = {N(fm * (fx[1] - fx[0]))} ÷ {N(fx[1] - fx[0])} = {N(fm)}; b = y − mx = {N(fb)}. "
                 f"g: slope = {N(gm * (gx[1] - gx[0]))} ÷ {N(gx[1] - gx[0])} = {N(gm)}; y-intercept (0, {N(gb)}).")}"""
    if 10 in nums:
        S, c, p = P["shirt"]
        Q[10] = f"""<p>As a fundraiser, a high school debate club plans to sell T-shirts that feature the school logo. The
        company producing the T-shirts will charge the club ${S} for the design and set-up costs, plus ${c} per T-shirt.
        The club members have decided to sell the T-shirts for ${p} each. How many shirts does the debate club need to
        sell to break even?</p><div class="work"></div>
        {R.blank("Answer:", f"{N(A[10])} shirts", f"Cost = {S} + {c}x, income = {p}x. Break even: {p}x = {S} + {c}x → {p - c}x = {S} → x = {N(A[10])}.")}"""
    if 11 in nums:
        m1, b1, m2, b2 = P["q11"]
        sx, sy = A[11]
        Q[11] = f"""<p>What is the value of {y} in the solution to the system of equations shown?</p>
        <p>{sysm(f"{y} = {lin(m1, b1)}", f"{y} = {lin(m2, b2)}")}</p><div class="work"></div>
        {R.blank(y + " =", N(sy), f"{lin(m1, b1, 'x')} = {lin(m2, b2, 'x')} → {N(m1 - m2)}x = {N(b2 - b1)} → x = {N(sx)}. "
                 f"y = {m1}({N(sx)}) {term(b1, '')} = {N(sy)}.")}"""
    return [Q[n] for n in nums]


def extras():  # review only
    i = lambda s: f"<i>{s}</i>"
    x, y = i("x"), i("y")
    return [
        f"""<p>Solve the system by elimination.</p><p>{sysm(f"3{x} + 2{y} = 16", f"5{x} − 2{y} = 0")}</p>
        <div class="work"></div>{R.blank("Solution:", "(2, 5)", "Add: 8x = 16 → x = 2. 3(2) + 2y = 16 → y = 5.")}""",
        f"""<p>Which ordered pair is a solution to the system?</p><p>{sysm(f"{y} ≤ {x} + 2", f"{y} &gt; −2{x} + 1")}</p>
        {R.mc(["(0, 0)", "(−1, 4)", "(2, 3)", "(1, −2)"], "C")}
        {R.ans("", "(2, 3): 3 ≤ 4 ✓ and 3 > −3 ✓. (0, 0) fails 0 > 1; (−1, 4) fails 4 ≤ 1; (1, −2) fails −2 > −1.")}""",
        f"""<p>How many solutions does the system have?</p><p>{sysm(f"{y} = 3{x} + 4", f"6{x} − 2{y} = 8")}</p>
        {R.mc(["Exactly one", "No solution", "Infinitely many", "Exactly two"], "G", "FGHJ")}
        {R.ans("", "6x − 2y = 8 → y = 3x − 4. Same slope, different y-intercepts → parallel lines → no solution.")}""",
        f"""<p>Maria has 22 coins, all dimes and quarters. The coins are worth $3.70. How many of each coin does she
        have?</p><div class="work"></div>
        {R.blank("Answer:", "12 dimes and 10 quarters", "d + q = 22 and 0.10d + 0.25q = 3.70 → 2.2 + 0.15q = 3.7 → q = 10, d = 12.")}""",
    ]


# ---------------------------------------------------------------- IEP (modified) items
def iep_items(P, nums):
    i = lambda s: f"<i>{s}</i>"
    x, y = i("x"), i("y")
    B, c1, tip, key, A = R.B, R.c1, R.tip, R.KEY, solve(P)
    Q = {}
    if 1 in nums:
        ch, letter = q1_choices(P, iep=True)
        Q[1] = f"""<p>Company A: ${P["fA"]} one-time fee + ${P["rA"]} per month. Company B: ${P["fB"]} one-time fee +
        ${P["rB"]} per month. {x} = months, {y} = total cost. Which system matches?</p>
        {tip(f"Total cost = <b>fee</b> + <b>rate</b>·{x}. The fee is the number <b>alone</b>; the rate goes with {x}.")}
        <p>Step 1: Company A: {y} = {B(P["fA"])} + {B(P["rA"])}{x} &nbsp;&nbsp; Step 2: Company B: {y} = {B(P["fB"])} + {B(P["rB"])}{x}</p>
        {R.mc(ch, letter, "ABC")}"""
    if 2 in nums:
        p, q, c = P["line2"]
        ch, r = q2_choices(P, iep=True)
        pts = [tuple(int(v) for v in s.replace("−", "-").strip("()").split(", ")) for s in ch]
        Q[2] = f"""<p>The graph of {c} = {p}{x} + {q}{y} is shown. Which point is in the solution set of {c} ≥ {p}{x} + {q}{y}?</p>
        {tip(f"Plug each point into {p}x + {q}y. It works if the answer is <b>{c} or less</b>.")}
        {g88([((0, c / q), (c / p, 0), "#000", False, "")])}
        <p>{" &nbsp; ".join(f"({N(a)}, {N(b)}): {p}({N(a)}) + {q}({N(b)}) = {B(N(p * a + q * b))}" for a, b in pts)}</p>
        {R.mc(ch, "ABC"[r], "ABC")}"""
    if 3 in nums:
        e1, e2 = q3_eqs(P)
        sx, sy = A[3]
        Q[3] = f"""<p>Graph the system and find the solution: {sysm(e1, e2)}</p>
        {tip("Solve each equation for y, then graph. The solution is where the lines <b>cross</b>.")}
        <p>Step 1: {e1} → {y} = −{x} + {B(N(P["s3"]))} &nbsp; Step 2: {e2} → {y} = {B(N(P["m3"]))}{x} {term(P["d3"], "")}</p>
        {g88(q3_lines(P) if key else [], [(sx, sy, f"({N(sx)}, {N(sy)})")] if key else [])}
        <p>Step 3: Solution = ({B(N(sx))}, {B(N(sy))})</p>"""
    if 4 in nums:
        sx, sy = A[4]
        Q[4] = f"""<p>The graph shows the average attendance for two schools. Where do the lines cross, and what does it mean?</p>
        {tip("Find where the two lines meet. Read the <b>x</b> (years) and the <b>y</b> (attendance).")}
        {attendance(P)}
        <p>Step 1: The lines cross at about ({B(N(sx))}, {B(N(sy))}).</p>
        <p>Step 2: After {B(N(sx))} years, both schools have about {B(N(sy))} students.</p>"""
    if 5 in nums:
        ad, chd, n, tot = P["zoo"]
        a, c = A[5]
        Q[5] = f"""<p>Zoo tickets: adults ${ad}, children ${chd}. A group of {n} people paid ${tot}. How many adults and children?</p>
        {tip("Write two equations: one for <b>people</b>, one for <b>money</b>.")}
        <p>Step 1: {i("a")} + {i("c")} = {B(n)} &nbsp; Step 2: {ad}{i("a")} + {chd}{i("c")} = {B(tot)}</p>
        <p>Step 3: Put {i("c")} = {n} − {i("a")} in: {ad}{i("a")} + {chd}({n} − {i("a")}) = {tot} → {ad - chd}{i("a")} + {B(chd * n)} = {tot}</p>
        <p>Step 4: {i("a")} = {B(N(a))} adults, {i("c")} = {B(N(c))} children</p>"""
    if 6 in nums:
        s1, s2, h1, h2, H = P["lap"]
        Q[6] = f"""<p>A company makes {s1}-inch laptops ({h1} hours each) and {s2}-inch laptops ({h2} hours each). It has
        <b>{H} hours</b>. Write an inequality.</p>
        {tip(f"<b>At most</b> {H} hours means <b>≤ {H}</b>.")}
        <p>Step 1: {x} = number of {B(f"{s1}-inch")} laptops, {y} = number of {B(f"{s2}-inch")} laptops</p>
        <p>Step 2: {B(h1)}{x} + {B(h2)}{y} {B("≤")} {H}</p>"""
    if 7 in nums:
        s1, s2, h1, h2, H = P["lap"]
        xi, yi = A[7]
        Q[7] = f"""<p>Graph {h1}{x} + {h2}{y} ≤ {H}.</p>
        {tip("Find the two intercepts, draw a <b>solid</b> line (≤), and shade toward (0, 0).")}
        <p>Step 1: {x}-intercept: {H} ÷ {h1} = {B(N(xi))} &nbsp; Step 2: {y}-intercept: {H} ÷ {h2} = {B(N(yi))}</p>
        {laptops(P, key, iep=True)}
        <p>Step 3: Shade {c1("above", "below", "below")} the line.</p>"""
    if 8 in nums:
        a, c, k, c2 = P["ineq"]
        Q[8] = f"""<p>Graph the solution set: {sysm(f"{N(a)}{x} + {y} ≥ {c}", f"{x} − {k}{y} &gt; {c2}")}</p>
        {tip("≥ or ≤ → <b>solid</b> line. &gt; or &lt; → <b>dashed</b> line. The answer is where the shadings <b>overlap</b>.")}
        <p>Step 1: {y} ≥ −{N(a)}{x} + {B(c)} &nbsp; line: {c1("solid", "dashed", "solid")} &nbsp; shade {c1("above", "below", "above")}</p>
        <p>Step 2: {y} &lt; {R.fr(1, k)}{x} − {B(N(c2 / k))} &nbsp; line: {c1("solid", "dashed", "dashed")} &nbsp; shade {c1("above", "below", "below")}</p>
        {g88(q8_lines(P) if key else [], poly=q8_poly(P) if key else None)}"""
    if 9 in nums:
        (fm, fb, fx), (gm, gb, gx) = P["f9"], P["g9"]
        Q[9] = f"""<p>Write a system in slope-intercept form for lines {i("f")} and {i("g")}.</p>
        {tip("slope = change in y ÷ change in x. The y-intercept is y when x = 0.")}
        {tables(P)}
        <p>Step 1: {i("f")}: slope = {N(fm * (fx[1] - fx[0]))} ÷ {N(fx[1] - fx[0])} = {B(N(fm))}; {i("b")} = {B(N(fb))}</p>
        <p>Step 2: {i("g")}: slope = {B(N(gm))}; {y}-intercept = {B(N(gb))}</p>
        <p>Step 3: {y} = {B(N(fm))}{x} + {B(N(fb))} and {y} = {B(N(gm))}{x} + {B(N(gb))}</p>"""
    if 10 in nums:
        S, c, p = P["shirt"]
        Q[10] = f"""<p>The debate club pays ${S} set-up plus ${c} per T-shirt and sells each shirt for ${p}. How many shirts to break even?</p>
        {tip("<b>Break even</b>: money in = money out.")}
        <p>Step 1: {p}{x} = {S} + {B(c)}{x} &nbsp; Step 2: {B(p - c)}{x} = {S} &nbsp; Step 3: {x} = {B(N(A[10]))} shirts</p>"""
    if 11 in nums:
        m1, b1, m2, b2 = P["q11"]
        sx, sy = A[11]
        Q[11] = f"""<p>Find the value of {y}: {sysm(f"{y} = {lin(m1, b1)}", f"{y} = {lin(m2, b2)}")}</p>
        {tip("Both equal y, so set them equal. Find x first, then y.")}
        <p>Step 1: {lin(m1, b1)} = {lin(m2, b2)} → {N(m1 - m2)}{x} = {B(N(b2 - b1))} → {x} = {B(N(sx))}</p>
        <p>Step 2: {y} = {m1}({B(N(sx))}) {term(b1, "")} = {B(N(sy))}</p>"""
    return [Q[n] for n in nums]


def iep_extras():
    i = lambda s: f"<i>{s}</i>"
    x, y = i("x"), i("y")
    B, c1, tip = R.B, R.c1, R.tip
    return [
        f"""<p>Solve by elimination: {sysm(f"3{x} + 2{y} = 16", f"5{x} − 2{y} = 0")}</p>
        {tip("+2y and −2y cancel when you <b>add</b> the equations.")}
        <p>Step 1: Add: {B("8")}{x} = 16 → {x} = {B("2")} &nbsp; Step 2: 3(2) + 2{y} = 16 → {y} = {B("5")}</p>""",
        f"""<p>Which point is a solution to {sysm(f"{y} ≤ {x} + 2", f"{y} &gt; −2{x} + 1")}?</p>
        {tip("The point must work in <b>both</b> inequalities.")}
        <p>(2, 3): 3 ≤ 4? {c1("yes", "no", "yes")} &nbsp; 3 &gt; −3? {c1("yes", "no", "yes")}</p>
        {R.mc(["(0, 0)", "(2, 3)", "(1, −2)"], "B", "ABC")}""",
        f"""<p>How many solutions does {sysm(f"{y} = 3{x} + 4", f"6{x} − 2{y} = 8")} have?</p>
        {tip("Same slope + different y-intercept → parallel → <b>no solution</b>.")}
        <p>Step 1: 6{x} − 2{y} = 8 → {y} = {B("3")}{x} − {B("4")}</p>
        {R.mc(["Exactly one", "No solution", "Infinitely many"], "B", "ABC")}""",
        f"""<p>22 coins, all dimes and quarters, worth $3.70. How many of each?</p>
        {tip("Dime = 0.10, quarter = 0.25.")}
        <p>Step 1: {i("d")} + {i("q")} = {B("22")} &nbsp; Step 2: 0.10{i("d")} + 0.25{i("q")} = {B("3.70")}</p>
        <p>Step 3: 0.10(22 − {i("q")}) + 0.25{i("q")} = 3.70 → 0.15{i("q")} = {B("1.50")} → {i("q")} = {B("10")}, {i("d")} = {B("12")}</p>""",
    ]


CSS_X = """.sys { display: inline-flex; flex-direction: column; border-left: 2px solid currentColor; border-radius: 6px 0 0 6px;
padding: 0 6px; vertical-align: middle; line-height: 1.3; } .mc .sys { margin-left: 2px; }"""
REF504 = """<div class="ref"><p><b>Reference box</b></p>
<p>Slope-intercept form: <b>y = mx + b</b> &nbsp;·&nbsp; Slope: <b>m = (y₂ − y₁) ÷ (x₂ − x₁)</b></p>
<p><b>Solution of a system</b> = where the lines cross (works in both equations).</p>
<p><b>Substitution</b>: put one equation into the other. &nbsp; <b>Elimination</b>: add or subtract to cancel a variable.</p>
<p>≤ or ≥ → <b>solid</b> line. &nbsp; &lt; or &gt; → <b>dashed</b> line. &nbsp; Multiply or divide by a negative → <b>flip</b> the sign.</p>
<p>Same slope, different y-intercept → <b>no solution</b>. Same line → <b>infinitely many</b>.</p></div>"""
KEYWORDS = ["which system of equations", "solution set", "Determine the solution", "Estimate the solution", "explain",
            "How many adults and children", "define your variables", "Graph the inequality", "slope-intercept form",
            "break even", "value of", "elimination", "How many solutions", "How many of each"]

KINDS = {  # set -> (file prefix, folder, title, subtitle, part label)
    "review": ("T2-Review-Test", ROOT / "Module 3 topic 2" / "REVIEW", "Topic 2 Review Test",
               "Module 3, Topic 2: Systems of Equations and Inequalities · Tuesday, Jan 12", "Part 1 · Practice the test format"),
    "A": ("M3T2-Test-A", ROOT / "assessment" / "M3 TOPIC 2", "Topic 2 Test · Part A",
          "Module 3, Topic 2: Systems of Equations (Lessons 1–3) · Thursday, Dec 10", ""),
    "B": ("M3T2-Test-B", ROOT / "assessment" / "M3 TOPIC 2", "Topic 2 Test · Part B",
          "Module 3, Topic 2: Linear Inequalities and Systems of Inequalities (Lessons 4–5) · Wednesday, Jan 13", ""),
}


def build(which, key, v504=False, iep=False):
    R.KEY = key
    R.KEYWORDS = KEYWORDS
    v504 = v504 or iep
    P, review = SETS[which], which == "review"
    nums = list(range(1, 12)) if review else PART[which]
    qs = iep_items(P, nums) if iep else items(P, nums)
    if review:
        qs += iep_extras() if iep else extras()
    if v504 and not iep:
        qs = [R.bold_keys(q) for q in qs]
    prefix, out, title, sub, part = KINDS[which]
    label = " · IEP" if iep else " · Section 504" if v504 else ""
    dirs = (('<b>Directions:</b> This review has the same kinds of questions as the Topic 2 test. ' if review else
             '<b>Directions:</b> ') + 'Read each question carefully. '
            + ('Use the steps and tips. Fill in each blank. For multiple choice, choose <b>one</b> answer.' if iep else
               'Show your work. Graph neatly and label solutions.')
            + (' Finish Part 1 first; Part 2 is extra practice.' if review else '')
            + (' <br>One question is on each page. Take your time. You may use a calculator and the reference box. Ask your '
               'teacher if you need a break or a question read aloud.' if v504 else ""))
    body = (f'<header><h1>{title}{label}{" · ANSWER KEY" if key else ""}</h1><p class="sub">Algebra I · {sub}</p>'
            + ("" if key else '<p class="sub">Name ______________________________ &nbsp; Period _____ &nbsp; Date __________</p>')
            + f'</header><p class="dir">{dirs}</p>' + (REF504 if v504 else "")
            + (f'<div class="part"{" style=break-before:page" if v504 else ""}>{part} (Questions 1–11)</div>' if review else ""))
    for n, q in enumerate(qs, 1):
        if review and n == 12:
            body += '<div class="part" style="break-before:page">Part 2 · Extra practice (Questions 12–15)</div>'
        first = n in (1, 12) if review else (n == 1 and not v504)
        body += (f'<div class="q"{" style=break-before:auto" if v504 and first else ""}>'
                 f'<div class="n">{n}.</div><div>{q}</div></div>')
    name = prefix + ("-IEP" if iep else "-504" if v504 else "") + ("-ANSWER-KEY" if key else "")
    src = out / f"{name}.html"
    src.write_text(f"<!doctype html><meta charset='utf-8'><title>{name}</title>"
                   f"<style>{R.CSS}{CSS_X}{R.CSS504 if v504 else ''}</style>{body}", encoding="utf-8")
    pdf = out / f"{name}.pdf"
    subprocess.run([R.EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", src.as_uri()],
                   check=True, capture_output=True)
    src.unlink()
    if review and not key:  # student copies of the review open with the review password (keys: lock_keys.py)
        import fitz
        d = fitz.open(pdf)
        tmp = pdf.with_suffix(".tmp.pdf")
        d.save(tmp, encryption=fitz.PDF_ENCRYPT_AES_256, user_pw=PW, owner_pw=PW)
        d.close()
        tmp.replace(pdf)
    print(pdf)


PW = os.environ.get("PAGE_PW", "")


# ---------------------------------------------------------------- online self-check (review numbers)
def online_items():
    import make_m3t1_lessons as L
    bq = L.bq
    return [
        bq("Company A charges a one-time fee of $15 and $8 per month. Company B charges a one-time fee of $25 and $4 per month. "
           "If [[x]] is the number of months and [[y]] is the total cost, which system represents this situation?",
           ["[[y = 25 + 4x]] and [[y = 15 + 8x]]", "[[y = 4x + 15]] and [[y = 8x + 25]]", "[[y = 15x + 8]] and [[y = 25x + 4]]",
            "[[y = 25 + 8x]] and [[y = 15 + 4x]]"],
           "Total = one-time fee + (rate)(months). A: [[y = 15 + 8x]]. B: [[y = 25 + 4x]].",
           "total cost = one-time fee + rate · [[x]]", ["The fee is the number alone.", "The monthly rate goes with [[x]].",
                                                       "A: [[15 + 8x]]; B: [[25 + 4x]]."]),
        bq("The graph of [[12 = 3x + 2y]] is shown. Which ordered pair is in the solution set of [[12 ≥ 3x + 2y]]?"
           + g88([((0, 6), (4, 0), "#000", False, "")]),
           ["[[(4, 0)]]", "[[(0, 7)]]", "[[(−1, 8)]]", "[[(3, 4)]]"],
           "[[3(4) + 2(0) = 12]] and [[12 ≥ 12]] is true. The others give 14, 13 and 17.",
           "plug the point into [[3x + 2y]]; it works if the result is 12 or less", ["Try each point in [[3x + 2y]].",
                                                                                     "[[(4, 0)]]: [[12 + 0 = 12]].", "[[12 ≥ 12]] ✓."]),
        bq("What is the solution of the system [[6x = 18 − 6y]] and [[10x − 5y = 15]]?",
           ["[[(2, 1)]]", "[[(1, 2)]]", "[[(3, 0)]]", "[[(0, −3)]]"],
           "[[y = −x + 3]] and [[y = 2x − 3]]: [[−x + 3 = 2x − 3]] → [[x = 2]], [[y = 1]]. The lines cross at [[(2, 1)]].",
           "solve each for [[y]], then find where the lines cross", ["[[6x = 18 − 6y]] → [[y = −x + 3]].",
                                                                    "[[10x − 5y = 15]] → [[y = 2x − 3]].", "They cross at [[(2, 1)]]."]),
        bq("The graph shows the average attendance for two schools. Which is the best estimate of the solution, and what does it mean?"
           + attendance(SETS["review"]),
           ["[[(10, 1000)]]: after about 10 years both schools average about 1,000 students",
            "[[(1000, 10)]]: after 1,000 years both schools have 10 students",
            "[[(0, 900)]]: both schools start with 900 students", "[[(10, 1000)]]: after 10 years the schools have 1,000 students in all"],
           "The lines cross near [[x = 10]] years, [[y = 1000]] students: that is when the two averages are equal.",
           "the solution is where the lines cross: [[x]] is years, [[y]] is attendance", ["Find where the lines cross.",
                                                                                          "Read [[x]] (years), then [[y]] (students)."]),
        bq("Zoo admission is $12 for adults and $7 for children. A group of 31 people paid $277. How many adults and children went?",
           ["12 adults, 19 children", "19 adults, 12 children", "15 adults, 16 children", "10 adults, 21 children"],
           "[[a + c = 31]], [[12a + 7c = 277]]. [[c = 31 − a]]: [[5a + 217 = 277]] → [[a = 12]], [[c = 19]].",
           "one equation for people, one for money", ["[[a + c = 31]] and [[12a + 7c = 277]].", "[[12a + 7(31 − a) = 277]] → [[5a = 60]].",
                                                      "[[a = 12]], [[c = 19]]."]),
        bq("A company makes 14-inch laptops (4 hours each) and 16-inch laptops (6 hours each) and has 360 hours. With [[x]] 14-inch and "
           "[[y]] 16-inch laptops, which inequality models this?",
           ["[[4x + 6y ≤ 360]]", "[[4x + 6y ≥ 360]]", "[[6x + 4y ≤ 360]]", "[[14x + 16y ≤ 360]]"],
           "Hours used: 4 per 14-inch and 6 per 16-inch, at most 360: [[4x + 6y ≤ 360]].",
           "at most → [[≤]]; each variable is multiplied by its hours", ["[[x]] goes with 4 hours, [[y]] with 6.", "At most 360 → [[≤ 360]]."]),
        bq("Which describes the graph of [[4x + 6y ≤ 360]] for this situation?",
           ["Solid line through [[(0, 60)]] and [[(90, 0)]], shaded below, Quadrant I only",
            "Dashed line through [[(0, 60)]] and [[(90, 0)]], shaded below, Quadrant I only",
            "Solid line through [[(0, 90)]] and [[(60, 0)]], shaded below, Quadrant I only",
            "Solid line through [[(0, 60)]] and [[(90, 0)]], shaded above, Quadrant I only"],
           "Intercepts: [[360 ÷ 4 = 90]], [[360 ÷ 6 = 60]]. [[≤]] → solid, shade toward [[(0, 0)]].",
           "[[≤]] → solid line; shade the side with [[(0, 0)]] if it works", ["[[x]]-intercept: [[360 ÷ 4 = 90]].",
                                                                             "[[y]]-intercept: [[360 ÷ 6 = 60]].", "Solid, shade below."]),
        bq("Which point is in the solution set of [[2x + y ≥ 7]] and [[x − 2y > 6]]?",
           ["[[(8, −5)]]", "[[(4, −1)]]", "[[(0, 0)]]", "[[(2, 5)]]"],
           "[[(8, −5)]]: [[16 − 5 = 11 ≥ 7]] ✓ and [[8 + 10 = 18 > 6]] ✓. [[(4, −1)]] is on the dashed line, so it does not count.",
           "a solution must make BOTH inequalities true; points on a dashed line do not count",
           ["Test the point in [[2x + y ≥ 7]].", "Test it in [[x − 2y > 6]].", "It must pass both."]),
        bq("Line f goes through [[(−4, −4.5)]], [[(−2, −1)]], [[(2, 6)]]. Line g goes through [[(−2, 11)]], [[(0, 3)]], [[(3, −9)]]. "
           "Which system represents lines f and g?",
           ["[[y = 1.75x + 2.5]] and [[y = −4x + 3]]", "[[y = 2.5x + 1.75]] and [[y = 3x − 4]]",
            "[[y = 1.75x − 2.5]] and [[y = −4x + 3]]", "[[y = 3.5x + 2.5]] and [[y = −4x − 3]]"],
           "f: slope [[3.5 ÷ 2 = 1.75]], [[6 = 1.75(2) + b]] → [[b = 2.5]]. g: slope [[−8 ÷ 2 = −4]], [[b = 3]].",
           "slope = change in [[y]] ÷ change in [[x]]; [[b]] = [[y]] when [[x = 0]]", ["f: slope 1.75, [[b = 2.5]].", "g: slope −4, [[b = 3]]."]),
        bq("A debate club pays $360 for set-up plus $9 per T-shirt, and sells each shirt for $15. How many shirts must it sell to break even?",
           ["[[60]]", "[[40]]", "[[24]]", "[[15]]"],
           "[[15x = 360 + 9x]] → [[6x = 360]] → [[x = 60]].", "break even: income = cost",
           ["Income [[15x]], cost [[360 + 9x]].", "[[6x = 360]].", "[[x = 60]]."]),
        bq("What is the value of [[y]] in the solution of [[y = 4x + 1]] and [[y = −x − 9]]?",
           ["[[−7]]", "[[−2]]", "[[9]]", "[[−11]]"],
           "[[4x + 1 = −x − 9]] → [[5x = −10]] → [[x = −2]]. [[y = 4(−2) + 1 = −7]]. −2 is the [[x]]-value.",
           "both equal [[y]]: set them equal, find [[x]], then [[y]]", ["[[4x + 1 = −x − 9]].", "[[x = −2]].", "[[y = −7]]."]),
        bq("Solve by elimination: [[3x + 2y = 16]] and [[5x − 2y = 0]].", ["[[(2, 5)]]", "[[(5, 2)]]", "[[(2, −5)]]", "[[(8, 16)]]"],
           "Add: [[8x = 16]] → [[x = 2]]. [[3(2) + 2y = 16]] → [[y = 5]].", "add the equations so [[y]] cancels",
           ["Add: [[8x = 16]].", "[[x = 2]].", "[[y = 5]]."]),
        bq("Which ordered pair is a solution to [[y ≤ x + 2]] and [[y > −2x + 1]]?", ["[[(2, 3)]]", "[[(0, 0)]]", "[[(−1, 4)]]", "[[(1, −2)]]"],
           "[[(2, 3)]]: [[3 ≤ 4]] ✓ and [[3 > −3]] ✓.", "the point must make both inequalities true",
           ["Test [[y ≤ x + 2]].", "Test [[y > −2x + 1]].", "Only [[(2, 3)]] passes both."]),
        bq("How many solutions does the system [[y = 3x + 4]] and [[6x − 2y = 8]] have?",
           ["No solution", "Exactly one", "Infinitely many", "Exactly two"],
           "[[6x − 2y = 8]] → [[y = 3x − 4]]. Same slope, different [[y]]-intercepts → parallel → no solution.",
           "same slope + different intercept → no solution", ["Rewrite: [[y = 3x − 4]].", "Slopes 3 and 3; intercepts 4 and −4.", "Parallel."]),
        bq("Maria has 22 coins, all dimes and quarters, worth $3.70. How many of each?",
           ["12 dimes, 10 quarters", "10 dimes, 12 quarters", "15 dimes, 7 quarters", "11 dimes, 11 quarters"],
           "[[d + q = 22]], [[0.10d + 0.25q = 3.70]] → [[2.2 + 0.15q = 3.7]] → [[q = 10]], [[d = 12]].",
           "one equation for coins, one for value", ["[[d + q = 22]].", "[[0.10(22 − q) + 0.25q = 3.70]].", "[[q = 10]], [[d = 12]]."]),
    ]


LOCK = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>body{{font-family:system-ui,sans-serif;background:#f4f6fb;color:#111;display:grid;place-items:center;min-height:100vh;margin:0}}
form{{background:#fff;padding:28px 32px;border-radius:12px;box-shadow:0 2px 12px #0002;max-width:340px;width:calc(100% - 32px)}}
input,button{{font-size:17px;padding:9px 12px;width:100%;box-sizing:border-box;margin-top:10px;border-radius:8px;border:1px solid #999}}
button{{background:#2f6fdd;color:#fff;border:0;cursor:pointer}}#e{{color:#c8102e;min-height:1.2em}}
@media (prefers-color-scheme:dark){{body{{background:#14171d;color:#eee}}form{{background:#1f232b}}}}</style></head><body>
<form id="f"><h2 style="margin:0">🔒 {title}</h2><p>Enter the password from your teacher.</p>
<input id="p" type="password" autocomplete="off" autofocus aria-label="Password"><button>Open</button><p id="e"></p></form>
<script>
const D={data};
const b=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function open_(pw){{
  const k=await crypto.subtle.importKey("raw",new TextEncoder().encode(pw),"PBKDF2",false,["deriveKey"]);
  const key=await crypto.subtle.deriveKey({{name:"PBKDF2",salt:b(D.s),iterations:D.i,hash:"SHA-256"}},k,{{name:"AES-GCM",length:256}},false,["decrypt"]);
  const t=new TextDecoder().decode(await crypto.subtle.decrypt({{name:"AES-GCM",iv:b(D.v)}},key,b(D.c)));
  try{{sessionStorage.setItem("pw:"+location.pathname,pw)}}catch(e){{}}
  document.open();document.write(t);document.close();
}}
document.getElementById("f").onsubmit=e=>{{e.preventDefault();open_(document.getElementById("p").value).catch(()=>{{document.getElementById("e").textContent="Wrong password. Try again."}})}};
try{{const s=sessionStorage.getItem("pw:"+location.pathname);if(s)open_(s).catch(()=>{{}})}}catch(e){{}}
</script></body></html>"""


def lock_page(path, pw, title):
    """Replace an HTML page with a password screen + AES-256-GCM ciphertext (PBKDF2-SHA256); the browser decrypts it."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    it, salt, iv = 250_000, os.urandom(16), os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, it, 32)
    ct = AESGCM(key).encrypt(iv, path.read_bytes(), None)
    e = lambda v: base64.b64encode(v).decode()
    path.write_text(LOCK.format(title=title, data=json.dumps({"s": e(salt), "v": e(iv), "c": e(ct), "i": it})), encoding="utf-8")


def unlock_check(path, pw):  # decrypt the way the browser does; proves the page opens with pw
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    s = path.read_text(encoding="utf-8")
    d = json.loads(s.split("const D=", 1)[1].split(";\n", 1)[0])
    b = base64.b64decode
    key = hashlib.pbkdf2_hmac("sha256", pw.encode(), b(d["s"]), d["i"], 32)
    return AESGCM(key).decrypt(b(d["v"]), b(d["c"]), None).decode()


def online(pw):
    import make_m3t1_lessons as L
    import make_m3t1_bell_1119 as BB
    tag = "m3t2rt"
    L.ACC[tag] = {"ref": [L.plain(r) for r in [
        "Solution of a system = where the lines cross; it makes both equations true.",
        "Substitution: replace one variable. Elimination: add the equations so one variable cancels.",
        "[[≤]] or [[≥]]: solid line. [[<]] or [[>]]: dashed line. Divide by a negative → flip the sign.",
        "Same slope, different [[y]]-intercept → no solution."]]}
    L.OUT = ROOT / "Module 3 topic 2"
    name = "m3t2-review-test.html"
    qs = online_items()
    assert all(len(set(q["choices"])) == 4 for q in qs)
    BB.exit_pages(tag, qs, name, "Topic 2 Review Test · Online", "Algebra I · Module 3 · Topic 2 · Review Test · Tue Jan 12",
                  "Topic 2 Review Test: Online Self-Check",
                  "Work each question on paper first, then pick your answer. You see right away if it is correct and how to solve it.",
                  "homework")
    for path in (L.OUT / name, L.FOLDER["504"] / "m3t2-review-test-504.html", L.FOLDER["IEP"] / "m3t2-review-test-IEP.html"):
        lock_page(path, pw, "Topic 2 Review Test")
        assert "Topic 2 Review Test" in unlock_check(path, pw)
        print(path, "locked")


def lock_pdf(pdf, pw):
    import fitz
    d = fitz.open(pdf)
    if d.needs_pass:
        return
    tmp = pdf.with_suffix(".tmp.pdf")
    d.save(tmp, encryption=fitz.PDF_ENCRYPT_AES_256, user_pw=pw, owner_pw=pw)
    d.close()
    tmp.replace(pdf)


OLD_REVIEWS = [  # (folder, online page prefix, PDF folder, PDF prefix, title) built by make_m3t2_review.py / make_semester_review.py
    (ROOT / "Module 3 topic 2", "m3t2-review", ROOT / "Module 3 topic 2" / "REVIEW", "T2-Review", "Topic 2 Review"),
    (ROOT / "Semester Exam Review", "semester-exam-review", ROOT / "Semester Exam Review", "Semester-Review", "Semester Exam Review"),
]


def lock_old_review(pw):
    """The In Class / At Home reviews get the same password. Re-run after rebuilding them (already-locked files are skipped)."""
    for folder, page, pdfdir, pdf, title in OLD_REVIEWS:
        sets = [("in-class", "In-Class"), ("at-home", "At-Home")]
        if page == "semester-exam-review":
            sets += [("extra-1", "Extra-Practice-1"), ("extra-2", "Extra-Practice-2")]
        for s, _ in sets:
            for path in (folder / f"{page}-{s}.html", ROOT / "IEP" / f"{page}-{s}-IEP.html",
                         ROOT / "Section 504" / f"{page}-{s}-504.html"):
                if "const D=" not in path.read_text(encoding="utf-8"):
                    lock_page(path, pw, title)
                assert "<html" in unlock_check(path, pw).lower()
        for _, s in sets:
            for v in ("", "-504", "-IEP"):
                lock_pdf(pdfdir / f"{pdf}-{s}{v}.pdf", pw)
        print(title, "locked")


def check():
    r, a, b = solve(SETS["review"]), solve(SETS["A"]), solve(SETS["B"])
    assert r[3] == (2, 1) and r[4] == (10, 1000) and r[5] == (12, 19) and r[10] == 60 and r[11] == (-2, -7)
    assert r[2] == 2 and r[7] == (90, 60) and r[8] == (4, -1)
    assert a[3] == (2, -1) and a[4] == (15, 1100) and a[5] == (12, 13) and a[10] == 80 and a[11] == (-2, -1)
    assert b[2] == 3 and b[7] == (80, 50) and b[8] == (2, -1)
    for P, A in ((SETS["review"], r), (SETS["A"], a)):  # graphed answers fit their grids; tables are on their lines
        assert all(-8 < v < 8 for v in A[3]) and 600 <= A[4][1] <= 1400 and A[4][0] <= 18
        assert sum(1 for v in [A[5][0], A[5][1]] if v != int(v)) == 0
        k, s, m, d, t = P["k3"], P["s3"], P["m3"], P["d3"], P["t3"]
        x, y = A[3]
        assert k * x == k * s - k * y and t * m * x - t * y == -t * d
    for P in (SETS["review"], SETS["B"]):
        p, q, c = P["line2"]
        assert sum(p * x + q * y <= c for x, y in P["pts2"]) == 1
        A_, C, k, C2 = P["ineq"]
        assert all(A_ * x + y >= C - 1e-9 and x - k * y >= C2 - 1e-9 for x, y in q8_poly(P))
    assert q1_choices(SETS["review"])[1] == "B" and q1_choices(SETS["A"])[1] == "C"


if __name__ == "__main__":
    check()
    pw = os.environ.get("PAGE_PW")
    if not pw:
        sys.exit("set PAGE_PW first: the online review page is published only password-locked")
    for which in ("review", "A", "B"):
        build(which, False)
        build(which, True)
        build(which, False, v504=True)  # graded with the general key: same items and letters
        build(which, False, iep=True)
        build(which, True, iep=True)
    online(pw)
    lock_old_review(pw)
