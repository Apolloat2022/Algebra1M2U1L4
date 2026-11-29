"""Module 3 Topic 2 lesson slides with answers, built from the Student Edition (there are no publisher slide decks
for Topic 2 in materials/, so the book pages themselves are the slides).

Each Student Edition page becomes two slides (top half, bottom half, cut in a blank gap so no question is split).
The answers come from the Teacher Edition's copy of the same page: its magenta answer ink (text AND graphs) is lifted
out, turned red and laid over the student page in exactly the same blank space under its question (a, b, c ...),
revealed one click per question. The Student Edition page number is at the TOP of every slide (the page number at the
bottom is hidden by the classroom board's toolbar). ★ Essential / Optional badges follow the starred activities on the
150-day pacing guide calendar (PDF pages 29-30); Lesson 6 is OMIT there and is not built.
The answer text of every slide is copied into its speaker notes, so it can be read and checked.

Run:  python scripts/make_m3t2_keys.py [1 2 3 4 5]      (no arguments: every lesson)
      python scripts/make_m3t2_keys.py 1 --preview=<folder>   (also writes JPG previews with every answer shown)"""
import io
import re
import sys
import zipfile
from pathlib import Path

import fitz  # PyMuPDF
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import make_lesson_key as K  # text_box, slide_xml, MASTER
import make_pptx as mp      # package helpers

HERE = Path(__file__).parent.parent
SE = fitz.open(HERE / "materials" / "Student Edition" / "BLSECMATH-AlgI-Student-V1-M3-ENG.pdf")
TE = fitz.open(HERE / "materials" / "Teacher Edition" / "BLSECMATH-AlgI-Teacher-V1-M3-ENG.pdf")
OUTDIR = HERE / "Module 3 topic 2"
PX = K.PX                      # EMU per px on the 1920 x 1080 grid
GREEN, RED, DARK = "00823E", "E00000", "1D5B34"

# lesson: (first SE page, last SE page, TE page number = SE page - offset, TE copy's top offset in pt, title)
LESSONS = {
    1: (393, 405, 266, 27.5, "Using Graphing to Solve Systems of Equations"),
    2: (411, 425, 256, 27.5, "Using Substitution to Solve Linear Systems"),
    3: (433, 444, 244, 27.5, "Using Linear Combinations to Solve a System of Linear Equations"),
    4: (449, 462, 234, 19.0, "Graphing Inequalities in Two Variables"),
    5: (467, 478, 222, 27.5, "Systems of Linear Inequalities"),
}
# ✪ on the 150-day pacing guide calendar: GS = Getting Started, TT = Talk the Talk, digits = activity number
STARS = {1: {"GS", "1", "2", "3", "TT"}, 2: {"1", "2", "3", "TT"}, 3: {"GS", "1", "2", "3", "4", "TT"},
         4: {"1", "2", "3", "TT"}, 5: {"GS", "1", "2", "TT"}}
