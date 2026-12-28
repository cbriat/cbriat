"""Profile logo drafts: 18 SVGs in the Shinsa/DeckTeX style (cream rounded square, ink, red accent)."""
import math, os, sys
import numpy as np

OUT = sys.argv[1]
INK, RED, GREY, PALE = "#1b1b1b", "#c0262d", "#8a8a8a", "#d9d0bd"
FONT = os.environ.get("LOGO_FONT", "NotoSerifJP.ttf")  # Noto Serif JP (SIL OFL), from github.com/google/fonts; only the CB seals use it

def svg(body, defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdfaf3"/><stop offset="1" stop-color="#eee6d4"/></linearGradient>
<marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker>
<marker id="ahr" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{RED}"/></marker>
<marker id="a3" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker>
<marker id="a3r" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{RED}"/></marker>
<marker id="i3" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M5 0 V10" stroke="{INK}" stroke-width="3"/></marker>
<marker id="i3r" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M5 0 V10" stroke="{RED}" stroke-width="3"/></marker>
<marker id="inh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M4 -1 V11" stroke="{INK}" stroke-width="3.4"/></marker>
<marker id="inhr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M4 -1 V11" stroke="{RED}" stroke-width="3.4"/></marker>{defs}</defs>
<rect x="100" y="100" width="824" height="824" rx="185" fill="url(#bg)"/>
{body}
</svg>
'''

def poly(pts, close=False):
    s = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return s + (" Z" if close else "")

def fit(pts, box=(230, 230, 794, 794)):
    pts = np.asarray(pts, float)
    x0, y0 = pts.min(0); x1, y1 = pts.max(0)
    bx0, by0, bx1, by1 = box
    k = min((bx1 - bx0) / (x1 - x0), (by1 - by0) / (y1 - y0))
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    return np.column_stack([cx + k * (pts[:, 0] - (x0 + x1) / 2), cy - k * (pts[:, 1] - (y0 + y1) / 2)]), k

def tapered(curve, w0, w1):
    """A brush stroke along `curve` whose width goes from w0 to w1."""
    c = np.asarray(curve, float); n = len(c)
    d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]
    nrm = np.column_stack([-d[:, 1], d[:, 0]])
    w = np.linspace(w0, w1, n)[:, None] / 2
    left, right = c + nrm * w, c - nrm * w
    return poly(np.vstack([left, right[::-1]]), True)

def text_path(s, size, cx, cy, wght=700, track=0.0):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.boundsPen import BoundsPen
    f = instantiateVariableFont(TTFont(FONT), {"wght": wght})
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    names = [cmap[ord(ch)] for ch in s]
    k = size / f["head"].unitsPerEm
    # Lay out, then centre the ink box.
    xs, x = [], 0.0
    for nm in names:
        xs.append(x); x += gs[nm].width * (1 + track)
    b = BoundsPen(gs)
    for nm, x in zip(names, xs):
        gs[nm].draw(TransformPen(b, (1, 0, 0, 1, x, 0)))
    x0, y0, x1, y1 = b.bounds
    dx, dy = cx - k * (x0 + x1) / 2, cy + k * (y0 + y1) / 2
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}")
    for nm, x in zip(names, xs):
        gs[nm].draw(TransformPen(pen, (k, 0, 0, -k, dx + k * x, dy)))
    return pen.getCommands()

L = {}

# ---------------- Complex systems ----------------
def lorenz():
    s, r, b, dt = 10.0, 28.0, 8 / 3, 0.004
    p = np.array([1.0, 1.0, 1.0]); pts = []
    for i in range(16000):
        x, y, z = p
        k1 = np.array([s * (y - x), x * (r - z) - y, x * y - b * z])
        q = p + dt / 2 * k1; x, y, z = q
        k2 = np.array([s * (y - x), x * (r - z) - y, x * y - b * z])
        p = p + dt * k2
        if i > 500: pts.append((p[0], p[2]))
    P, k = fit(pts, (215, 235, 809, 789))
    fx = math.sqrt(b * (r - 1))
    eq, _ = fit(np.vstack([pts, [(fx, r - 1)]]), (215, 235, 809, 789))
    e = eq[-1]
    return f'<path d="{poly(P[::2])}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-opacity="0.85" stroke-linejoin="round"/>\n<circle cx="{e[0]:.1f}" cy="{e[1]:.1f}" r="30" fill="{RED}"/>'
L["c1-attractor"] = ("Strange attractor", "complex", lorenz())

def network():
    n, R, c = 9, 265, (512, 512)
    pos = [(c[0] + R * math.cos(2 * math.pi * i / n - math.pi / 2), c[1] + R * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    edges = [(i, (i + 1) % n) for i in range(n)] + [(0, 4), (2, 6), (3, 8), (1, 5)]
    body = "".join(f'<line x1="{pos[a][0]:.1f}" y1="{pos[a][1]:.1f}" x2="{pos[b][0]:.1f}" y2="{pos[b][1]:.1f}" stroke="{INK}" stroke-width="12"/>' for a, b in edges)
    body += "".join(f'<line x1="{c[0]}" y1="{c[1]}" x2="{pos[i][0]:.1f}" y2="{pos[i][1]:.1f}" stroke="{RED}" stroke-width="12"/>' for i in (0, 3, 6))
    body += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="40" fill="#fff" stroke="{INK}" stroke-width="14"/>' for x, y in pos)
    body += f'<circle cx="{c[0]}" cy="{c[1]}" r="58" fill="{RED}"/>'
    return body
L["c2-network"] = ("Network with a hub", "complex", network())

def reaction():
    X, Z1, Z2, Rq, E = (512, 320), (320, 590), (704, 590), (512, 590), (512, 780)
    b = f'<path d="M{X[0]-70} {X[1]+20} C {X[0]-200} {X[1]+40}, {Z1[0]-40} {Z1[1]-160}, {Z1[0]-10} {Z1[1]-72}" fill="none" stroke="{INK}" stroke-width="16" marker-end="url(#ah)"/>'
    b += f'<path d="M{Z2[0]+10} {Z2[1]-72} C {Z2[0]+40} {Z2[1]-160}, {X[0]+200} {X[1]+40}, {X[0]+82} {X[1]+20}" fill="none" stroke="{INK}" stroke-width="16" marker-end="url(#ah)"/>'
    b += f'<line x1="{Z1[0]+62}" y1="{Z1[1]}" x2="{Rq[0]-48}" y2="{Rq[1]}" stroke="{RED}" stroke-width="16"/>'
    b += f'<line x1="{Z2[0]-62}" y1="{Z2[1]}" x2="{Rq[0]+48}" y2="{Rq[1]}" stroke="{RED}" stroke-width="16"/>'
    b += f'<line x1="{Rq[0]}" y1="{Rq[1]+40}" x2="{E[0]}" y2="{E[1]-62}" stroke="{RED}" stroke-width="16" marker-end="url(#ahr)"/>'
    b += f'<rect x="{Rq[0]-34}" y="{Rq[1]-34}" width="68" height="68" rx="8" fill="{RED}"/>'
    b += f'<circle cx="{X[0]}" cy="{X[1]}" r="74" fill="#fff" stroke="{INK}" stroke-width="16"/>'
    for z in (Z1, Z2):
        b += f'<circle cx="{z[0]}" cy="{z[1]}" r="60" fill="{RED}"/>'
    b += f'<circle cx="{E[0]}" cy="{E[1]}" r="34" fill="none" stroke="{INK}" stroke-width="12"/><line x1="{E[0]-40}" y1="{E[1]+40}" x2="{E[0]+40}" y2="{E[1]-40}" stroke="{INK}" stroke-width="12"/>'
    return b
L["c3-reaction"] = ("Antithetic reaction motif", "complex", reaction())

def spiral():
    t = np.linspace(0, 5.2 * math.pi, 900)
    r = 290 * np.exp(-0.2 * t)
    pts = np.column_stack([512 + r * np.cos(t + 2.3), 512 + r * np.sin(t + 2.3) * 0.82])
    return f'<path d="{tapered(pts, 40, 8)}" fill="{INK}"/><circle cx="512" cy="512" r="30" fill="{RED}"/>'
L["c4-spiral"] = ("Converging spiral", "complex", spiral())

def bouncing():
    # Parabolic arcs, each one 0.62 times the height of the one before, jumps in red.
    x, h, ground, b = 250.0, 470.0, 726.0, ""
    hits, arcs = [], []
    first = True
    while x < 770 and h > 12:
        w = 2 * math.sqrt(h) * 4.2
        if first:
            xs = np.linspace(0, 1, 60); w0 = w / 2
            arcs.append(np.column_stack([x + w0 * xs, ground - h * (1 - xs ** 2)]))
            x += w0; first = False
        else:
            xs = np.linspace(-1, 1, 80)
            arcs.append(np.column_stack([x + w / 2 * (xs + 1), ground - h * (1 - xs ** 2)]))
            x += w
        hits.append(x); h *= 0.62
    P = np.vstack(arcs)
    b += f'<line x1="200" y1="{ground+24}" x2="824" y2="{ground+24}" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
    b += f'<path d="{poly(P)}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    for hx in hits[:-1]:
        b += f'<circle cx="{hx:.1f}" cy="{ground}" r="22" fill="{RED}"/>'
    b += f'<circle cx="250" cy="{ground-470}" r="34" fill="#fff" stroke="{INK}" stroke-width="14"/>'
    return b
L["c5-hybrid"] = ("Bouncing ball (hybrid)", "complex", bouncing())

def bifurcation():
    pts = []
    for r in np.linspace(2.7, 4.0, 700):
        x = 0.5
        for _ in range(300): x = r * x * (1 - x)
        for _ in range(70):
            x = r * x * (1 - x); pts.append((r, x))
    sx = lambda r: 225 + (r - 2.7) / 1.3 * 574
    sy = lambda x: 790 - x * 560
    d = "".join(f"M{sx(r):.0f} {sy(x):.0f}h6v6h-6z" for r, x in pts)
    q = (sx(3.0), sy(2 / 3))
    return f'<path d="{d}" fill="{INK}" fill-opacity="0.75"/><circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="28" fill="{RED}"/>'
L["c6-bifurcation"] = ("Bifurcation diagram", "complex", bifurcation())

# ---------------- Maths ----------------
def enso_loop():
    a = np.linspace(math.radians(-55), math.radians(245), 500)
    pts = np.column_stack([512 + 280 * np.cos(-a), 512 + 280 * np.sin(-a)])
    end = pts[-1]; d = pts[-1] - pts[-8]; d /= np.linalg.norm(d); n = np.array([-d[1], d[0]])
    tip = end + d * 70
    head = poly([end + n * 52, tip, end - n * 52], True)
    return f'<path d="{tapered(pts, 70, 30)}" fill="{INK}"/><path d="{head}" fill="{INK}"/><circle cx="512" cy="512" r="46" fill="{RED}"/>'
L["m1-feedback-enso"] = ("Feedback ensō", "maths", enso_loop())

def lyapunov():
    A = np.array([[-0.25, 1.0], [-1.6, -0.25]])
    # Solve A'P + PA = -I
    M = np.kron(np.eye(2), A.T) + np.kron(A.T, np.eye(2))
    P = np.linalg.solve(M, -np.eye(2).reshape(-1)).reshape(2, 2)
    w, V = np.linalg.eigh(P)
    b = ""
    sc = 300
    for lev, sw in ((1.0, 10), (0.55, 10), (0.25, 10)):
        t = np.linspace(0, 2 * math.pi, 300)
        E = (V @ np.diag(np.sqrt(lev / w)) @ np.vstack([np.cos(t), np.sin(t)])).T
        if lev == 1.0: norm = np.abs(E).max()
        E = E / norm * sc
        b += f'<path d="{poly(np.column_stack([512 + E[:, 0], 512 - E[:, 1]]), True)}" fill="none" stroke="{GREY}" stroke-width="{sw}"/>'
    x = V @ np.diag(np.sqrt(1.0 / w)) @ np.array([math.cos(2.2), math.sin(2.2)]); pts = []
    for _ in range(2600):
        pts.append(x.copy()); x = x + 0.004 * (A @ x)
    T = np.array(pts) / norm * sc
    T = np.column_stack([512 + T[:, 0], 512 - T[:, 1]])
    return b + f'<path d="{tapered(T, 34, 10)}" fill="{INK}"/><circle cx="512" cy="512" r="30" fill="{RED}"/>'
L["m2-lyapunov"] = ("Lyapunov level sets", "maths", lyapunov())

def contour():
    d = "M640 236 C 600 200, 540 214, 528 290 L 498 732 C 486 806, 428 820, 388 786"
    return (f'<ellipse cx="512" cy="512" rx="150" ry="118" fill="none" stroke="{RED}" stroke-width="22"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>'
            f'<circle cx="652" cy="246" r="30" fill="{INK}"/><circle cx="376" cy="776" r="30" fill="{INK}"/>')
L["m3-contour"] = ("Contour integral", "maths", contour())

def matrix():
    b = f'<path d="M330 250 H 260 V 774 H 330" fill="none" stroke="{INK}" stroke-width="34" stroke-linejoin="round" stroke-linecap="round"/>'
    b += f'<path d="M694 250 H 764 V 774 H 694" fill="none" stroke="{INK}" stroke-width="34" stroke-linejoin="round" stroke-linecap="round"/>'
    for i in range(3):
        for j in range(3):
            x, y = 382 + 130 * j, 382 + 130 * i
            if i == j: b += f'<circle cx="{x}" cy="{y}" r="42" fill="{RED if i == 1 else INK}"/>'
            else: b += f'<circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{GREY}" stroke-width="12"/>'
    return b
L["m4-matrix"] = ("Matrix", "maths", matrix())

def polytope():
    hexa = [(512 + 290 * math.cos(math.radians(a)), 512 + 260 * math.sin(math.radians(a))) for a in (-100, -30, 25, 85, 150, 205)]
    t = np.linspace(0, 2 * math.pi, 200)
    ex, ey, th = 205, 150, math.radians(-20)
    E = np.column_stack([512 + ex * np.cos(t) * math.cos(th) - ey * np.sin(t) * math.sin(th), 525 + ex * np.cos(t) * math.sin(th) + ey * np.sin(t) * math.cos(th)])
    b = f'<path d="{poly(hexa, True)}" fill="#fff" stroke="{INK}" stroke-width="24" stroke-linejoin="round"/>'
    b += f'<path d="{poly(E, True)}" fill="none" stroke="{RED}" stroke-width="22"/>'
    b += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{INK}"/>' for x, y in hexa)
    b += f'<circle cx="512" cy="525" r="20" fill="{RED}"/>'
    return b
L["m5-polytope"] = ("Polytope and ellipsoid", "maths", polytope())

def pareto():
    pts = [(300, 330), (380, 420), (470, 500), (580, 570), (700, 620)]
    st = [(300, 260)]
    for (x, y), (nx, ny) in zip(pts, pts[1:] + [(774, None)]):
        st += [(x, y), (nx, y)]
    shade = poly([(300, 260)] + st[1:] + [(774, 774), (300, 774)], True)
    b = f'<path d="{shade}" fill="{PALE}"/>'
    b += f'<path d="{poly(st)}" fill="none" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>'
    b += f'<path d="M260 230 V 794 H 820" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
    for i, (x, y) in enumerate(pts):
        b += f'<circle cx="{x}" cy="{y}" r="{34 if i == 2 else 26}" fill="{RED if i == 2 else INK}"/>'
    return b
L["m6-pareto"] = ("Pareto front", "maths", pareto())

# ---------------- Making tools ----------------
def seal():
    p = text_path("CB", 280, 512, 512, 800, -0.02)
    return f'<g transform="rotate(-4 512 512)"><rect x="262" y="262" width="500" height="500" rx="46" fill="{RED}"/><rect x="292" y="292" width="440" height="440" rx="30" fill="none" stroke="#fdfaf3" stroke-width="12"/><path d="{p}" fill="#fdfaf3"/></g>'
L["t1-seal"] = ("CB seal", "tools", seal())

def tiles():
    b = ""
    for i, (fill, st) in enumerate((("#e3dac6", INK), ("#f3eee2", INK), ("#ffffff", INK))):
        x, y = 250 + 70 * i, 250 + 70 * i
        b += f'<rect x="{x}" y="{y}" width="384" height="384" rx="70" fill="{fill}" stroke="{st}" stroke-width="16"/>'
    t = np.linspace(0, 1, 200)
    C = np.column_stack([440 + 300 * t, 700 - 230 * (1 - np.exp(-5 * t) * np.cos(9 * t))])
    b += f'<path d="{poly(C)}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
    b += f'<circle cx="440" cy="700" r="24" fill="{RED}"/>'
    return b
L["t2-tiles"] = ("Stacked tool tiles", "tools", tiles())

def compass():
    H = (512, 250)
    a, b2 = (350, 760), (690, 740)
    arc = f'M{a[0]-10} {a[1]+20} A 380 380 0 0 0 {b2[0]+30} {b2[1]+20}'
    r = f'<path d="M 300 812 Q 500 706 706 768" fill="none" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>'
    legs = f'<path d="M{H[0]} {H[1]} L {a[0]} {a[1]}" stroke="{INK}" stroke-width="36" stroke-linecap="round"/><path d="M{H[0]} {H[1]} L {b2[0]} {b2[1]-30}" stroke="{INK}" stroke-width="36" stroke-linecap="round"/>'
    tip = f'<path d="M{b2[0]-22} {b2[1]-50} L {b2[0]+22} {b2[1]-40} L {b2[0]+12} {b2[1]+18} Z" fill="{RED}"/>'
    hinge = f'<rect x="{H[0]-14}" y="{H[1]-90}" width="28" height="70" rx="12" fill="{INK}"/><circle cx="{H[0]}" cy="{H[1]}" r="44" fill="#fff" stroke="{INK}" stroke-width="18"/>'
    bar = f'<path d="M 440 540 Q 512 520 590 535" stroke="{INK}" stroke-width="14" fill="none"/>'
    return r + legs + tip + bar + hinge
L["t3-compass"] = ("Drafting compass", "tools", compass())

def pen():
    t = np.linspace(0, 1, 300)
    x = 220 + 400 * t
    y = 690 - 320 * (1 - np.exp(-4 * t) * np.cos(11 * t) * 1.0)
    C = np.column_stack([x, y])
    tip = C[-1]
    ang = -40
    body = f'<g transform="translate({tip[0]:.1f} {tip[1]:.1f}) rotate({ang})"><path d="M0 0 L 40 -26 L 40 26 Z" fill="{INK}"/><rect x="40" y="-30" width="250" height="60" rx="14" fill="{RED}"/><rect x="40" y="-30" width="54" height="60" fill="{INK}"/></g>'
    base = f'<path d="M210 700 H 640" stroke="{GREY}" stroke-width="10" stroke-dasharray="6 22" stroke-linecap="round"/>'
    return base + f'<path d="{tapered(C, 10, 28)}" fill="{INK}"/>' + body
L["t4-pen"] = ("Pen drawing a step response", "tools", pen())

def gear():
    n, R0, R1 = 10, 250, 310
    pts = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        for f, R in ((0.0, R0), (0.12, R0), (0.2, R1), (0.42, R1), (0.5, R0)):
            a = a0 + f * 2 * math.pi / n
            pts.append((512 + R * math.cos(a), 512 + R * math.sin(a)))
    b = f'<path d="{poly(pts, True)}" fill="{INK}"/><circle cx="512" cy="512" r="200" fill="#fdfaf3"/>'
    t = np.linspace(0, 2 * math.pi, 300)
    lc = np.column_stack([512 + 120 * np.cos(t) + 18 * np.cos(3 * t), 512 + 100 * np.sin(t)])
    b += f'<path d="{poly(lc, True)}" fill="none" stroke="{RED}" stroke-width="20"/>'
    s = np.linspace(0, 3.2 * math.pi, 300)
    rr = 120 * (1 - 0.75 * np.exp(-0.45 * s))
    sp = np.column_stack([512 + rr * np.cos(s), 512 + rr * 0.85 * np.sin(s)])
    b += f'<path d="{poly(sp)}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><circle cx="512" cy="512" r="12" fill="{INK}"/>'
    return b
L["t5-gear"] = ("Gear with a limit cycle", "tools", gear())

def block():
    S, B = (300, 430), (560, 430)
    b = f'<line x1="200" y1="{S[1]}" x2="{S[0]-50}" y2="{S[1]}" stroke="{INK}" stroke-width="18" marker-end="url(#ah)"/>'
    b += f'<line x1="{S[0]+50}" y1="{S[1]}" x2="{B[0]-110}" y2="{B[1]}" stroke="{INK}" stroke-width="18" marker-end="url(#ah)"/>'
    b += f'<line x1="{B[0]+100}" y1="{B[1]}" x2="824" y2="{B[1]}" stroke="{INK}" stroke-width="18" marker-end="url(#ah)"/>'
    b += f'<path d="M 740 {B[1]} V 680 H {S[0]} V {S[1]+58}" fill="none" stroke="{RED}" stroke-width="18" stroke-linejoin="round" marker-end="url(#ahr)"/>'
    b += f'<circle cx="740" cy="{B[1]}" r="20" fill="{RED}"/>'
    b += f'<rect x="{B[0]-100}" y="{B[1]-90}" width="200" height="180" rx="22" fill="#fff" stroke="{INK}" stroke-width="18"/>'
    t = np.linspace(0, 1, 100)
    st = np.column_stack([B[0] - 70 + 140 * t, B[1] + 50 - 100 * (1 - np.exp(-6 * t))])
    b += f'<path d="{poly(st)}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
    b += f'<circle cx="{S[0]}" cy="{S[1]}" r="50" fill="#fff" stroke="{INK}" stroke-width="18"/>'
    b += f'<path d="M{S[0]-22} {S[1]-8} h28 M{S[0]-8} {S[1]-22} v28" stroke="{INK}" stroke-width="10"/><path d="M{S[0]-16} {S[1]+26} h24" stroke="{RED}" stroke-width="10"/>'
    return b
L["t6-loop"] = ("Feedback loop diagram", "tools", block())


# ---------------- Round 2 ----------------
def matrix_curve():
    # A trajectory (cubic curve) into a red equilibrium; matrices sit on it and shrink.
    P0, P1, P2, P3 = np.array([215, 740]), np.array([300, 160]), np.array([640, 230]), np.array([790, 600])
    t = np.linspace(0, 1, 500)[:, None]
    C = (1 - t) ** 3 * P0 + 3 * (1 - t) ** 2 * t * P1 + 3 * (1 - t) * t ** 2 * P2 + t ** 3 * P3
    b = f'<path d="{tapered(C, 34, 14)}" fill="{INK}"/>'
    end = C[-1]
    for f, size in ((0.2, 150), (0.52, 122), (0.8, 96)):
        x, y = C[int(f * (len(C) - 1))]
        h = size; w = size * 0.92; cx, cy = x, y
        sw = max(9, size * 0.085)
        b += f'<rect x="{cx-w/2-10:.1f}" y="{cy-h/2-10:.1f}" width="{w+20:.1f}" height="{h+20:.1f}" rx="{size*0.14:.1f}" fill="#fbf7ee"/>'
        for sgn in (-1, 1):
            xe = cx + sgn * w / 2; xi = xe - sgn * w * 0.2
            b += f'<path d="M{xi:.1f} {cy-h/2:.1f} H{xe:.1f} V{cy+h/2:.1f} H{xi:.1f}" fill="none" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round"/>'
        for i2 in range(2):
            for j2 in range(2):
                px, py = cx + (j2 - 0.5) * w * 0.44, cy + (i2 - 0.5) * h * 0.44
                b += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{size*0.105:.1f}" fill="{INK if i2 == j2 else GREY}"/>'
    b += f'<circle cx="{end[0]:.1f}" cy="{end[1]:.1f}" r="36" fill="{RED}"/>'
    return b
L["m7-matrix-curve"] = ("Matrices along a trajectory", "maths", matrix_curve())

def multilayer():
    # Three tilted planes, each with a small graph; dashed links join the copies of a node.
    layers = [712, 512, 312]
    def P(u, v, y0):  # plane coords (u, v in [-1, 1]) -> picture
        return (512 + 215 * u + 70 * v, y0 + 44 * v)
    nodes = [(-0.7, -0.3), (-0.1, -0.8), (0.55, -0.4), (0.3, 0.6), (-0.5, 0.65)]
    E = [[(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [(0, 2), (1, 3), (3, 4), (0, 1)], [(0, 3), (1, 2), (2, 4), (1, 4)]]
    b = ""
    for li, y0 in enumerate(layers):
        corners = [P(-1.25, -1.25, y0), P(1.25, -1.25, y0), P(1.25, 1.25, y0), P(-1.25, 1.25, y0)]
        b += f'<path d="{poly(corners, True)}" fill="#fdfaf3" fill-opacity="0.9" stroke="{GREY}" stroke-width="7" stroke-linejoin="round"/>'
        for a, c in E[li]:
            p, q = P(*nodes[a], y0), P(*nodes[c], y0)
            b += f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{INK}" stroke-width="8"/>'
        for k, n in enumerate(nodes):
            p = P(*n, y0)
            red = k in (0, 3)
            b += f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="22" ry="16" fill="{RED if red else "#fff"}" stroke="{RED if red else INK}" stroke-width="7"/>'
    lk = ""
    for k in (0, 3):
        for a, c in ((0, 1), (1, 2)):
            p, q = P(*nodes[k], layers[a]), P(*nodes[k], layers[c])
            lk += f'<line x1="{p[0]:.1f}" y1="{p[1]-18:.1f}" x2="{q[0]:.1f}" y2="{q[1]+18:.1f}" stroke="{RED}" stroke-width="8" stroke-dasharray="16 12" stroke-linecap="round"/>'
    return b + lk
L["c7-multilayer"] = ("Multilayer network", "complex", multilayer())

def interaction():
    # A general interaction graph: activations (arrow) and inhibitions (bar).
    N = {"a": (330, 330), "b": (694, 330), "c": (512, 520), "d": (320, 712), "e": (704, 712)}
    r = 54
    def edge(u, v, kind, red=False, bend=0):
        (x1, y1), (x2, y2) = N[u], N[v]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1; L_ = math.hypot(dx, dy)
        cx, cy = mx - dy / L_ * bend, my + dx / L_ * bend
        def toward(px, py, qx, qy, d):
            vx, vy = qx - px, qy - py; n = math.hypot(vx, vy); return px + vx / n * d, py + vy / n * d
        sx, sy = toward(x1, y1, cx, cy, r + 10)
        ex, ey = toward(x2, y2, cx, cy, r + (26 if kind == "act" else 18))
        col = RED if red else INK
        mk = ("a3r" if red else "a3") if kind == "act" else ("i3r" if red else "i3")
        return f'<path d="M{sx:.1f} {sy:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round" marker-end="url(#{mk})"/>'
    b = edge("a", "b", "act", bend=-30)
    b += edge("a", "c", "act") + edge("b", "c", "inh")
    b += edge("c", "d", "inh") + edge("c", "e", "act", red=True)
    b += edge("d", "e", "act", bend=40) + edge("d", "a", "act", bend=-50)
    b += edge("e", "b", "inh", red=True, bend=50)
    for k, (x, y) in N.items():
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED if k == "e" else "#fff"}" stroke="{RED if k in ("c", "e") else INK}" stroke-width="16"/>'
    return b
L["c8-interaction"] = ("Interaction network", "complex", interaction())


# ---------------- Seal variants (softer than full red) ----------------
def seal_v(fill, fg, line=None, solid=True, dot=None):
    p = text_path("CB", 280, 512, 512, 800, -0.02)
    g = '<g transform="rotate(-4 512 512)">'
    if solid:
        g += f'<rect x="262" y="262" width="500" height="500" rx="46" fill="{fill}"/>'
    else:
        g += f'<rect x="270" y="270" width="484" height="484" rx="42" fill="none" stroke="{fill}" stroke-width="18"/>'
    if line:
        g += f'<rect x="292" y="292" width="440" height="440" rx="30" fill="none" stroke="{line}" stroke-width="10"/>'
    g += f'<path d="{p}" fill="{fg}"/>'
    if dot:
        g += f'<circle cx="690" cy="690" r="30" fill="{dot}"/>'
    return g + '</g>'
L["t1b-seal-ink"] = ("CB seal, ink", "seal", seal_v(INK, "#fdfaf3", "#fdfaf3", dot=RED))
L["t1c-seal-brick"] = ("CB seal, muted brick", "seal", seal_v("#9c4a3c", "#fbf3e6", "#fbf3e6"))
L["t1d-seal-wine"] = ("CB seal, deep wine", "seal", seal_v("#6e2a33", "#f6ecdc", "#f6ecdc"))
L["t1e-seal-indigo"] = ("CB seal, indigo", "seal", seal_v("#2e3d58", "#f6f0e2", "#f6f0e2", dot="#c0262d"))
L["t1f-seal-outline"] = ("CB seal, red outline only", "seal", seal_v(RED, RED, None, solid=False))
L["t1g-seal-ink-outline"] = ("CB seal, ink with red stamp", "seal", seal_v(INK, INK, None, solid=False, dot=RED))

os.makedirs(OUT, exist_ok=True)
import json
meta = []
for key, (title, group, body) in L.items():
    open(os.path.join(OUT, key + ".svg"), "w").write(svg(body))
    meta.append({"key": key, "title": title, "group": group})
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
print(len(meta), "logos")
