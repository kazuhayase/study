"""Generate the SVG figures of the technical note (docs/technote/fig/*.svg).

All figures use the small instance m = 4 where an instance is needed:
k = 2, p = 5, r = 4, t = 2, code = lexicographic 2-subsets of {1..4}:
code(0..4) = 1100, 1010, 1001, 0110, 0101.
Run: python3 make_figs.py
"""
from itertools import combinations
from pathlib import Path

OUT = Path(__file__).resolve().parent / "fig"
FONT = 'font-family="Times New Roman, Georgia, serif"'

M, K, P, R, T = 4, 2, 5, 4, 2
CODES = ["".join("1" if i in c else "0" for i in range(R)) for c in combinations(range(R), T)][:P]


def L(sup):
    return sum(sup) % P


def svg(w, h, body):
    defs = (
        '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#333"/></marker></defs>'
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {FONT}>'
            f"{defs}{body}</svg>\n")


def text(x, y, s, size=12, anchor="middle", style="", fill="#111"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" {style}>{s}</text>'


def edge(x1, y1, x2, y2, zero=False, r1=13, r2=13, color="#333"):
    import math
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy) or 1
    sx, sy = x1 + dx / d * r1, y1 + dy / d * r1
    ex, ey = x2 - dx / d * r2, y2 - dy / d * r2
    dash = ' stroke-dasharray="4,3"' if zero else ""
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{color}" '
            f'stroke-width="1.2"{dash} marker-end="url(#ar)"/>')


def node(x, y, label, r=13, fill="#fff", stroke="#222", sw=1.2, size=12):
    if "_" in label:
        base, sub = label.split("_", 1)
        label = f'{base}<tspan font-size="{size-3}" dy="3">{sub}</tspan>'
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            + text(x, y + 4, label, size=size, style='font-style="italic"'))


def term(x, y, v):
    return (f'<rect x="{x-10}" y="{y-10}" width="20" height="20" fill="#fff" stroke="#222"/>'
            + text(x, y + 4, v, 12))


def legend(x, y):
    return (edge(x, y, x + 34, y, r1=0, r2=0) + text(x + 40, y + 4, "1-edge", 11, "start")
            + edge(x + 95, y, x + 129, y, zero=True, r1=0, r2=0) + text(x + 135, y + 4, "0-edge", 11, "start"))