K_TE = 0.7237                  # the TE prints each student page at 72.37 %
Z = 4.0                        # render scale, px per pt
TOP, BOT = 12, 742             # crop: page header strip and footer bar (page number shown at the top instead)
BAND = 84                      # px of the slide above the page picture (labels)
# Answers the Teacher Edition leaves blank, written into the answer layer in SE page points: (x, y, text, size)
EXTRA = {
    421: [(78.9, 232, "Answer: 324 adults and 125 children, (324, 125).\nThe book says children pay $5, but with $5 the answer is not a whole\n"
                      "number of people (261.5 adults). The TE uses $4: x + y = 449, 7x + 4y = 2768.", 10.5)],
    477: [(470, 667, "(6, 2) and (8, 0)", 11)],
}
# Wrong Teacher Edition answers: erase the TE line(s) inside (x0, y0, x1, y1) and write the corrected line(s) at the same
# place and size (12 pt, 16 pt apart, starting where the TE ink started). y0 = top of the TE line box.
FIX = {
    403: [((169, 223.5, 422, 272), ["No. I do not think Diego’s claim is true because",
                                    "Diego and Isabella are now saving the same", "amount each week."]),
          ((98, 484.8, 167, 502), ["y = 40 + 10x"])],
    422: [((179, 186.5, 250, 204), ["y = −2x + 8"])],
    460: [((180, 281.7, 530, 298), ["Yes. The point (90, 55) is in the solution set of the linear inequality."])],
    474: [((178, 561.2, 297, 578), ["6.9x + 10.4y ≥ 400"])],
    475: [((94, 694.0, 226, 711), ["450.5 ≥ 400"])],
}
# Teacher Edition corrections, listed on a last slide of each deck (and in the notes of the slides they touch)
CORRECTIONS = {
    1: ["p. 403, Q8a: the TE answer says “Phillip and Isabella”; the problem is about Diego and Isabella.",
        "p. 403, Q9a: the TE writes Diego’s equation as y = 4 + 10x; it is y = 40 + 10x (as on p. 404)."],
    2: ["p. 421, Q1: the book says children pay $5, but the TE equation uses $4 (7x + 4y = 2768). With $5 the answer "
        "is not a whole number (261.5 adults); with $4 it is 324 adults and 125 children. The TE never gives the final "
        "answer; added.",
        "p. 422, Q3: Line B passes through (−4, 16), (−1, 10), (2, 4), (5, −2), so it is y = −2x + 8. The TE says "
        "y = −2x + 3."],
    4: ["p. 460, Q5: the TE writes the point as (55, 90). x is the U.S. minutes and y the Mexico minutes, so the "
        "point is (90, 55): 0.2(90) + 0.5(55) = 45.5 ≤ 50, a solution."],
    5: ["p. 474, Q1: with x = light effort (6.9 cal/min) and y = vigorous effort (10.4 cal/min), the calorie "
        "inequality is 6.9x + 10.4y ≥ 400. The TE swaps it (6.9y + 10.4x); its own checks and graph use the "
        "correct form.",
        "p. 475, Q3c: 6.9(5) + 10.4(40) = 34.5 + 416 = 450.5, not 450.4.",
        "p. 477: the TE leaves Graph D and Possible Solutions D blank. Added: Graph D is System B (shade above both "
        "dashed lines); Possible Solutions D (System A): (6, 2) and (8, 0)."],
}
# Graphs the Teacher Edition leaves blank: page -> (origin x, origin y, pt per unit x, pt per unit y, grid half-width,
# [lines (m, b)], shaded polygon in graph units). Graph D on p. 477 is System B: y > (3/5)x + 3 and y > −(3/5)x + 3.
EXTRA_GRAPH = {
    477: (444.5, 470.2, 11.19, 11.04, 9.8, [(0.6, 3), (-0.6, 3)], [(0, 3), (9.8, 8.88), (9.8, 9.8), (-9.8, 9.8), (-9.8, 8.88)]),
}
MATH = {"1": "+", "5": "=", "2": "−", "3": "×", "4": "÷", ",": "<", ".": ">", "#": "≤", "$": "≥", "Þ": "≠"}  # MathematicalPi


def se_page(p):
    return SE[p - 339]


def te_page(p, off):
    return TE[p - off - 1]


def te_rect(p, oy):
    ox = 27.3 if p % 2 else 139.3
    return fitz.Rect(ox, oy, ox + 603 * K_TE, oy + 783 * K_TE)


def rgb(pix):
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3].astype(np.int16)


