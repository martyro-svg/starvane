"""Age IV (eras 16–20) research buildings: obsidian, dragon scales, gold, ember light and dragonglass."""
import random

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, cylinder, cone_roof,
                 ground_shadow, ellipse_r, crystal, flame)
import buildings as B
from buildings_ages import dome
from age4 import (OBS, OBS_DK, OBS_LT, SCALE, SCALE_DK, JADE, GOLD, EMBER, DGLASS,
                  obsidian_wall, ember_window, scale_roof, brazier, dragon_statue, float_glass)

C = PAL


def _yard(gx, gy, col, seed, specks):
    """Basalt flagstone yard with an ember edge (Age IV ground plate)."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], col, OUT, 1.4)
    a, b, c = P(gx + 0.06, gy + 1.94), P(gx + 1.94, gy + 1.94), P(gx + 1.94, gy + 0.06)
    s += path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}", "none", EMBER, 1.6, 'class="rglow"')
    rnd = random.Random(seed)
    for _ in range(12):
        x, y = P(gx + rnd.uniform(0.2, 1.8), gy + rnd.uniform(0.2, 1.8))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(3, 6):.1f}" ry="{rnd.uniform(1.4, 2.6):.1f}" fill="{rnd.choice(specks)}"/>'
    return s


def _hall(gx, gy, bx, by, bw, bd, h, roof=SCALE, col=OBS, seed=0, rise=24):
    s = obsidian_wall(bx, by, bw, bd, h, col=col, seed=seed)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += ember_window(L, 0.15, h * 0.35, 0.28, 12) + ember_window(R, bd - 0.45, h * 0.35, 0.28, 12)
    return s, L, R


def _pole(x, y, h, col=OBS_DK):
    return line((x, y), (x, y - h), OUT, 5) + line((x, y), (x, y - h), col, 2.8)


# ---------------------------------------------------------------- Era 16 · Cloud Raiders
def pearl_nets(gx=0, gy=0):
    """Nets strung between gold-tipped poles over a cloud pool, full of glowing cloud pearls."""
    s = ground_shadow(gx + 0.05, gy + 0.05, 1.9, 1.9)
    x, y = P(gx + 1, gy + 1)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="54" ry="24" fill="#E8F1FF" stroke="{OUT}" stroke-width="2"/>'
    for dx, dy, r in ((-24, -4, 14), (6, -8, 18), (28, 2, 12), (-6, 8, 13)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="{r}" fill="#FFFFFF" opacity=".85"/>'
    pts = [P(gx + 0.25, gy + 0.25), P(gx + 1.75, gy + 0.25), P(gx + 1.75, gy + 1.75), P(gx + 0.25, gy + 1.75)]
    for (px, py) in pts:
        s += _pole(px, py, 50) + f'<path d="M{px:.1f},{py - 58:.1f} l3,6 -3,4 -3,-4 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1"/>'
    tops = [(px, py - 44) for (px, py) in pts]
    for i in range(4):
        a, b = tops[i], tops[(i + 1) % 4]
        s += path(f"M{a[0]:.1f},{a[1]:.1f} Q{(a[0] + b[0]) / 2:.1f},{(a[1] + b[1]) / 2 + 18:.1f} {b[0]:.1f},{b[1]:.1f}", "none", "#C9A46A", 2)
    for k in range(5):
        a = (tops[0][0] + (tops[1][0] - tops[0][0]) * k / 4, tops[0][1] + (tops[1][1] - tops[0][1]) * k / 4)
        b = (tops[3][0] + (tops[2][0] - tops[3][0]) * k / 4, tops[3][1] + (tops[2][1] - tops[3][1]) * k / 4)
        s += path(f"M{a[0]:.1f},{a[1]:.1f} Q{(a[0] + b[0]) / 2:.1f},{(a[1] + b[1]) / 2 + 22:.1f} {b[0]:.1f},{b[1]:.1f}", "none", "#C9A46A", 1.2, 'opacity=".8"')
    for dx, dy in ((-20, -24), (0, -18), (18, -26), (8, -32), (-10, -30)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="4.2" fill="#F2F6FF" stroke="{OUT}" stroke-width="1.2"/><circle cx="{x + dx - 1:.1f}" cy="{y + dy - 1:.1f}" r="1.4" fill="#BFFBFF" class="twinkle"/>'
    return s


def raider_hangar(gx=0, gy=0):
    """A big open hangar with a raid glider inside and a striped wind sock."""
    s = _yard(gx, gy, "#4C4654", 1601, ["#3E3846", "#5A5462"])
    bx, by, bw, bd = gx + 0.15, gy + 0.2, 1.6, 1.4
    s += obsidian_wall(bx, by, bw, bd, 40, seed=1602)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(L.quad(0.25, 1.35, 0, 32), "#1A1420", OUT, 2)
    x, y = L.at(0.8, 14)
    s += f'<path d="M{x - 26:.1f},{y:.1f} L{x + 22:.1f},{y - 8:.1f} L{x + 4:.1f},{y + 6:.1f} Z" fill="#F4F1EA" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 6:.1f},{y + 2:.1f} l10,-5" stroke="{SCALE}" stroke-width="2.4"/>'
    s += ember_window(R, 0.3, 16, 0.3, 14) + ember_window(R, 0.85, 16, 0.3, 14)
    s += scale_roof(bx, by, bw, bd, 40, 22, SCALE_DK, seed=1603)
    px, py = P(gx + 1.85, gy + 1.85)
    s += _pole(px, py, 60, OBS_LT)
    s += f'<path d="M{px:.1f},{py - 58:.1f} l-24,4 v8 l24,0 Z" fill="#FFFFFF" stroke="{OUT}" stroke-width="1.4" class="flagl"/><path d="M{px - 8:.1f},{py - 57:.1f} v10 M{px - 16:.1f},{py - 55:.1f} v8" stroke="{SCALE}" stroke-width="3"/>'
    return s


def corsair_arsenal(gx=0, gy=0):
    """An armoury with crossed sky harpoons over the door and a harpoon rack outside."""
    s = _yard(gx, gy, "#4C4654", 1611, ["#3E3846", "#5A5462"])
    bx, by, bw, bd = gx + 0.2, gy + 0.25, 1.45, 1.35
    t, L, R = _hall(gx, gy, bx, by, bw, bd, 34, seed=1612)
    s += t
    s += poly(L.quad(0.55, 0.95, 0, 20), "#3A1E14", OUT, 1.8)
    x, y = L.at(0.75, 28)
    s += line((x - 14, y + 8), (x + 14, y - 8), OUT, 4) + line((x - 14, y + 8), (x + 14, y - 8), "#C9D2E0", 2)
    s += line((x - 14, y - 8), (x + 14, y + 8), OUT, 4) + line((x - 14, y - 8), (x + 14, y + 8), "#C9D2E0", 2)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GOLD}" stroke="{OUT}" stroke-width="1.4"/>'
    s += scale_roof(bx, by, bw, bd, 34, 22, SCALE, seed=1613)
    x, y = P(gx + 1.75, gy + 1.7)
    s += f'<rect x="{x - 16:.1f}" y="{y - 6:.1f}" width="32" height="6" fill="{OBS_LT}" stroke="{OUT}" stroke-width="1.4"/>'
    for k in range(4):
        hx = x - 12 + k * 8
        s += line((hx, y - 4), (hx, y - 40), OUT, 3.4) + line((hx, y - 4), (hx, y - 40), "#9C7A5A", 1.8)
        s += f'<path d="M{hx:.1f},{y - 48:.1f} l3,8 -3,-2 -3,2 Z" fill="#C9D2E0" stroke="{OUT}" stroke-width="1"/>'
    return s


# ---------------------------------------------------------------- Era 17 · Obsidian Citadels
def obsidian_quarry(gx=0, gy=0):
    """Glossy black glass rocks, a gold crane and a cart of cut obsidian."""
    s = ground_shadow(gx + 0.05, gy + 0.05, 1.9, 1.9)
    x, y = P(gx + 0.9, gy + 0.9)
    for dx, dy, w, h in ((-30, 4, 28, 40), (0, -2, 34, 56), (26, 8, 22, 30)):
        s += f'<path d="M{x + dx - w / 2:.1f},{y + dy:.1f} l{w * 0.2:.1f},-{h:.1f} l{w * 0.5:.1f},-{h * 0.2:.1f} l{w * 0.3:.1f},{h * 1.2:.1f} Z" fill="{OBS_DK}" stroke="{OUT}" stroke-width="2"/>'
        s += f'<path d="M{x + dx - w * 0.25:.1f},{y + dy - h * 0.8:.1f} l{w * 0.15:.1f},{h * 0.6:.1f}" stroke="{DGLASS}" stroke-width="2" opacity=".7"/>'
    s += f'<g class="hover">{crystal(x + 2, y - 70, 0.45, DGLASS)}</g>'
    cx, cy = P(gx + 1.7, gy + 0.4)
    s += _pole(cx, cy, 90, GOLD) + line((cx, cy - 86), (cx - 50, cy - 70), OUT, 4) + line((cx, cy - 86), (cx - 50, cy - 70), GOLD, 2.2)
    s += line((cx - 46, cy - 72), (cx - 46, cy - 40), "#C9A46A", 1.4)
    s += f'<rect x="{cx - 54:.1f}" y="{cy - 40:.1f}" width="16" height="12" fill="{OBS}" stroke="{OUT}" stroke-width="1.4"/>'
    x, y = P(gx + 1.6, gy + 1.7)
    s += f'<path d="M{x - 16:.1f},{y - 14:.1f} h32 l-4,12 h-24 Z" fill="#7A4E2A" stroke="{OUT}" stroke-width="1.6"/><circle cx="{x - 9:.1f}" cy="{y:.1f}" r="4" fill="{OBS_DK}" stroke="{OUT}" stroke-width="1.4"/><circle cx="{x + 9:.1f}" cy="{y:.1f}" r="4" fill="{OBS_DK}" stroke="{OUT}" stroke-width="1.4"/>'
    s += f'<path d="M{x - 12:.1f},{y - 14:.1f} l4,-8 h8 l2,8 M{x + 2:.1f},{y - 14:.1f} l3,-6 h7 l2,6" fill="{OBS_DK}" stroke="{OUT}" stroke-width="1.2"/>'
    return s


def citadel_works(gx=0, gy=0):
    """A mason's yard: a gold treadwheel crane lifting an obsidian block onto a half-built wall."""
    s = _yard(gx, gy, "#5A5462", 1711, ["#4A4452", "#6A6472"])
    s += obsidian_wall(gx + 0.2, gy + 0.25, 1.1, 0.6, 50, seed=1712)
    s += obsidian_wall(gx + 0.2, gy + 0.85, 0.6, 0.6, 30, seed=1713)
    F = Face(gx + 0.2, gy + 0.25, 1.1, 0.6, 0, "L")
    s += ember_window(F, 0.4, 24, 0.3, 14)
    x, y = P(gx + 1.5, gy + 1.4)
    s += f'<circle cx="{x:.1f}" cy="{y - 24:.1f}" r="20" fill="none" stroke="{OUT}" stroke-width="6"/><circle cx="{x:.1f}" cy="{y - 24:.1f}" r="20" fill="none" stroke="{GOLD}" stroke-width="3.4"/>'
    for k in range(6):
        s += line((x, y - 24), (x + 20 * __import__("math").cos(k * 1.047), y - 24 + 20 * __import__("math").sin(k * 1.047)), GOLD, 1.6)
    s += _pole(x + 10, y, 100, OBS_DK) + line((x + 10, y - 96), (x - 60, y - 110), OUT, 4) + line((x + 10, y - 96), (x - 60, y - 110), "#9C7A5A", 2.2)
    s += line((x - 56, y - 108), (x - 56, y - 74), "#C9A46A", 1.4)
    s += f'<path d="M{x - 66:.1f},{y - 74:.1f} l10,-5 10,5 -10,5 Z M{x - 66:.1f},{y - 74:.1f} v8 l10,5 v-8 Z M{x - 46:.1f},{y - 74:.1f} v8 l-10,5 v-8 Z" fill="{OBS}" stroke="{OUT}" stroke-width="1.4"/>'
    return s


