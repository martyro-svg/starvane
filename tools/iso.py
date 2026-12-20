"""
Starvane isometric art toolkit (v3 — "rune-tech Vikings": Clash of Clans meets Civilization, with a sci-fi glow).

Chunky cartoon proportions + thick outlines (CoC) with rich material textures (Civ):
dark timber, slate stone, turf and shingle roofs, riveted starsteel —
lit by glowing cyan rune circuits, aether crystals and floating sky ships.
Everything is plain SVG so it stays sharp on any screen.

Grid: 1 tile = 64 x 32 px (2:1 isometric). Heights (z) in px.
Light comes from the top-left: top faces lightest, left walls mid, right walls darkest.
"""
import itertools
import math
import random

TW, TH = 64, 32
OUT = "#1E1A26"   # deep ink outline with a cool tint (never pure black)
OW = 2.0          # outline width

PAL = {
    "stone":    "#B8BCC2", "stone_dk": "#7D838C", "stone_bl": "#8FA0B8",
    "plaster":  "#E9DFC9", "timber":   "#5B3A26", "wood":     "#B97A45", "wood_lt": "#D9A066",
    "roof_red": "#B5432E", "roof_blue": "#3A63A8", "thatch":  "#D9A845", "slate":   "#4E5A72",
    "gold":     "#FFC93C", "gold_dk":  "#D18A12",
    "banner_b": "#2F63D6", "banner_r": "#D8342F",
    "grass":    "#6EC255", "grass_dk": "#3F8F45", "grass_lt": "#A3E07C",
    "dirt":     "#C99A62", "dirt_dk":  "#A3743F", "cobble":   "#D8C9A8",
    "cliff":    "#8E8C9A", "cliff_dk": "#646678", "cliff_dkr": "#3E4156",
    "water":    "#58C6F2", "water_lt": "#BFF0FF",
    "leaf":     "#4FAE3A", "leaf_dk":  "#2F7D2A", "pine":     "#2E8B4E", "pine_dk":  "#1D5E37",
    "window":   "#FFD36B", "window_dk": "#3B2A4A",
    "flame":    "#FF9F2E", "crop":     "#F2C14E",
    # rune-tech additions
    "dtimber":  "#5B3A26", "slate_st": "#8C97A6", "steel":    "#7E8C9E", "steel_lt": "#B9C6D6", "steel_dk": "#4A5566",
    "turf":     "#6FB548", "shingle":  "#6B4A35", "rune":     "#4FF3FF", "rune_dk":  "#0FA3C4", "aether":   "#9D7BFF",
    "bronze":   "#D99A3D",
}

# ------------------------------------------------------------------ helpers
_ids = itertools.count(1)
_defs = {}          # key -> svg def string (shared gradients)


def uid(prefix):
    return f"{prefix}{next(_ids)}"


def reset_defs():
    _defs.clear()


def defs():
    return "<defs>" + "".join(_defs.values()) + "</defs>"