def magenta(a):
    """0..1: how much a pixel is answer magenta (b93f97) over white; black, grey and green give 0."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return np.clip((r - g) / 120, 0, 1) * (b > g + 5)  # + 5, not more: the light pink half-plane shading counts


def answer_layer(p, off, oy):
    """RGBA picture (SE page size at scale Z) holding only the TE's answer ink, recolored red."""
    se = rgb(se_page(p).get_pixmap(matrix=fitz.Matrix(Z, Z)))
    te_pix = te_page(p, off).get_pixmap(matrix=fitz.Matrix(Z / K_TE, Z / K_TE), clip=te_rect(p, oy))
    te = np.asarray(Image.fromarray(rgb(te_pix).astype(np.uint8)).resize((se.shape[1], se.shape[0]), Image.LANCZOS)).astype(np.int16)
    own = Image.fromarray((magenta(se) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
    alpha = magenta(te) * (np.asarray(own) < 40)  # magenta that the student page does not already have
    alpha[alpha < 0.08] = 0
    out = np.zeros((*alpha.shape, 4), np.uint8)
    out[..., 0] = 224
    out[..., 3] = (alpha * 255).astype(np.uint8)
    if p in EXTRA_GRAPH:  # shade first, then dashed boundary lines on top
        from PIL import ImageDraw
        ox, oy_, ux, uy, half, lines, poly = EXTRA_GRAPH[p]
        P = lambda x, y: ((ox + x * ux) * Z, (oy_ - y * uy) * Z)
        shade = Image.new("RGBA", (out.shape[1], out.shape[0]), (0, 0, 0, 0))
        ImageDraw.Draw(shade).polygon([P(*v) for v in poly], fill=(224, 0, 0, 50))
        im = Image.alpha_composite(Image.fromarray(out), shade)
        d = ImageDraw.Draw(im)
        for m, b in lines:
            xs = [x / 20 for x in range(int(-half * 20), int(half * 20) + 1) if abs(m * x / 20 + b) <= half]
            for j in range(0, len(xs) - 1, 6):  # dashes: 3 of every 6 steps
                a, c = xs[j], xs[min(j + 3, len(xs) - 1)]
                d.line([P(a, m * a + b), P(c, m * c + b)], fill=(224, 0, 0, 255), width=int(1.6 * Z))
        out = np.asarray(im).copy()
    if p in FIX:
        from PIL import ImageDraw, ImageFont
        font = ImageFont.truetype("arial.ttf", int(12 * Z))
        for (x0, y0, x1, y1), lines in FIX[p]:
            box = out[int(y0 * Z):int(y1 * Z), int(x0 * Z):int(x1 * Z), 3]
            cols = np.where((box > 60).any(axis=0))[0]
            left = x0 + (cols[0] / Z if len(cols) else 0)  # where the TE ink started
            box[:] = 0
            im = Image.fromarray(out)
            d = ImageDraw.Draw(im)
            for j, t in enumerate(lines):
                d.text((left * Z, (y0 + 12.4 + 16 * j) * Z), t, font=font, fill=(224, 0, 0, 255), anchor="ls")
            out = np.asarray(im).copy()
    if p in EXTRA:
        from PIL import ImageDraw, ImageFont
        im = Image.fromarray(out)
        d = ImageDraw.Draw(im)
        for x, y, text, size in EXTRA[p]:
            font = ImageFont.truetype("arial.ttf", int(size * Z))
            d.multiline_text((x * Z, y * Z), text, font=font, fill=(224, 0, 0, 255), spacing=int(size * Z * 0.25))
        out = np.asarray(im).copy()
    return se, out


def answer_text(p, off, oy, y0, y1):
    """Magenta TE text between SE y0 and y1, in reading order, math glyphs translated."""
    r = te_rect(p, oy)
    lines = []
    for b in te_page(p, off).get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["color"] == 0xB93F97 and r.contains(fitz.Point(s["bbox"][:2]))]
            if not sp:
                continue
            y = (sp[0]["bbox"][1] - r.y0) / K_TE
            if y0 <= y < y1:
                t = "".join("".join(MATH.get(c, c) for c in s["text"]) if "MathematicalPi" in s["font"] else s["text"] for s in sp)
                lines.append((round(y), (sp[0]["bbox"][0] - r.x0) / K_TE, t.strip()))
    return "\n".join(t for _, _, t in sorted(lines) if t)


def headings(p):
    """[(y, key, label)] for Getting Started / Activity n.k / Talk the Talk headings on SE page p."""
    out, spans = [], [s for b in se_page(p).get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]]
    for j, s in enumerate(spans):
        t, y = s["text"].strip(), s["bbox"][1]
        if t == "Getting Started" and s["size"] > 13:
            out.append((y, "GS", "Getting Started"))
        elif t == "Talk the Talk" and s["size"] > 13:
            out.append((y, "TT", "Talk the Talk"))
        elif t == "ACTIVITY" and j + 1 < len(spans) and re.fullmatch(r"\d\.\d", spans[j + 1]["text"].strip()):
            n = spans[j + 1]["text"].strip()
            out.append((y, n.split(".")[1], f"Activity {n}"))
    return out