def dragonglass_lapidary(gx=0, gy=0):
    """A lapidary workshop with a spinning gold grinding wheel and racks of purple dragonglass."""
    s = _yard(gx, gy, "#4C4654", 1721, ["#3E3846", "#5A5462"])
    bx, by, bw, bd = gx + 0.2, gy + 0.25, 1.5, 1.3
    t, L, R = _hall(gx, gy, bx, by, bw, bd, 32, col=OBS_LT, seed=1722)
    s += t
    s += poly(L.quad(0.5, 1.2, 6, 24), DGLASS, OUT, 1.8, 'class="win rwin" opacity=".9"')
    s += line(L.at(0.85, 6), L.at(0.85, 24), OBS_DK, 1.6)
    s += scale_roof(bx, by, bw, bd, 32, 22, JADE, seed=1723)
    x, y = P(gx + 1.72, gy + 1.55)
    s += f'<rect x="{x - 4:.1f}" y="{y - 18:.1f}" width="8" height="18" fill="{OBS_DK}" stroke="{OUT}" stroke-width="1.4"/>'
    s += f'<g transform="translate({x:.1f},{y - 24:.1f})"><g class="sails"><circle r="12" fill="{GOLD}" stroke="{OUT}" stroke-width="2"/><path d="M-12,0 H12 M0,-12 V12" stroke="{OUT}" stroke-width="1.4"/></g></g>'
    s += f'<circle cx="{x - 14:.1f}" cy="{y - 26:.1f}" r="1.6" fill="{DGLASS}" class="spark"/>'
    x, y = P(gx + 0.25, gy + 1.75)
    s += crystal(x, y - 4, 0.4, DGLASS) + crystal(x + 12, y, 0.32, "#E6C8FF")
    return s