# ---------------------------------------------------------------- Fig 1
def fig_pi_cube():
    """3-cube, f = x1 x2 OR x3; true points filled, minimal true points ringed."""
    pts = {(): (200, 250), (1,): (100, 175), (2,): (200, 175), (3,): (300, 175),
           (1, 2): (100, 100), (1, 3): (200, 100), (2, 3): (300, 100), (1, 2, 3): (200, 25)}
    f = lambda s: (1 in s and 2 in s) or 3 in s
    minimal = [s for s in pts if f(s) and all(not f(tuple(x for x in s if x != i)) for i in s)]
    b = []
    for s, (x, y) in pts.items():
        for t_, (x2, y2) in pts.items():
            if len(t_) == len(s) + 1 and set(s) <= set(t_):
                b.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#999"/>')
    for s, (x, y) in pts.items():
        lab = "{" + ",".join(map(str, s)) + "}" if s else "∅"
        if s in minimal:
            b.append(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#c0392b" stroke-width="2.2"/>')
        fill = "#9ecae1" if f(s) else "#fff"
        b.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{fill}" stroke="#222"/>')
        b.append(text(x, y + 4, lab, 11))
    # annotation for {1,3}
    b.append(edge(270, 72, 218, 92, r1=0, r2=2, color="#c0392b"))
    b.append(text(275, 62, "{1,3} is true, but so is {1,3} − e₁ = {3}:", 11, "start"))
    b.append(text(275, 76, "not minimal, hence not a prime implicant", 11, "start"))
    b.append(f'<circle cx="400" cy="215" r="8" fill="#9ecae1" stroke="#222"/>' + text(414, 219, "true point (f = 1)", 11, "start"))
    b.append(f'<circle cx="400" cy="240" r="8" fill="#fff" stroke="#c0392b" stroke-width="2.2"/>'
             + text(414, 244, "minimal true point = prime implicant", 11, "start"))
    return svg(640, 270, "".join(b))


# ---------------------------------------------------------------- Fig 2
def fig_zdd_cs():
    """F = {{1,2},{3}}: (a) zero-suppressed decision tree / ZDD with node labels (S ∩ prefix, σ_i);
    (b) the same diagram read as the CS over the literal-variables (Lemma C)."""
    b = [text(150, 16, "(a) ZDD of F = {{1,2},{3}}, order 1,2,3", 12)]
    root, n2, n3, t1, t0 = (150, 55), (90, 135), (210, 135), (150, 220), (60, 220)
    b += [node(*root, "x₁"), node(*n2, "x₂"), node(*n3, "x₃"), term(*t1, "1"), term(*t0, "0"),
          edge(*root, *n2), edge(*root, *n3, zero=True),
          edge(*n2, *t1, r2=14), edge(*n2, *t0, zero=True, r2=14),
          edge(*n3, *t1, r2=14), edge(*n3, *t0, zero=True, r2=14)]
    b += [text(185, 52, "(∅, 1)", 11, "start", fill="#555"),
          text(52, 120, "({1}, 2)", 11, "end", fill="#555"), text(230, 120, "(∅, 3)", 11, "start", fill="#555")]
    b.append(text(150, 250, "3 internal nodes ≤ Σ|S| = 2 + 1", 11))
    # panel b
    ox = 360
    b.append(text(ox + 150, 16, "(b) the same diagram as the CS (Lemma C)", 12))
    levels = ["x₁⁺", "x₁⁻", "x₂⁺", "x₂⁻", "x₃⁺", "x₃⁻"]
    ys = [45 + 30 * i for i in range(6)]
    for lv, y in zip(levels, ys):
        grey = "⁻" in lv
        b.append(f'<line x1="{ox+40}" y1="{y}" x2="{ox+280}" y2="{y}" stroke="{"#ddd" if grey else "#eee"}"'
                 f'{" stroke-dasharray=\"2,3\"" if grey else ""}/>')
        b.append(text(ox + 30, y + 4, lv, 12, "end", fill="#999" if grey else "#111"))
    r_, a2, a3 = (ox + 150, ys[0]), (ox + 100, ys[2]), (ox + 200, ys[4])
    T1, T0 = (ox + 150, 250), (ox + 70, 250)
    b += [node(*r_, "x₁⁺", size=10), node(*a2, "x₂⁺", size=10), node(*a3, "x₃⁺", size=10),
          term(*T1, "1"), term(*T0, "0"),
          edge(*r_, *a2), edge(*r_, *a3, zero=True), edge(*a2, *T1, r2=14), edge(*a2, *T0, zero=True, r2=14),
          edge(*a3, *T1, r2=14), edge(*a3, *T0, zero=True, r2=14)]
    b.append(text(ox + 290, ys[1] + 4, "x⁻ levels are skipped,", 11, "start", fill="#777"))
    b.append(text(ox + 290, ys[1] + 18, "i.e. read as 0: correct,", 11, "start", fill="#777"))
    b.append(text(ox + 290, ys[1] + 32, "no positive product", 11, "start", fill="#777"))
    b.append(text(ox + 290, ys[1] + 46, "contains a negative literal", 11, "start", fill="#777"))
    b.append(legend(ox + 140, 280))
    return svg(820, 295, "".join(b))


# ---------------------------------------------------------------- Fig 3
def fig_slices():
    """Weight layers of the a-cube for m = 4 with the four cases of G_4."""
    layers = {w: list(combinations(range(1, M + 1), w)) for w in range(M + 1)}
    Y = {0: 330, 1: 255, 2: 165, 3: 75, 4: 20}
    pos = {}
    for w, subs in layers.items():
        n = len(subs)
        gap = 86 if w == 2 else 100
        x0 = 260 - gap * (n - 1) / 2
        for i, s in enumerate(subs):
            pos[s] = (x0 + gap * i, Y[w])
    b = [text(10, 16, "inputs a ∈ {0,1}⁴ ordered by inclusion (Hasse diagram of the cube) — not a decision diagram",
              11, "start", fill="#555")]
    for s_ in pos:
        x, y = pos[s_]
        pos[s_] = (x, y + 14)
    bands = [(4, "#fdecea", "|a| ≥ k+2 = 4:  G = 1"), (3, "#fef5e7", "|a| = k+1 = 3:  G = [ |y| ≥ t ]"),
             (2, "#eaf2f8", "|a| = k = 2:  G = [ y ≥ code(L(a)) ]"), (1, "#f4f6f6", "|a| &lt; k:  G = 0")]
    for w, col, lab in bands:
        Yw = Y[w] + 14
        top, bot = (Yw - 16, Yw + 16) if w != 2 else (Yw - 18, Yw + 36)
        if w == 1:
            top, bot = Yw - 16, Y[0] + 14 + 16
        b.append(f'<rect x="0" y="{top}" width="740" height="{bot-top}" fill="{col}"/>')
        b.append(text(530, (top + bot) / 2 + 4, lab, 12, "start"))
    for s_, (x, y) in pos.items():
        for t_, (x2, y2) in pos.items():
            if len(t_) == len(s_) + 1 and set(s_) <= set(t_):
                y2b = y2 + (36 if len(t_) == 2 else 8)  # start below the L/codeword annotation
                b.append(f'<line x1="{x}" y1="{y-8}" x2="{x2}" y2="{y2b}" stroke="#bbb" stroke-width="0.8"/>')
    for s_, (x, y) in pos.items():
        lab = "{" + ",".join(map(str, s_)) + "}" if s_ else "∅"
        b.append(text(x, y + 4, lab, 11))
        if len(s_) == 2:
            b.append(text(x, y + 20, f"L={L(s_)}", 10, fill="#1f4e79"))
            b.append(text(x, y + 31, CODES[L(s_)], 10, fill="#1f4e79", style='font-family="monospace"'))
    return svg(740, 365, "".join(b))


# ---------------------------------------------------------------- Fig 4
def fig_obdd_states():
    """Unreduced OBDD of G_4 under pi_0: states (w, L) of the a-block, then the p+3 subfunctions of y."""
    def step(st, bit, j):
        if st in ("K1", "K2"):
            return "K2" if (st == "K2" or bit) else "K1"
        w, l = st
        if not bit:
            return st
        w += 1
        if w == K + 1:
            return "K1"
        return (w, (l + j) % P)

    levels = [[(0, 0)]]
    for j in range(1, M + 1):
        nxt = []
        for st in levels[-1]:
            for bit in (0, 1):
                s2 = step(st, bit, j)
                if s2 not in nxt:
                    nxt.append(s2)
        levels.append(nxt)

    def fn(st):
        if st == "K2":
            return "1"
        if st == "K1":
            return "|y| ≥ 2"
        w, l = st
        return "0" if w < K else "y ≥ " + CODES[l]

    order = ["0"] + ["y ≥ " + c for c in CODES] + ["|y| ≥ 2", "1"]
    finals = sorted({fn(s) for s in levels[-1]}, key=order.index)

    def lab(st):
        return {"K1": "k+1", "K2": "≥k+2"}.get(st, f"{st[0]},{st[1]}") if isinstance(st, str) else f"{st[0]},{st[1]}"

    W = 760
    b = []
    pos = {}
    for i, lev in enumerate(levels[:-1]):
        y = 30 + 70 * i
        b.append(text(22, y + 4, f"a{i+1}", 12, style='font-style="italic"'))
        n = len(lev)
        gap = min(86, (W - 120) / max(n, 1))
        x0 = W / 2 - gap * (n - 1) / 2
        for k_, st in enumerate(lev):
            pos[(i, st)] = (x0 + gap * k_, y)
    ycut = 30 + 70 * M
    b.append(f'<line x1="40" y1="{ycut-28}" x2="{W-10}" y2="{ycut-28}" stroke="#c0392b" stroke-dasharray="6,4"/>')
    b.append(text(44, ycut - 33, "cut after the a-block", 11, "start", fill="#c0392b"))
    src = {f_: [] for f_ in finals}
    for st in levels[-2]:
        for bit in (0, 1):
            src[fn(step(st, bit, M))].append(pos[(M - 1, st)][0] + (8 if bit else -8))
    finals.sort(key=lambda f_: sum(src[f_]) / len(src[f_]))
    fpos = {}
    gap = (W - 100) / len(finals)
    for k_, f_ in enumerate(finals):
        fpos[f_] = (70 + gap * k_ + gap / 2, ycut)
    for i, lev in enumerate(levels[:-1]):
        for st in lev:
            x, y = pos[(i, st)]
            for bit in (0, 1):
                s2 = step(st, bit, i + 1)
                if i + 1 < M:
                    x2, y2 = pos[(i + 1, s2)]
                    b.append(edge(x, y, x2, y2, zero=not bit, r1=16, r2=16))
                else:
                    x2, y2 = fpos[fn(s2)]
                    b.append(edge(x, y, x2, y2, zero=not bit, r1=16, r2=12))
    for (i, st), (x, y) in pos.items():
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="14" fill="#fff" stroke="#222"/>')
        b.append(text(x, y + 4, lab(st), 10))
    for f_, (x, y) in fpos.items():
        wbox = 64
        b.append(f'<rect x="{x-wbox/2}" y="{y-11}" width="{wbox}" height="22" fill="#eaf2f8" stroke="#1f4e79"/>')
        b.append(text(x, y + 4, f_, 10))
    # y-block: two of the p+3 boxes expanded into their sub-OBDDs over y1..y4
    rows = [ycut + 70 + 50 * i for i in range(5)]
    for i in range(4):
        b.append(text(22, rows[i] + 4, f"y{i+1}", 12, style='font-style="italic"'))
    xa, xt = fpos["y ≥ 1100"][0], fpos["|y| ≥ 2"][0]
    T0, T1 = (xa - 50, rows[4]), (xt - 70, rows[4])
    b += [term(*T0, "0"), term(*T1, "1")]
    # conjunction y1 AND y2 (t = 2 nodes)
    c1, c2 = (xa, rows[0]), (xa, rows[1])
    b += [f'<line x1="{xa}" y1="{ycut+11}" x2="{xa}" y2="{rows[0]-13}" stroke="#1f4e79" stroke-dasharray="1,3"/>',
          node(*c1, "y_1"), node(*c2, "y_2"), edge(*c1, *c2), edge(*c1, *T0, zero=True, r2=12),
          edge(*c2, *T1, r2=12), edge(*c2, *T0, zero=True, r2=12)]
    # threshold |y| >= 2: node (level, count)
    tp = {(1, 0): (xt, rows[0]), (2, 0): (xt - 40, rows[1]), (2, 1): (xt + 40, rows[1]),
          (3, 0): (xt - 40, rows[2]), (3, 1): (xt + 40, rows[2]), (4, 1): (xt, rows[3])}
    b.append(f'<line x1="{xt}" y1="{ycut+11}" x2="{xt}" y2="{rows[0]-13}" stroke="#1f4e79" stroke-dasharray="1,3"/>')
    def tgt(lv, c):
        if c >= 2:
            return T1
        if c + (4 - lv + 1) < 2:
            return T0
        return tp[(lv, c)]
    for (lv, c), (x, y) in tp.items():
        b.append(node(x, y, f"y_{lv}"))
        for bit in (0, 1):
            nx = tgt(lv + 1, c + bit) if lv < 4 else (T1 if c + bit >= 2 else T0)
            isterm = nx in (T0, T1)
            b.append(edge(x, y, *nx, zero=not bit, r2=12 if isterm else 13))
    b.append(text(xa - 22, rows[0] - 22, "y₁ ∧ y₂: t nodes", 10, "end", fill="#1f4e79"))
    b.append(text(xt + 62, rows[0] + 4, "|y| ≥ 2: count the ones, O(rt) nodes", 10, "start", fill="#1f4e79"))
    b.append(text(W / 2, rows[4] + 34, "each box is the root of a sub-OBDD over y (two of them expanded); "
                  "node label  w,L  = weight read so far (≤ k) and L mod p;  k+1, ≥k+2: L no longer needed", 10))
    b.append(legend(W / 2 - 80, rows[4] + 52))
    return svg(W, rows[4] + 64, "".join(b))


# ---------------------------------------------------------------- Fig 5
def fig_restriction():
    """Lemma 2: bypassing a y-node (y*_j = 1) and, in a ZDD, an edge that skips y_i with y*_i = 1."""
    b = [text(130, 16, "(a) OBDD: y-node bypassed (y*ⱼ = 1)", 12)]
    b += [node(130, 50, "a_u"), node(130, 115, "y_j"), node(70, 185, "a_v"), node(190, 185, "a_w"),
          edge(130, 50, 130, 115), edge(130, 115, 70, 185, zero=True), edge(130, 115, 190, 185),
          f'<path d="M 150 58 Q 220 110 197 172" fill="none" stroke="#c0392b" stroke-width="1.6" marker-end="url(#ar)"/>',
          text(225, 112, "new edge", 11, "start", fill="#c0392b")]
    ox = 330
    b.append(text(ox + 150, 16, "(b) ZDD: an edge skipping yᵢ with y*ᵢ = 1", 12))
    b += [node(ox + 150, 50, "a_u"), node(ox + 150, 185, "a_v"), term(ox + 260, 185, "0"),
          edge(ox + 150, 50, ox + 150, 185, color="#bbb"),
          text(ox + 156, 160, "old edge", 10, "start", fill="#aaa"),
          f'<line x1="{ox+40}" y1="115" x2="{ox+240}" y2="115" stroke="#ccc" stroke-dasharray="2,3"/>',
          text(ox + 35, 119, "yᵢ", 12, "end", fill="#999"),
          text(ox - 30, 140, "yᵢ skipped ⇒ yᵢ = 0 on this path,", 11, "start"),
          text(ox - 30, 154, "contradicting y*ᵢ = 1", 11, "start"),
          f'<path d="M {ox+165} 60 Q {ox+250} 100 {ox+258} 172" fill="none" stroke="#c0392b" stroke-width="1.6" marker-end="url(#ar)"/>',
          text(ox + 262, 150, "redirect", 11, "start", fill="#c0392b")]
    return svg(660, 210, "".join(b))


def main():
    OUT.mkdir(exist_ok=True)
    figs = {"fig1_pi_cube.svg": fig_pi_cube(), "fig2_zdd_cs.svg": fig_zdd_cs(), "fig3_slices.svg": fig_slices(),
            "fig4_obdd_states.svg": fig_obdd_states(), "fig5_restriction.svg": fig_restriction()}
    for name, s in figs.items():
        (OUT / name).write_text(s, encoding="utf-8")
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