MAXH, MINGAP = 390, 14  # pt: a slide shows at most ~half a page; cut only in blank gaps this tall (a question and
#                         its answer sit closer than that, so they always stay together)


def parts(se, ans):
    """[(y0, y1)] px rows of the page, each at most MAXH tall where blank gaps allow, never cut through ink."""
    # a row is ink when it has more than ~4 pt of dark pixels, so the thin vertical borders of side boxes and the
    # Talk the Talk panel do not block every gap
    ink = ((se.min(axis=2) < 200).sum(axis=1) > 4 * Z) | ((ans[..., 3] > 0).sum(axis=1) > 0)
    lo, hi = int(TOP * Z), int(BOT * Z)
    rows = np.where(ink[lo:hi])[0] + lo
    if len(rows) == 0:
        return []
    gaps, y = [], rows[0]
    while y < rows[-1]:
        if ink[y]:
            y += 1
            continue
        e = y
        while e < rows[-1] and not ink[e]:
            e += 1
        if e - y > MINGAP * Z:
            gaps.append((y + e) // 2)
        y = e

    def split(a, b):
        if b - a <= MAXH * Z:
            return [(a, b)]
        inside = [g for g in gaps if a < g < b]
        if not inside:
            if b - a <= 560 * Z:
                return [(a, b)]
            # nearly a whole page with no blank gap (e.g. a Talk the Talk panel or table): cut at the emptiest row
            # in the middle third that has no answer ink
            mid = np.arange(a + (b - a) // 3, b - (b - a) // 3)
            dark = (se[mid].min(axis=2) < 200).sum(axis=1) + 10000 * (ans[mid, :, 3] > 0).any(axis=1)
            g = int(mid[np.argmin(dark)])
            return split(a, g) + split(g, b)
        g = min(inside, key=lambda g: max(g - a, b - g))  # the gap that makes the taller piece shortest
        return split(a, g) + split(g, b)

    # drop pieces that hold almost nothing (a stray rule line)
    return [(a, b) for a, b in split(lo, hi) if ink[a:b].sum() > 20 * Z]


def bands(alpha, gap):
    """Split answer ink into click groups: vertical runs separated by >= gap px of no ink."""
    rows = np.where((alpha > 0).any(axis=1))[0]
    if len(rows) == 0:
        return []
    groups, start, prev = [], rows[0], rows[0]
    for r in rows[1:]:
        if r - prev > gap:
            groups.append((start, prev + 1))
            start = r
        prev = r
    groups.append((start, prev + 1))
    return groups


def pic(sid, rid, x, y, w, h, name):
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="{name}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/>'
            f'</p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/>'
            f'</a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{round(x * PX)}" y="{round(y * PX)}"/>'
            f'<a:ext cx="{round(w * PX)}" cy="{round(h * PX)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/>'
            '</a:prstGeom></p:spPr></p:pic>')


def jpg(a):
    b = io.BytesIO()
    Image.fromarray(a.astype(np.uint8)).save(b, "JPEG", quality=86, optimize=True)
    return b.getvalue()


def png(a):
    b = io.BytesIO()
    Image.fromarray(a).save(b, "PNG", optimize=True)
    return b.getvalue()


def lesson_slides(n, preview=None):
    first, last, off, oy, title = LESSONS[n]
    slides, current = [], None  # (shapes xml, steps, notes, [(rid, bytes, ext)])
    for p in range(first, last + 1):
        if "Why is this page blank" in se_page(p).get_text():
            continue
        se, ans = answer_layer(p, off, oy)
        heads = headings(p)
        pieces = parts(se, ans)
        for k, (y0, y1) in enumerate(pieces):
            # activities on this slice: the one carried in from above, plus any heading that starts inside it
            here = [h for h in heads if y0 / Z <= h[0] < y1 / Z]
            above = [h for h in heads if h[0] < y0 / Z]
            if above:
                current = above[-1]
            acts = ([current] if current and not (here and here[0][0] - y0 / Z < 40) else []) + here
            if here:
                current = here[-1]
            crop, layer = se[y0:y1], ans[y0:y1]
            if not (crop.min(axis=2) < 200).any() and not (layer[..., 3] > 0).any():  # keep answer-only pieces
                continue
            h_pt = (y1 - y0) / Z
            s = min((1080 - BAND - 8) / h_pt, 1920 / 603)  # slide px per pt
            W, H = 603 * s, h_pt * s
            X, Y = (1920 - W) / 2, BAND
            media = [("rId3", jpg(crop), "jpg")]
            shapes = pic(2, "rId3", X, Y, W, H, f"SE p. {p}")
            steps, sid = [], 10
            for g0, g1 in bands(layer[..., 3], int(9 * Z)):
                cols = np.where((layer[g0:g1, :, 3] > 0).any(axis=0))[0]
                c0, c1 = max(cols[0] - 4, 0), min(cols[-1] + 5, layer.shape[1])
                rid = f"rId{len(media) + 3}"
                media.append((rid, png(layer[g0:g1, c0:c1]), "png"))
                shapes += pic(sid, rid, X + c0 / Z * s, Y + g0 / Z * s, (c1 - c0) / Z * s, (g1 - g0) / Z * s, f"Answer {sid}")
                steps.append(("fade", [sid]))
                sid += 1
            # labels at the top: lesson + activity (left), SE page (center), essential / optional (right)
            label = f"Lesson {n}" + (" · " + " → ".join(a[2] for a in acts) if acts else " · " + title)
            badge = [("★ Essential", GREEN) if a[1] in STARS[n] else ("Optional · not starred", RED) for a in acts]
            shapes += K.text_box(90, 30, 16, 700, 60, 22, label, DARK, bold=True, font="Arial")
            shapes += K.text_box(91, 735, 6, 450, 72, 36, f"SE p. {p}", GREEN, bold=True, font="Arial", center=True)
            if badge:
                shapes += K.text_box(92, 1190, 16, 700, 60, 22, "  ·  ".join(sorted({b[0] for b in badge})),
                                     RED if all(b[1] == RED for b in badge) else GREEN, bold=True, font="Arial", right=True)
            notes = answer_text(p, off, oy, y0 / Z, y1 / Z)
            notes = f"SE p. {p}" + (f" (part {k + 1} of {len(pieces)}). " if len(pieces) > 1 else " (whole page). ") + (
                ("Answers (Teacher Edition):\n" + notes) if notes else ("Answers are graphs or drawings; see the slide." if steps else "No answers on this part."))
            marks = ([e[1] for e in EXTRA.get(p, [])] + [f[0][1] for f in FIX.get(p, [])]
                     + ([EXTRA_GRAPH[p][1]] if p in EXTRA_GRAPH else []))
            if any(y0 / Z <= y < y1 / Z for y in marks):  # this slide shows a corrected / added answer
                notes += "\n\nTE CORRECTION / ADDED:\n" + "\n".join(c for c in CORRECTIONS.get(n, []) if f"p. {p}" in c)
            slides.append((shapes, steps, notes, media))
            if preview is not None:
                print(f"  p{p}-{k}: {label} | {'  ·  '.join(sorted({b[0] for b in badge}))} | {len(steps)} clicks")
                im = Image.fromarray(crop.astype(np.uint8)).convert("RGBA")
                im.alpha_composite(Image.fromarray(layer))
                im.convert("RGB").resize((int(W), int(H))).save(preview / f"L{n}-p{p}-{k}.jpg", quality=80)
    if CORRECTIONS.get(n):  # last slide: every change from the Teacher Edition answers
        items = [("Teacher Edition corrections in this deck", None)] + [(c, None) for c in CORRECTIONS[n]] + [
            ("Every other answer is the Teacher Edition's, re-checked.", "16171D")]
        slides.append((K.corrections_shapes(items, 10), [], "Summary of every change from the Teacher Edition answers.", []))
    return slides


def write(n, slides):
    out = OUTDIR / f"M3T2-L{n}-Lesson-with-answers.pptx"
    N = len(slides)
    ct = ('<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/><Default Extension="jpg" ContentType="image/jpeg"/>'
          '<Default Extension="png" ContentType="image/png"/>'
          f'<Override PartName="/ppt/presentation.xml" ContentType="{mp.CT}presentation.main+xml"/>'
          f'<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="{mp.CT}slideMaster+xml"/>'
          f'<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="{mp.CT}slideLayout+xml"/>'
          f'<Override PartName="/ppt/notesMasters/notesMaster1.xml" ContentType="{mp.CT}notesMaster+xml"/>'
          '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
          '<Override PartName="/ppt/theme/theme2.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>')
    ct += "".join(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="{mp.CT}slide+xml"/>'
                  f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="{mp.CT}notesSlide+xml"/>'
                  for i in range(1, N + 1))
    pres_rels = [("rId1", "slideMaster", "slideMasters/slideMaster1.xml"),
                 ("rId2", "notesMaster", "notesMasters/notesMaster1.xml"), ("rId3", "theme", "theme/theme1.xml")]
    pres_rels += [(f"rId{10 + i}", "slide", f"slides/slide{i}.xml") for i in range(1, N + 1)]
    pres = (mp.HDR + f'<p:presentation {mp.NS}><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/>'
            '</p:sldMasterIdLst><p:notesMasterIdLst><p:notesMasterId r:id="rId2"/></p:notesMasterIdLst><p:sldIdLst>'
            + "".join(f'<p:sldId id="{255 + i}" r:id="rId{10 + i}"/>' for i in range(1, N + 1)) +
            '</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", mp.HDR + f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">{ct}</Types>')
        z.writestr("_rels/.rels", mp.rels([("rId1", "officeDocument", "ppt/presentation.xml")]))
        z.writestr("ppt/presentation.xml", pres)
        z.writestr("ppt/_rels/presentation.xml.rels", mp.rels(pres_rels))
        z.writestr("ppt/theme/theme1.xml", mp.theme(LESSONS[n][4]))
        z.writestr("ppt/theme/theme2.xml", mp.theme("Notes"))
        z.writestr("ppt/slideMasters/slideMaster1.xml", K.MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", mp.rels([
            ("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"), ("rId2", "theme", "../theme/theme1.xml")]))
        z.writestr("ppt/slideLayouts/slideLayout1.xml", mp.LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", mp.rels([("rId1", "slideMaster", "../slideMasters/slideMaster1.xml")]))
        z.writestr("ppt/notesMasters/notesMaster1.xml", mp.NOTES_MASTER)
        z.writestr("ppt/notesMasters/_rels/notesMaster1.xml.rels", mp.rels([("rId1", "theme", "../theme/theme2.xml")]))
        for i, (shapes, steps, notes, media) in enumerate(slides, 1):
            items = [("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"), ("rId2", "notesSlide", f"../notesSlides/notesSlide{i}.xml")]
            for rid, data, ext in media:
                z.writestr(f"ppt/media/s{i}-{rid}.{ext}", data, zipfile.ZIP_STORED)
                items.append((rid, "image", f"../media/s{i}-{rid}.{ext}"))
            z.writestr(f"ppt/slides/slide{i}.xml", K.slide_xml(shapes, steps))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", mp.rels(items))
            z.writestr(f"ppt/notesSlides/notesSlide{i}.xml", mp.notes_xml(notes))
            z.writestr(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", mp.rels([
                ("rId1", "notesMaster", "../notesMasters/notesMaster1.xml"), ("rId2", "slide", f"../slides/slide{i}.xml")]))
    clicks = sum(len(s[1]) for s in slides)
    print(f"wrote {out.relative_to(HERE)}: {N} slides, {clicks} answer clicks, {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a.isdigit()]
    prev = None
    for a in sys.argv[1:]:
        if a.startswith("--preview="):  # --preview=<folder>
            prev = Path(a.split("=", 1)[1])
            prev.mkdir(parents=True, exist_ok=True)
    for n in map(int, args or LESSONS):
        write(n, lesson_slides(n, prev))