# ---------------------------------------------------------------- Era 18 · Wyvern Riders
def wyvern_aerie(gx=0, gy=0):
    """A tall rock perch with a nest on top where a green wyvern rests and sheds its scales."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    x, y = P(gx + 1, gy + 1)
    s += f'<path d="M{x - 40:.1f},{y:.1f} L{x - 26:.1f},{y - 90:.1f} L{x - 6:.1f},{y - 120:.1f} L{x + 18:.1f},{y - 112:.1f} L{x + 34:.1f},{y - 80:.1f} L{x + 42:.1f},{y:.1f} Z" fill="{grad(OBS_LT, "left")}" stroke="{OUT}" stroke-width="2.2"/>'
    s += f'<path d="M{x + 4:.1f},{y - 116:.1f} L{x + 18:.1f},{y:.1f} L{x + 42:.1f},{y:.1f} L{x + 34:.1f},{y - 80:.1f} L{x + 18:.1f},{y - 112:.1f} Z" fill="#000" opacity=".18"/>'
    for v in (30, 64):
        s += line((x - 30, y - v), (x + 36, y - v - 6), OBS_DK, 1.4)
    s += f'<ellipse cx="{x - 2:.1f}" cy="{y - 116:.1f}" rx="36" ry="12" fill="#8A5A3A" stroke="{OUT}" stroke-width="2"/>'
    s += path(f"M{x - 34:.1f},{y - 118:.1f} q34,-10 68,0", "none", "#B08452", 2)
    s += dragon_statue(x + 4, y - 120, 0.9, JADE)
    x2, y2 = P(gx + 1.75, gy + 1.75)
    for k in range(3):
        s += f'<path d="M{x2 - 10 + k * 8:.1f},{y2 - 2:.1f} q4,-6 8,0 q-4,4 -8,0 Z" fill="{JADE}" stroke="{OUT}" stroke-width="1"/>'
    return s


def saddlery(gx=0, gy=0):
    """A leather workshop with wyvern saddles on a rack and a stitched hide sign."""
    s = _yard(gx, gy, "#5A4A40", 1811, ["#4A3A30", "#6A5A50"])
    bx, by, bw, bd = gx + 0.2, gy + 0.25, 1.5, 1.3
    t, L, R = _hall(gx, gy, bx, by, bw, bd, 30, col=OBS, seed=1812)
    s += t
    s += poly(L.quad(0.6, 0.95, 0, 18), "#3A1E14", OUT, 1.8)
    x, y = L.at(1.2, 22)
    s += f'<path d="M{x - 9:.1f},{y - 8:.1f} h18 v14 l-9,5 -9,-5 Z" fill="#B5652A" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 6:.1f},{y - 5:.1f} h12" stroke="#FFE7A0" stroke-width="1" stroke-dasharray="2 2"/>'
    s += scale_roof(bx, by, bw, bd, 30, 22, JADE, seed=1813)
    x, y = P(gx + 1.7, gy + 1.6)
    s += f'<rect x="{x - 18:.1f}" y="{y - 20:.1f}" width="36" height="4" fill="#7A4E2A" stroke="{OUT}" stroke-width="1.2"/>' + _pole(x - 16, y, 20, "#7A4E2A") + _pole(x + 16, y, 20, "#7A4E2A")
    for dx in (-8, 8):
        s += f'<path d="M{x + dx - 8:.1f},{y - 18:.1f} q8,-10 16,0 l-2,8 h-12 Z" fill="#9A4E22" stroke="{OUT}" stroke-width="1.4"/><path d="M{x + dx:.1f},{y - 26:.1f} v-4" stroke="{GOLD}" stroke-width="2"/>'
    return s


def rider_barracks(gx=0, gy=0):
    """Long barracks with a lance rack and scale-mail shields on the wall."""
    s = _yard(gx, gy, "#4C4654", 1821, ["#3E3846", "#5A5462"])
    bx, by, bw, bd = gx + 0.15, gy + 0.3, 1.7, 1.2
    t, L, R = _hall(gx, gy, bx, by, bw, bd, 32, seed=1822)
    s += t
    s += poly(L.quad(0.7, 1.05, 0, 18), "#3A1E14", OUT, 1.8)
    for u in (0.35, 1.4):
        x, y = L.at(u, 22)
        s += f'<path d="M{x - 7:.1f},{y - 8:.1f} h14 v8 q0,8 -7,11 q-7,-3 -7,-11 Z" fill="{JADE}" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 4:.1f},{y - 4:.1f} q2,3 4,0 q2,3 4,0" stroke="{GOLD}" stroke-width="1.2" fill="none"/>'
    s += scale_roof(bx, by, bw, bd, 32, 22, SCALE, seed=1823)
    x, y = P(gx + 1.85, gy + 1.8)
    for k in range(3):
        lx = x - 14 + k * 10
        s += line((lx, y), (lx - 6, y - 56), OUT, 3.6) + line((lx, y), (lx - 6, y - 56), "#C9A46A", 2)
        s += f'<path d="M{lx - 6:.1f},{y - 56:.1f} l-2,-10 5,8 Z" fill="#C9D2E0" stroke="{OUT}" stroke-width="1"/><path d="M{lx - 4:.1f},{y - 46:.1f} l-8,3 7,2" fill="{SCALE}"/>'
    return s


# ---------------------------------------------------------------- Era 19 · Dragon Roost
def dragon_nest(gx=0, gy=0):
    """A huge nest of charred branches holding glowing dragon eggs in dragonfire embers."""
    s = ground_shadow(gx + 0.05, gy + 0.05, 1.9, 1.9)
    x, y = P(gx + 1, gy + 1)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="58" ry="26" fill="#5A3A26" stroke="{OUT}" stroke-width="2.4"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 4:.1f}" rx="44" ry="18" fill="#FF7A1E" class="rglow"/><ellipse cx="{x:.1f}" cy="{y - 4:.1f}" rx="30" ry="11" fill="#FFE15A" opacity=".8"/>'
    rnd = random.Random(1901)
    for _ in range(14):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(46, 58)
        x1, y1 = x + r * __import__("math").cos(a), y + r * 0.45 * __import__("math").sin(a)
        s += line((x1 - 10, y1 + rnd.uniform(-4, 4)), (x1 + 10, y1 + rnd.uniform(-4, 4)), "#3A2418", 3.4)
    for dx, dy, col in ((-16, -14, SCALE), (6, -18, JADE), (20, -10, GOLD)):
        s += f'<ellipse cx="{x + dx:.1f}" cy="{y + dy:.1f}" rx="10" ry="13" fill="{col}" stroke="{OUT}" stroke-width="2"/><path d="M{x + dx - 5:.1f},{y + dy - 4:.1f} q5,-4 10,0" stroke="#FFFFFF" stroke-width="1.6" opacity=".5" fill="none"/>'
    s += f'<g class="smoke"><circle cx="{x + 30:.1f}" cy="{y - 30:.1f}" r="7" fill="#C9C2D0" opacity=".7"/><circle cx="{x + 34:.1f}" cy="{y - 42:.1f}" r="9" fill="#C9C2D0" opacity=".5"/><circle cx="{x + 38:.1f}" cy="{y - 54:.1f}" r="10" fill="#C9C2D0" opacity=".35"/></g>'
    return s


def dragon_hatchery(gx=0, gy=0):
    """A warm glass dome with eggs resting in gold braziers."""
    s = _yard(gx, gy, "#4C4654", 1911, ["#3E3846", "#5A5462"])
    cx, cy = gx + 1, gy + 1
    s += obsidian_wall(gx + 0.3, gy + 0.3, 1.4, 1.4, 16, seed=1912)
    s += dome(cx, cy, 0.68, 16, 56, "#FFB04A")
    for dx, col in ((-14, SCALE), (10, JADE)):
        x, y = P(cx, cy, 26)
        s += f'<ellipse cx="{x + dx:.1f}" cy="{y - 6:.1f}" rx="8" ry="10" fill="{col}" stroke="{OUT}" stroke-width="1.6" opacity=".9"/>'
    x, y = P(cx, cy, 76)
    s += f'<path d="M{x:.1f},{y - 14:.1f} l5,8 -5,6 -5,-6 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.4"/>'
    for (u, v) in ((0.2, 1.85), (1.85, 0.2)):
        x, y = P(gx + u, gy + v)
        s += brazier(x, y, 0.8)
    return s


def dragonforge(gx=0, gy=0):
    """A furnace shaped like a dragon's head, its open jaws glowing with dragonfire."""
    s = _yard(gx, gy, "#3E3846", 1921, ["#2E2836", "#4E4856"])
    bx, by, bw, bd = gx + 0.2, gy + 0.2, 1.4, 1.5
    s += obsidian_wall(bx, by, bw, bd, 30, col=OBS_DK, seed=1922)
    s += scale_roof(bx, by, bw, bd, 30, 24, SCALE_DK, seed=1923, horns=False)
    x, y = P(gx + 1.6, gy + 1.45)
    head = (f"M{x - 30:.1f},{y:.1f} Q{x - 36:.1f},{y - 40:.1f} {x - 6:.1f},{y - 52:.1f} Q{x + 22:.1f},{y - 50:.1f} {x + 30:.1f},{y - 30:.1f} "
            f"L{x + 26:.1f},{y - 22:.1f} L{x + 34:.1f},{y - 16:.1f} L{x + 24:.1f},{y:.1f} Z")
    s += path(head, grad(SCALE, "left"), OUT, 2.2)
    s += f'<path d="M{x - 2:.1f},{y - 22:.1f} L{x + 28:.1f},{y - 20:.1f} L{x + 22:.1f},{y - 4:.1f} L{x - 4:.1f},{y - 8:.1f} Z" fill="#FF7A1E" stroke="{OUT}" stroke-width="1.6" class="rglow"/>'
    s += f'<path d="M{x + 4:.1f},{y - 18:.1f} l3,4 3,-4 3,4 3,-4 3,4" stroke="#FFFFFF" stroke-width="1.6" fill="none"/>'
    s += f'<path d="M{x - 14:.1f},{y - 50:.1f} q-6,-20 -18,-24 q14,2 24,18 Z M{x + 4:.1f},{y - 52:.1f} q2,-18 -4,-30 q12,10 12,28 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<circle cx="{x + 8:.1f}" cy="{y - 34:.1f}" r="3.4" fill="{EMBER}" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
    s += f'<circle cx="{x + 30:.1f}" cy="{y - 14:.1f}" r="1.8" fill="#FFE15A" class="spark"/><circle cx="{x + 36:.1f}" cy="{y - 20:.1f}" r="1.4" fill="{EMBER}" class="spark"/>'
    return s