def shade(hex_color, f):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if f >= 0:
        r, g, b = (int(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (int(c * (1 + f)) for c in (r, g, b))
    return "#%02X%02X%02X" % (r, g, b)


def grad(color, kind):
    """Shared gradient for a material colour. kind: top | left | right | cyl | roofl | roofr."""
    key = f"{kind}_{color.lstrip('#')}"
    if key not in _defs:
        if kind == "top":
            stops, xy = [(0, shade(color, 0.28)), (1, shade(color, 0.05))], 'x1="0" y1="0" x2="1" y2="1"'
        elif kind == "left":
            stops, xy = [(0, shade(color, 0.08)), (1, shade(color, -0.22))], 'x1="0" y1="0" x2="0" y2="1"'
        elif kind == "right":
            stops, xy = [(0, shade(color, -0.22)), (1, shade(color, -0.45))], 'x1="0" y1="0" x2="0" y2="1"'
        elif kind == "roofl":
            stops, xy = [(0, shade(color, 0.18)), (1, shade(color, -0.12))], 'x1="0" y1="0" x2="0" y2="1"'
        elif kind == "roofr":
            stops, xy = [(0, shade(color, -0.18)), (1, shade(color, -0.42))], 'x1="0" y1="0" x2="0" y2="1"'
        elif kind == "cyl":
            stops, xy = [(0, shade(color, -0.05)), (0.35, shade(color, 0.25)), (0.7, shade(color, -0.1)),
                         (1, shade(color, -0.45))], 'x1="0" y1="0" x2="1" y2="0"'
        else:
            raise ValueError(kind)
        s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        _defs[key] = f'<linearGradient id="{key}" {xy}>{s}</linearGradient>'
    return f"url(#{key})"


def P(gx, gy, z=0):
    return ((gx - gy) * TW / 2, (gx + gy) * TH / 2 - z)


def fmt(points):
    return " ".join("%.1f,%.1f" % p for p in points)


def poly(points, fill, stroke=OUT, sw=OW, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return f'<polygon points="{fmt(points)}" fill="{fill}"{s} {extra}/>'


def line(a, b, color=OUT, w=1.0, op=1.0, extra=""):
    return (f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{color}" '
            f'stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" {extra}/>')


def path(d, fill="none", stroke=OUT, sw=OW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{st} {extra}/>'


# ------------------------------------------------------------------ faces
class Face:
    """A vertical wall face. Map (u in grid units along the wall, v in px up) -> screen."""

    def __init__(self, gx, gy, w, d, z, side):
        self.side, self.z = side, z
        if side == "L":   # front-left face, y = gy + d, runs along x
            self.o, self.len = P(gx, gy + d, z), w
            self.ux, self.uy = TW / 2, TH / 2
        else:             # front-right face, x = gx + w, runs along y
            self.o, self.len = P(gx + w, gy, z), d
            self.ux, self.uy = -TW / 2, TH / 2

    def at(self, u, v):
        return (self.o[0] + u * self.ux, self.o[1] + u * self.uy - v)

    def quad(self, u0, u1, v0, v1):
        return [self.at(u0, v0), self.at(u1, v0), self.at(u1, v1), self.at(u0, v1)]


def stone_texture(face, h, rnd, base, course=9.0, block=0.34):
    """Stone courses with staggered joints and a few lighter/darker stones."""
    s = ""
    rows = int(h // course)
    for r in range(rows + 1):
        v0, v1 = r * course, min((r + 1) * course, h)
        if v1 - v0 < 2:
            continue
        off = (block / 2) if r % 2 else 0
        u = -off
        while u < face.len:
            u0, u1 = max(u, 0), min(u + block, face.len)
            if rnd.random() < 0.28 and u1 - u0 > 0.08:
                f = rnd.choice([0.12, -0.1, 0.06])
                s += poly(face.quad(u0 + 0.02, u1 - 0.02, v0 + 1, v1 - 1), shade(base, f), None, 0,
                          'opacity="0.55"')
            if u > 0:
                s += line(face.at(u, v0), face.at(u, v1), OUT, 0.8, 0.35)
            u += block
        if r > 0:
            s += line(face.at(0, v0), face.at(face.len, v0), OUT, 0.8, 0.35)
    return s


def plank_texture(face, h, spacing=0.18):
    s = ""
    u = spacing
    while u < face.len - 0.02:
        s += line(face.at(u, 0), face.at(u, h), OUT, 0.8, 0.3)
        u += spacing
    return s


def timber_frame(face, h, color=PAL["timber"]):
    """Half-timbered beams (Tudor style) over plaster."""
    s = ""
    bw = 0.07
    for u in (0, face.len / 2, face.len):
        u0, u1 = max(u - bw / 2, 0), min(u + bw / 2, face.len)
        s += poly(face.quad(u0, u1, 0, h), color, OUT, 1.0)
    s += poly(face.quad(0, face.len, h * 0.48, h * 0.48 + 3.5), color, OUT, 1.0)
    s += poly(face.quad(0, face.len, h - 3.5, h), color, OUT, 1.0)
    # diagonal braces
    s += line(face.at(0.08, h * 0.05), face.at(face.len / 2 - 0.08, h * 0.45), color, 3.2)
    return s


def wall_box(gx, gy, w, d, h, mat, color, z=0, seed=1, top=True, top_color=None):
    """Box with textured walls. mat: stone | plaster | wood | plain."""
    rnd = random.Random(seed)
    L, R = Face(gx, gy, w, d, z, "L"), Face(gx, gy, w, d, z, "R")
    s = poly(L.quad(0, w, 0, h), grad(color, "left"))
    s += poly(R.quad(0, d, 0, h), grad(color, "right"))
    if mat == "stone":
        s += stone_texture(L, h, rnd, color) + stone_texture(R, h, rnd, shade(color, -0.25))
    elif mat == "wood":
        s += plank_texture(L, h) + plank_texture(R, h)
    elif mat == "plaster":
        s += timber_frame(L, h) + timber_frame(R, h, shade(PAL["timber"], -0.25))
    # ambient occlusion at the ground
    s += poly(L.quad(0, w, 0, 5), "#000000", None, 0, 'opacity="0.12"')
    s += poly(R.quad(0, d, 0, 5), "#000000", None, 0, 'opacity="0.15"')
    if top:
        tc = top_color or color
        s += poly([P(gx, gy, z + h), P(gx + w, gy, z + h), P(gx + w, gy + d, z + h), P(gx, gy + d, z + h)],
                  grad(tc, "top"))
        # edge highlight
        s += line(P(gx, gy + d, z + h), P(gx + w, gy + d, z + h), "#FFFFFF", 1.4, 0.45)
    return s


def roof_gable(gx, gy, w, d, z, rise, color, kind="tile", over=0.14, seed=3):
    """Gable roof (ridge along x). kind: tile | thatch | slate."""
    gx, gy, w, d = gx - over, gy - over, w + 2 * over, d + 2 * over
    zr = z + rise
    ridgeL, ridgeR = P(gx, gy + d / 2, zr), P(gx + w, gy + d / 2, zr)
    eaveFL, eaveFR = P(gx, gy + d, z), P(gx + w, gy + d, z)
    eaveBR = P(gx + w, gy, z)
    front = [eaveFL, eaveFR, ridgeR, ridgeL]
    gable = [eaveBR, eaveFR, ridgeR]
    back = [P(gx, gy, z), eaveBR, ridgeR, ridgeL]
    s = poly(back, grad(color, "roofl"))
    gable_col = {"slate": PAL["stone"], "steel": PAL["steel_dk"], "shingle": PAL["dtimber"], "turf": PAL["dtimber"]}.get(kind, PAL["plaster"])
    s += poly(gable, grad(gable_col, "right"))
    if kind in ("shingle", "turf", "steel"):
        # a glowing rune disc on the gable end
        gx_c = (eaveBR[0] + eaveFR[0] + ridgeR[0]) / 3
        gy_c = (eaveBR[1] + eaveFR[1] + ridgeR[1]) / 3
        s += f'<circle cx="{gx_c:.1f}" cy="{gy_c:.1f}" r="5.5" fill="{PAL["rune_dk"]}" stroke="{OUT}" stroke-width="1.4"/>'
        s += f'<circle cx="{gx_c:.1f}" cy="{gy_c:.1f}" r="3" fill="{PAL["rune"]}" class="rglow"/>'
    s += poly(front, grad(color, "roofl"))
    s += roof_texture(front, kind, color, seed)
    if kind == "turf":
        s += turf_tufts(front, seed)
    # ridge cap + eave shadow
    s += line(ridgeL, ridgeR, shade(color, -0.35), 5)
    s += line(ridgeL, ridgeR, shade(color, 0.25) if kind != "steel" else PAL["rune"], 2, 1, 'class="rglow"' if kind == "steel" else "")
    s += line(eaveFL, eaveFR, "#000000", 2, 0.18)
    if kind in ("shingle", "turf", "steel"):
        s += dragon_horns(ridgeR, 1.0, 1.2)
        s += dragon_horns(ridgeL, -1.0, 1.2)
    return s


def turf_tufts(q, seed):
    rnd = random.Random(seed + 77)
    eL, eR, rR, rL = q
    s = ""
    for _ in range(14):
        t, u = rnd.uniform(0.1, 0.9), rnd.uniform(0.05, 0.95)
        a = (eL[0] + (eR[0] - eL[0]) * u, eL[1] + (eR[1] - eL[1]) * u)
        b = (rL[0] + (rR[0] - rL[0]) * u, rL[1] + (rR[1] - rL[1]) * u)
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        s += path(f"M{x - 3:.1f},{y:.1f} L{x - 1:.1f},{y - 5:.1f} M{x:.1f},{y:.1f} L{x + 1:.1f},{y - 6:.1f} M{x + 3:.1f},{y:.1f} L{x + 3.5:.1f},{y - 4:.1f}",
                  "none", PAL["grass_dk"], 1.3)
        if rnd.random() < 0.25:
            s += f'<circle cx="{x:.1f}" cy="{y - 2:.1f}" r="1.8" fill="{rnd.choice(["#FFFFFF", "#FFE15A", "#B98CFF"])}"/>'
    # grass fringe hanging over the eave
    d = f"M{eL[0]:.1f},{eL[1]:.1f}"
    n = 10
    for k in range(1, n + 1):
        x = eL[0] + (eR[0] - eL[0]) * k / n
        y = eL[1] + (eR[1] - eL[1]) * k / n
        px, py = eL[0] + (eR[0] - eL[0]) * (k - 0.5) / n, eL[1] + (eR[1] - eL[1]) * (k - 0.5) / n
        d += f" Q{px:.1f},{py + 6:.1f} {x:.1f},{y:.1f}"
    s += path(d, PAL["grass_dk"], OUT, 1.4)
    return s


def dragon_horns(p, dirn=1.0, s_=1.0):
    """Crossed, carved dragon-head gable horns (classic Norse longhouse), tipped with a rune light."""
    x, y = p
    k = dirn * s_
    d = f"M{x:.1f},{y + 2:.1f} Q{x + 4 * k:.1f},{y - 10 * s_:.1f} {x + 12 * k:.1f},{y - 14 * s_:.1f} Q{x + 16 * k:.1f},{y - 15 * s_:.1f} {x + 15 * k:.1f},{y - 10 * s_:.1f} L{x + 9 * k:.1f},{y - 9 * s_:.1f} Q{x + 5 * k:.1f},{y - 5 * s_:.1f} {x + 3 * k:.1f},{y + 3:.1f} Z"
    s = path(d, grad(PAL["dtimber"], "roofl"), OUT, 1.6)
    s += f'<circle cx="{x + 12.5 * k:.1f}" cy="{y - 12 * s_:.1f}" r="1.7" fill="{PAL["rune"]}" class="rglow"/>'
    d2 = f"M{x:.1f},{y + 2:.1f} Q{x - 3 * k:.1f},{y - 8 * s_:.1f} {x - 8 * k:.1f},{y - 12 * s_:.1f} L{x - 6 * k:.1f},{y - 6 * s_:.1f} Q{x - 3 * k:.1f},{y - 3 * s_:.1f} {x - 2 * k:.1f},{y + 3:.1f} Z"
    s += path(d2, grad(PAL["dtimber"], "roofl"), OUT, 1.4)
    return s


def roof_texture(q, kind, color, seed):
    """Rows across a roof plane quad [eaveL, eaveR, ridgeR, ridgeL]."""
    rnd = random.Random(seed)
    eL, eR, rR, rL = q
    s = ""
    rows = {"thatch": 7, "turf": 5, "shingle": 7, "steel": 5}.get(kind, 6)
    for i in range(1, rows):
        t = i / rows
        a = (eL[0] + (rL[0] - eL[0]) * t, eL[1] + (rL[1] - eL[1]) * t)
        b = (eR[0] + (rR[0] - eR[0]) * t, eR[1] + (rR[1] - eR[1]) * t)
        if kind in ("shingle", "turf"):
            n = 8
            dpath = f"M{a[0]:.1f},{a[1]:.1f}"
            for k in range(1, n + 1):
                x = a[0] + (b[0] - a[0]) * k / n
                y = a[1] + (b[1] - a[1]) * k / n
                dpath += f" Q{x - (b[0] - a[0]) / n / 2:.1f},{y - (b[1] - a[1]) / n / 2 + 4:.1f} {x:.1f},{y:.1f}"
            s += path(dpath, "none", shade(color, -0.4), 1.1, 'opacity="0.65"')
            continue
        if kind == "steel":
            s += line(a, b, shade(color, -0.35), 1.1, 0.55)
            if i in (2, 4):
                s += line(a, b, PAL["rune"], 1.4, 0.9, 'class="rglow"')
            for k in range(1, 6):
                tk = k / 6
                px, py = a[0] + (b[0] - a[0]) * tk, a[1] + (b[1] - a[1]) * tk
                s += f'<circle cx="{px:.1f}" cy="{py + 2:.1f}" r="0.9" fill="{PAL["steel_lt"]}"/>'
            continue
        if kind == "thatch":
            # wavy straw rows
            n = 9
            dpath = f"M{a[0]:.1f},{a[1]:.1f}"
            for k in range(1, n + 1):
                x = a[0] + (b[0] - a[0]) * k / n
                y = a[1] + (b[1] - a[1]) * k / n
                dpath += f" Q{x - (b[0] - a[0]) / n / 2:.1f},{y - (b[1] - a[1]) / n / 2 + 3:.1f} {x:.1f},{y:.1f}"
            s += path(dpath, "none", shade(color, -0.35), 1.1, 'opacity="0.7"')
        else:
            s += line(a, b, shade(color, -0.4), 1.2, 0.6)
            # tile joints, staggered
            n = 7
            for k in range(n):
                tk = (k + (0.5 if i % 2 else 0)) / n
                if tk <= 0 or tk >= 1:
                    continue
                pa = (a[0] + (b[0] - a[0]) * tk, a[1] + (b[1] - a[1]) * tk)
                t2 = (i - 1) / rows
                pb0 = (eL[0] + (rL[0] - eL[0]) * t2, eL[1] + (rL[1] - eL[1]) * t2)
                pb1 = (eR[0] + (rR[0] - eR[0]) * t2, eR[1] + (rR[1] - eR[1]) * t2)
                pb = (pb0[0] + (pb1[0] - pb0[0]) * tk, pb0[1] + (pb1[1] - pb0[1]) * tk)
                s += line(pa, pb, shade(color, -0.4), 0.9, 0.45)
        if kind == "thatch" and rnd.random() < 0.5:
            pass
    # top highlight band
    return s


def ellipse_r(r):
    return r * math.sqrt(2) * TW / 2, r * math.sqrt(2) * TH / 2


def cylinder(cx, cy, r, h, color, z=0, mat="plain", cap=True, seed=5):
    rx, ry = ellipse_r(r)
    x, yb = P(cx, cy, z)
    yt = yb - h
    s = path(f"M{x - rx:.1f},{yt:.1f} L{x - rx:.1f},{yb:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{yb:.1f} "
             f"L{x + rx:.1f},{yt:.1f} Z", grad(color, "cyl"))
    if mat == "stone":
        rnd = random.Random(seed)
        course = 9
        for k in range(1, int(h // course) + 1):
            yy = yb - k * course
            if yy <= yt + 2:
                break
            s += path(f"M{x - rx:.1f},{yy:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{yy:.1f}", "none", OUT, 0.8,
                      'opacity="0.35"')
            for j in range(5):
                ang = math.pi * (j + (0.5 if k % 2 else 0) + 0.5) / 5.5
                jx = x - rx * math.cos(ang)
                jy = yy + ry * math.sin(ang)
                s += line((jx, jy), (jx, jy + course), OUT, 0.8, 0.3)
    elif mat == "wood":
        for j in range(1, 6):
            jx = x - rx + 2 * rx * j / 6
            s += line((jx, yt + ry * 0.3), (jx, yb + ry * math.sin(math.acos(max(-1, min(1, (jx - x) / rx))))),
                      OUT, 0.8, 0.3)
    s += path(f"M{x - rx:.1f},{yb - 5:.1f} L{x - rx:.1f},{yb:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{yb:.1f} "
              f"L{x + rx:.1f},{yb - 5:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x - rx:.1f},{yb - 5:.1f} Z",
              "#000000", None, 0, 'opacity="0.13"')
    if cap:
        s += f'<ellipse cx="{x:.1f}" cy="{yt:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{grad(color, "top")}" stroke="{OUT}" stroke-width="{OW}"/>'
    return s


def cone_roof(cx, cy, r, z, h, color, over=0.12):
    rx, ry = ellipse_r(r + over)
    x, y = P(cx, cy, z)
    s = path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f} L{x:.1f},{y - h:.1f} Z",
             grad(color, "cyl"))
    # tile rings
    for k in range(1, 5):
        t = k / 5
        rxx, ryy = rx * (1 - t), ry * (1 - t)
        yy = y - h * t
        s += path(f"M{x - rxx:.1f},{yy:.1f} A{rxx:.1f},{ryy:.1f} 0 0 0 {x + rxx:.1f},{yy:.1f}", "none",
                  shade(color, -0.4), 1.1, 'opacity="0.55"')
    s += line((x - rx * 0.45, y - h * 0.1), (x - 2, y - h * 0.9), "#FFFFFF", 2, 0.35)
    return s


def arched_window(face, u, v, wu=0.22, hv=12, lit=True, rune=False):
    """Arched window with wooden frame on a wall face. rune=True: cold cyan rune-light instead of warm lamplight."""
    q = face.quad(u, u + wu, v, v + hv * 0.7)
    top_mid = face.at(u + wu / 2, v + hv)
    a, b = q[3], q[2]
    d = (f"M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f} L{b[0]:.1f},{b[1]:.1f} "
         f"Q{top_mid[0] + (b[0] - a[0]) * 0.15:.1f},{top_mid[1] - 2:.1f} {a[0]:.1f},{a[1]:.1f} Z")
    fill = (PAL["rune"] if rune else PAL["window"]) if lit else PAL["window_dk"]
    s = path(d, PAL["timber"], OUT, 2.6)
    s += path(d, fill, None, 0, f'class="{"win rwin" if rune else "win"}"')
    mid0, mid1 = face.at(u + wu / 2, v), face.at(u + wu / 2, v + hv * 0.85)
    s += line(mid0, mid1, PAL["timber"], 1.6)
    s += path(d, "none", OUT, 1.2)
    return s


def door(face, u, wu=0.3, hv=18):
    q = face.quad(u, u + wu, 0, hv * 0.72)
    top_mid = face.at(u + wu / 2, hv)
    d = (f"M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f} L{q[2][0]:.1f},{q[2][1]:.1f} "
         f"Q{top_mid[0]:.1f},{top_mid[1] - 3:.1f} {q[3][0]:.1f},{q[3][1]:.1f} Z")
    s = path(d, shade(PAL["wood"], -0.15), OUT, 2)
    for k in (0.33, 0.66):
        s += line(face.at(u + wu * k, 0), face.at(u + wu * k, hv * 0.8), OUT, 0.8, 0.45)
    s += f'<circle cx="{face.at(u + wu * 0.78, hv * 0.35)[0]:.1f}" cy="{face.at(u + wu * 0.78, hv * 0.35)[1]:.1f}" r="1.6" fill="{PAL["gold"]}"/>'
    return s


def banner(x, y, color=PAL["banner_b"], h=34, size=1.0):
    """Pole with a waving banner and a gold star emblem."""
    s = line((x, y), (x, y - h), OUT, 3.6) + line((x, y), (x, y - h), PAL["wood_lt"], 1.8)
    s += f'<circle cx="{x:.1f}" cy="{y - h - 2:.1f}" r="3" fill="{PAL["gold"]}" stroke="{OUT}" stroke-width="1.2"/>'
    fw, fh = 22 * size, 15 * size
    s += (f'<g class="flag" style="transform-origin:{x:.1f}px {y - h + 2:.1f}px">'
          f'<path d="M{x:.1f},{y - h + 2:.1f} Q{x + fw * 0.5:.1f},{y - h - 2:.1f} {x + fw:.1f},{y - h + 3:.1f} '
          f'L{x + fw - 4:.1f},{y - h + 2 + fh / 2:.1f} L{x + fw:.1f},{y - h + 2 + fh:.1f} '
          f'Q{x + fw * 0.5:.1f},{y - h + fh - 3:.1f} {x:.1f},{y - h + 2 + fh:.1f} Z" fill="{color}" stroke="{OUT}" stroke-width="1.6"/>'
          f'<path transform="translate({x + fw * 0.42:.1f},{y - h + 2 + fh / 2:.1f}) scale({0.5 * size})" '
          f'd="M0,-8 L2.4,-2.4 L8,0 L2.4,2.4 L0,8 L-2.4,2.4 L-8,0 L-2.4,-2.4 Z" fill="{PAL["gold"]}"/></g>')
    return s


def ground_shadow(gx, gy, w, d, pad=0.12):
    return poly([P(gx - pad, gy - pad), P(gx + w + pad, gy - pad), P(gx + w + pad, gy + d + pad),
                 P(gx - pad, gy + d + pad)], "#1E3A12", None, 0, 'opacity="0.22" class="gshadow"')


def flame(x, y, s=1.0, rune=False):
    glow, body, core = ("#4FF3FF", "#2FC8F0", "#E6FFFF") if rune else ("#FFB347", PAL["flame"], "#FFF0A0")
    return (f'<g class="flicker" transform="translate({x:.1f},{y:.1f}) scale({s})">'
            f'<circle r="20" fill="{glow}" opacity="0.25" class="lampglow"/>'
            f'<path d="M0,6 C-11,2 -9,-10 -2,-20 C-1,-11 5,-10 4,-18 C12,-9 12,3 0,6 Z" fill="{body}" stroke="{OUT}" stroke-width="1.4"/>'
            f'<path d="M0,4 C-5,2 -4,-5 0,-10 C1,-5 5,-4 0,4 Z" fill="{core}"/></g>')


def svg_doc(body, w, h, minx, miny, title=""):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx:.0f} {miny:.0f} {w:.0f} {h:.0f}" '
            f'width="{w:.0f}" height="{h:.0f}">{t}{defs()}{body}</svg>')


# ------------------------------------------------------------------ rune-tech details
RUNES = ["M-3,4 V-4 L3,-1 L-3,2", "M-3,-4 V4 M-3,-1 L3,-4 M-3,2 L3,-1", "M0,-4 V4 M0,-4 L3,-1 M0,-1 L-3,-4",
         "M-3,4 L0,-4 L3,4 M-2,1 H2", "M-3,-4 L3,4 M3,-4 L-3,4", "M0,-4 V4 M-3,-1 L0,-4 L3,-1", "M-3,4 V-4 L0,0 L3,-4 V4"]


def rune_glyph(x, y, i=0, s_=1.0, color=None, cls="rglow"):
    c = color or PAL["rune"]
    return (f'<path transform="translate({x:.1f},{y:.1f}) scale({s_})" d="{RUNES[i % len(RUNES)]}" fill="none" stroke="{c}" '
            f'stroke-width="{1.6 / s_:.2f}" stroke-linecap="round" stroke-linejoin="round" class="{cls}"/>')


def rune_strip(face, v, u0=0.05, u1=None, n=None, seed=0):
    """A glowing rune band carved along a wall face at height v."""
    u1 = face.len - 0.05 if u1 is None else u1
    s = poly(face.quad(u0, u1, v - 3, v + 3), PAL["steel_dk"], OUT, 1.2)
    s += line(face.at(u0 + 0.02, v), face.at(u1 - 0.02, v), PAL["rune"], 1.2, 0.55, 'class="rglow"')
    n = n or max(2, int((u1 - u0) / 0.32))
    for k in range(n):
        u = u0 + (u1 - u0) * (k + 0.5) / n
        x, y = face.at(u, v)
        s += rune_glyph(x, y, seed + k, 0.55)
    return s


def crystal(x, y, s_=1.0, color=None, cls="crystal"):
    """A floating aether crystal with halo."""
    c = color or PAL["rune"]
    return (f'<g class="{cls}" transform="translate({x:.1f},{y:.1f}) scale({s_})">'
            f'<circle r="16" fill="{c}" opacity="0.28"/>'
            f'<path d="M0,-14 L6,-2 L0,12 L-6,-2 Z" fill="{c}" stroke="{OUT}" stroke-width="1.6"/>'
            f'<path d="M0,-14 L6,-2 L0,0 Z" fill="#FFFFFF" opacity=".55"/>'
            f'<path d="M0,12 L-6,-2 L0,0 Z" fill="#000" opacity=".18"/></g>')


def round_shield(x, y, r=6, color=PAL["banner_r"]):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="{OUT}" stroke-width="1.4"/>'
            f'<path d="M{x - r * 0.7:.1f},{y:.1f} H{x + r * 0.7:.1f} M{x:.1f},{y - r * 0.7:.1f} V{y + r * 0.7:.1f}" stroke="{PAL["steel_lt"]}" stroke-width="1.2"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.3:.1f}" fill="{PAL["steel_lt"]}" stroke="{OUT}" stroke-width="0.8"/>')