# ---------------------------------------------------------------- Era 20 · Crystal Age
def crystal_garden(gx=0, gy=0):
    """A walled garden where star crystals grow out of the ground like flowers."""
    s = _yard(gx, gy, "#5A5070", 2001, ["#4A4060", "#6A6080"])
    rnd = random.Random(2002)
    for (u, v, sc, col) in ((0.5, 0.5, 1.1, DGLASS), (1.4, 0.45, 0.9, "#9FF7FF"), (0.5, 1.4, 0.9, "#E6C8FF"), (1.4, 1.35, 1.3, DGLASS), (1.0, 0.95, 0.8, "#9FF7FF"), (1.75, 1.75, 0.6, "#E6C8FF")):
        x, y = P(gx + u, gy + v)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{14 * sc:.1f}" ry="{5 * sc:.1f}" fill="{col}" opacity=".35"/>' + crystal(x, y - 6, sc, col)
    x, y = P(gx + 1.0, gy + 0.9)
    s += f'<g class="hover">{crystal(x, y - 70, 0.7, "#FFFFFF")}</g>'
    return s


def crystal_resonator(gx=0, gy=0):
    """Two gold tuning-fork towers that ring a floating crystal, with sound rings pulsing between them."""
    s = _yard(gx, gy, "#4C4654", 2011, ["#3E3846", "#5A5462"])
    s += obsidian_wall(gx + 0.45, gy + 0.45, 1.1, 1.1, 18, seed=2012)
    for (u, v) in ((0.55, 1.45), (1.45, 0.55)):
        x, y = P(gx + u, gy + v, 18)
        s += f'<path d="M{x - 8:.1f},{y:.1f} v-60 q0,-10 8,-10 q8,0 8,10 v60 h-4 v-58 q0,-6 -4,-6 q-4,0 -4,6 v58 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.8"/>'
    x, y = P(gx + 1, gy + 1, 70)
    s += float_glass(x, y, 0.75)
    for r in (22, 34):
        s += f'<ellipse cx="{x:.1f}" cy="{y + 10:.1f}" rx="{r}" ry="{r * 0.35:.1f}" fill="none" stroke="{DGLASS}" stroke-width="2" stroke-dasharray="6 5" class="ring"/>'
    return s


def crystal_sanctum(gx=0, gy=0):
    """A crystal temple: obsidian columns, a dragonglass roof, and the floating Heart Crystal above."""
    s = _yard(gx, gy, "#5A5070", 2021, ["#4A4060", "#6A6080"])
    s += wall_box(gx + 0.2, gy + 0.2, 1.6, 1.6, 10, "plain", OBS_LT, seed=2022)
    for (u, v) in ((0.35, 0.35), (1.65, 0.35), (0.35, 1.65), (1.65, 1.65), (1.0, 1.65), (1.65, 1.0)):
        s += cylinder(gx + u, gy + v, 0.1, 52, OBS, z=10, cap=True)
    pts = [P(gx + 0.25, gy + 0.25, 64), P(gx + 1.75, gy + 0.25, 64), P(gx + 1.75, gy + 1.75, 64), P(gx + 0.25, gy + 1.75, 64)]
    top = P(gx + 1, gy + 1, 110)
    s += poly([pts[3], pts[2], top], DGLASS, OUT, 2, 'opacity=".9"') + poly([pts[2], pts[1], top], shade(DGLASS, -0.2), OUT, 2, 'opacity=".9"')
    s += line(pts[3], pts[2], GOLD, 3) + line(pts[2], pts[1], GOLD, 3)
    s += float_glass(top[0], top[1] - 40, 0.8)
    x, y = P(gx + 1, gy + 1.9, 10)
    s += f'<path d="M{x - 8:.1f},{y:.1f} v-14 q8,-8 16,0 v14 Z" fill="#E6C8FF" stroke="{OUT}" stroke-width="1.6" class="win"/>'
    return s


B.CATALOG.update({
    "pearl_nets": (pearl_nets, 2, 2, 70), "raider_hangar": (raider_hangar, 2, 2, 110), "corsair_arsenal": (corsair_arsenal, 2, 2, 95),
    "obsidian_quarry": (obsidian_quarry, 2, 2, 120), "citadel_works": (citadel_works, 2, 2, 130), "dragonglass_lapidary": (dragonglass_lapidary, 2, 2, 100),
    "wyvern_aerie": (wyvern_aerie, 2, 2, 190), "saddlery": (saddlery, 2, 2, 95), "rider_barracks": (rider_barracks, 2, 2, 100),
    "dragon_nest": (dragon_nest, 2, 2, 70), "dragon_hatchery": (dragon_hatchery, 2, 2, 110), "dragonforge": (dragonforge, 2, 2, 105),
    "crystal_garden": (crystal_garden, 2, 2, 90), "crystal_resonator": (crystal_resonator, 2, 2, 130), "crystal_sanctum": (crystal_sanctum, 2, 2, 170),
})
A4B = {k: B.CATALOG[k] for k in ["pearl_nets", "raider_hangar", "corsair_arsenal", "obsidian_quarry", "citadel_works", "dragonglass_lapidary",
                                 "wyvern_aerie", "saddlery", "rider_barracks", "dragon_nest", "dragon_hatchery", "dragonforge",
                                 "crystal_garden", "crystal_resonator", "crystal_sanctum"]}
