"""Age IV · The Dragon Age: redesigned core buildings.

Age III was starsteel and teal glass. In Age IV the clan builds citadels of black obsidian with gold trim,
crimson dragon-scale roofs with great gold horns, ember-lit windows, braziers, and floating dragonglass crystals.
"""
import math

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 ground_shadow, ellipse_r, crystal, flame)
from buildings_ages import dome, needle

C = PAL
OBS = "#4A4058"
OBS_DK = "#2E2838"
OBS_LT = "#7A6E8C"
SCALE = "#B0243A"
SCALE_DK = "#7A1426"
JADE = "#2F9F7F"
GOLD = "#E8B23A"
EMBER = "#FF8A2A"
DGLASS = "#B79CFF"


def obsidian_wall(bx, by, bw, bd, h, z=0, col=OBS, seed=0):
    """Obsidian block walls: big glossy blocks, a gold band at the top and a glowing ember seam."""
    s = wall_box(bx, by, bw, bd, h, "plain", col, z=z, top=False, seed=seed)
    for side, ln in (("L", bw), ("R", bd)):
        F = Face(bx, by, bw, bd, z, side)
        rows = max(2, int(h / 11))
        for r in range(1, rows):
            v = h * r / rows
            s += line(F.at(0, v), F.at(ln, v), shade(col, -0.35), 1.2)
            off = 0.5 if r % 2 else 0
            n = max(2, int(ln / 0.45))
            for k in range(n):
                u = ln * (k + off) / n
                if 0.05 < u < ln - 0.05:
                    s += line(F.at(u, v), F.at(u, v - h / rows), shade(col, -0.35), 1)
        # glossy streak
        s += line(F.at(ln * 0.15, h * 0.2), F.at(ln * 0.3, h * 0.8), "#FFFFFF", 1.6, 0.18)
        s += line(F.at(0, h - 2), F.at(ln, h - 2), GOLD, 3)
        s += line(F.at(0, 3), F.at(ln, 3), EMBER, 1.8, 0.9, 'class="rglow"')
    return s


def ember_window(F, u, v, wu=0.24, hv=13):
    """Pointed arch window glowing with ember light, gold frame."""
    q = F.quad(u, u + wu, v, v + hv * 0.65)
    tip = F.at(u + wu / 2, v + hv)
    d = f"M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f} L{q[2][0]:.1f},{q[2][1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} L{q[3][0]:.1f},{q[3][1]:.1f} Z"
    s = path(d, GOLD, OUT, 2.6)
    s += path(d, "#FFB04A", None, 0, 'class="win"')
    s += line(F.at(u + wu / 2, v), F.at(u + wu / 2, v + hv * 0.8), OBS_DK, 1.4)
    s += path(d, "none", OUT, 1.2)
    return s


def gold_horns(p, dirn=1.0, s_=1.0):
    """Great curved gold dragon horns on a ridge end."""
    x, y = p
    k = dirn * s_
    d = (f"M{x:.1f},{y + 2:.1f} Q{x + 2 * k:.1f},{y - 16 * s_:.1f} {x + 16 * k:.1f},{y - 24 * s_:.1f} "
         f"Q{x + 22 * k:.1f},{y - 26 * s_:.1f} {x + 20 * k:.1f},{y - 18 * s_:.1f} Q{x + 10 * k:.1f},{y - 14 * s_:.1f} {x + 5 * k:.1f},{y + 3:.1f} Z")
    s = path(d, grad(GOLD, "left"), OUT, 1.8)
    s += f'<circle cx="{x + 19 * k:.1f}" cy="{y - 22 * s_:.1f}" r="2" fill="{EMBER}" class="rglow"/>'
    return s


def scale_roof(bx, by, bw, bd, z, rise, col=SCALE, seed=0, horns=True):
    """Gable roof covered in dragon scales, with gold horns on both ridge ends."""
    s = roof_gable(bx, by, bw, bd, z, rise, col, "tile", seed=seed)
    o = 0.14
    gx, gy, w, d = bx - o, by - o, bw + 2 * o, bd + 2 * o
    eL, eR, rL, rR = P(gx, gy + d, z), P(gx + w, gy + d, z), P(gx, gy + d / 2, z + rise), P(gx + w, gy + d / 2, z + rise)
    dk = shade(col, -0.4)
    rows = 4
    for r in range(rows):
        t = (r + 0.6) / rows
        a = (eL[0] + (rL[0] - eL[0]) * t, eL[1] + (rL[1] - eL[1]) * t)
        b = (eR[0] + (rR[0] - eR[0]) * t, eR[1] + (rR[1] - eR[1]) * t)
        n = max(4, int(w / 0.18))
        dx, dy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        d_ = f"M{a[0]:.1f},{a[1]:.1f} " + " ".join(f"q{dx / 2:.1f},{6 + dy / 2:.1f} {dx:.1f},{dy:.1f}" for _ in range(n))
        s += path(d_, "none", dk, 1.3, 'opacity=".7"')
    s += line(rL, rR, GOLD, 3)
    if horns:
        s += gold_horns(rR, 1.0, 1.0) + gold_horns(rL, -1.0, 1.0)
    return s


def brazier(x, y, s_=1.0):
    s = f'<path d="M{x - 9 * s_:.1f},{y - 12 * s_:.1f} h{18 * s_:.1f} l-4,{8 * s_:.1f} h-{10 * s_:.1f} Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/>'
    s += line((x, y - 4 * s_), (x, y + 6 * s_), OUT, 4) + line((x, y - 4 * s_), (x, y + 6 * s_), OBS_DK, 2)
    s += flame(x, y - 14 * s_, 0.7 * s_)
    return s


def dragon_statue(x, y, s_=1.0, col=SCALE):
    """A small dragon perched with spread wings (side view, facing left)."""
    k = s_
    wing = (f"M{x + 2 * k:.1f},{y - 22 * k:.1f} L{x + 30 * k:.1f},{y - 52 * k:.1f} L{x + 26 * k:.1f},{y - 30 * k:.1f} "
            f"L{x + 38 * k:.1f},{y - 36 * k:.1f} L{x + 28 * k:.1f},{y - 18 * k:.1f} L{x + 34 * k:.1f},{y - 16 * k:.1f} L{x + 12 * k:.1f},{y - 12 * k:.1f} Z")
    s = path(wing, shade(col, -0.2), OUT, 1.8)
    body = (f"M{x - 6 * k:.1f},{y:.1f} Q{x - 8 * k:.1f},{y - 20 * k:.1f} {x:.1f},{y - 26 * k:.1f} Q{x + 14 * k:.1f},{y - 22 * k:.1f} {x + 14 * k:.1f},{y - 6 * k:.1f} "
            f"Q{x + 22 * k:.1f},{y:.1f} {x + 30 * k:.1f},{y - 6 * k:.1f} Q{x + 22 * k:.1f},{y + 4 * k:.1f} {x + 10 * k:.1f},{y:.1f} Z")
    s += path(body, grad(col, "left"), OUT, 1.8)
    neck = f"M{x - 2 * k:.1f},{y - 22 * k:.1f} Q{x - 8 * k:.1f},{y - 36 * k:.1f} {x - 16 * k:.1f},{y - 38 * k:.1f} L{x - 24 * k:.1f},{y - 34 * k:.1f} L{x - 14 * k:.1f},{y - 30 * k:.1f} Q{x - 6 * k:.1f},{y - 28 * k:.1f} {x + 4 * k:.1f},{y - 18 * k:.1f} Z"
    s += path(neck, grad(col, "left"), OUT, 1.8)
    s += f'<path d="M{x - 15 * k:.1f},{y - 38 * k:.1f} l3,-8 2,7 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1"/>'
    s += f'<circle cx="{x - 17 * k:.1f}" cy="{y - 35 * k:.1f}" r="{1.6 * k:.1f}" fill="{EMBER}" class="rglow"/>'
    s += f'<path d="M{x + 2 * k:.1f},{y - 25 * k:.1f} l3,-4 2,4 3,-4 2,4" stroke="{GOLD}" stroke-width="1.6" fill="none"/>'
    return s


def float_glass(x, y, s_=0.6):
    return f'<g class="hover">{crystal(x, y, s_, DGLASS)}</g><ellipse cx="{x:.1f}" cy="{y + 26 * s_:.1f}" rx="{12 * s_:.1f}" ry="{4 * s_:.1f}" fill="{DGLASS}" fill-opacity=".3"/>'


# ---------------------------------------------------------------- Great Hall
def great_hall(gx=0, gy=0):
    fx, fy, fw, fd = gx, gy + 1.0, 4.0, 3.0      # foundation = exactly the hall's 4x3 tiles (no unusable strip around it)
    s = ground_shadow(fx, fy, fw, fd)
    s += wall_box(fx, fy, fw, fd, 12, "stone", OBS_DK, seed=401)
    for side in ("L", "R"):
        F = Face(fx, fy, fw, fd, 0, side)
        s += line(F.at(0.1, 6), F.at((fw if side == "L" else fd) - 0.1, 6), EMBER, 2.4, 1, 'class="rglow"')
    for k in range(3):   # gold stairs
        s += wall_box(gx + 1.4, gy + 4.0 - 0.18 * (k + 1), 1.2, 0.18, 12 - 4 * k, "plain", GOLD, seed=402)
    # main keep
    bx, by, bw, bd = gx + 0.9, gy + 1.0, 2.2, 2.4
    s += obsidian_wall(bx, by, bw, bd, 70, z=12, seed=404)
    L, R = Face(bx, by, bw, bd, 12, "L"), Face(bx, by, bw, bd, 12, "R")
    # great ember gate
    q = L.quad(0.75, 1.45, 0, 30)
    tip = L.at(1.1, 44)
    s += path(f"M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f} L{q[2][0]:.1f},{q[2][1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} L{q[3][0]:.1f},{q[3][1]:.1f} Z", GOLD, OUT, 2.4)
    q2 = L.quad(0.82, 1.38, 0, 27)
    tip2 = L.at(1.1, 39)
    s += path(f"M{q2[0][0]:.1f},{q2[0][1]:.1f} L{q2[1][0]:.1f},{q2[1][1]:.1f} L{q2[2][0]:.1f},{q2[2][1]:.1f} L{tip2[0]:.1f},{tip2[1]:.1f} L{q2[3][0]:.1f},{q2[3][1]:.1f} Z", "#3A1E14", OUT, 1.6)
    s += line(L.at(1.1, 0), L.at(1.1, 38), EMBER, 2, 1, 'class="rglow"')
    for u in (0.2, 1.7):
        s += ember_window(L, u, 34, 0.3, 18)
    for u in (0.3, 1.0, 1.7):
        s += ember_window(R, u, 34, 0.3, 18)
    s += scale_roof(bx, by, bw, bd, 82, 56, SCALE, seed=405)
    # the dragon on the ridge
    x, y = P(bx + bw * 0.55, by + bd / 2, 138)
    s += dragon_statue(x - 6, y + 4, 1.25)
    # braziers at the gate
    for u in (0.45, 1.75):
        x, y = P(gx + 0.9 + u, gy + 3.7)
        s += brazier(x, y, 0.9)
    # floating dragonglass shards
    x, y = P(gx + 2, gy + 2, 250)
    s += float_glass(x - 60, y + 30, 0.5) + float_glass(x + 64, y + 34, 0.45)
    return s


def home(gx=0, gy=0, roof=SCALE, seed=411):
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd = gx + 0.22, gy + 0.3, 1.5, 1.35
    s += obsidian_wall(bx, by, bw, bd, 30, seed=seed)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    q = L.quad(0.85, 1.2, 0, 14)
    tip = L.at(1.025, 20)
    s += path(f"M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f} L{q[2][0]:.1f},{q[2][1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} L{q[3][0]:.1f},{q[3][1]:.1f} Z", "#3A1E14", OUT, 1.8)
    s += f'<circle cx="{L.at(1.13, 8)[0]:.1f}" cy="{L.at(1.13, 8)[1]:.1f}" r="1.6" fill="{GOLD}"/>'
    s += ember_window(L, 0.2, 10, 0.3, 14) + ember_window(R, 0.3, 10, 0.28, 14) + ember_window(R, 0.85, 10, 0.28, 14)
    s += scale_roof(bx - 0.04, by - 0.03, bw + 0.07, bd + 0.06, 30, 30, roof, seed=seed + 2)
    # brazier chimney
    x, y = P(bx + 0.45, by + 0.4, 50)
    s += f'<rect x="{x - 6:.1f}" y="{y - 14:.1f}" width="12" height="16" fill="{OBS}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<g class="smoke"><circle cx="{x:.1f}" cy="{y - 20:.1f}" r="5" fill="#DDE3EE" opacity=".8"/><circle cx="{x + 4:.1f}" cy="{y - 28:.1f}" r="7" fill="#DDE3EE" opacity=".6"/><circle cx="{x + 8:.1f}" cy="{y - 36:.1f}" r="8" fill="#DDE3EE" opacity=".45"/></g>'
    return s


def manor(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.1, gy + 0.3, 1.6, 1.45
    s += obsidian_wall(bx, by, bw, bd, 46, seed=421)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(L.quad(0.6, 0.95, 0, 18), "#3A1E14", OUT, 1.8) + line(L.at(0.6, 18), L.at(0.95, 18), GOLD, 2.6)
    for u in (0.12, 1.12):
        s += ember_window(L, u, 8, 0.28, 14) + ember_window(L, u, 28, 0.28, 12)
    s += ember_window(R, 0.35, 8, 0.3, 14) + ember_window(R, 0.35, 28, 0.3, 12) + ember_window(R, 0.95, 28, 0.3, 12)
    s += scale_roof(bx, by, bw, bd, 46, 32, SCALE, seed=423)
    return s


def forge(gx=0, gy=0):
    """Dragon forge: the chimney is a dragon head breathing the forge fire."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.2, 1.35, 1.55, 34
    s += obsidian_wall(bx, by, bw, bd, bh, col=OBS_DK, seed=431)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(R.quad(0.3, 1.25, 0, 24), "#1A1018", OUT, 2)
    s += poly(R.quad(0.4, 1.15, 0, 14), "#FF7A1E", None, 0, 'class="rglow"')
    s += poly(R.quad(0.55, 1.0, 0, 7), "#FFE15A", None, 0)
    s += ember_window(L, 0.3, 14, 0.3, 14) + ember_window(L, 0.85, 14, 0.3, 14)
    s += scale_roof(bx, by, bw, bd, bh, 22, SCALE_DK, seed=432)
    # dragon-head chimney
    cx, cy = bx + 0.3, by + 0.4
    s += cylinder(cx, cy, 0.18, 44, OBS, z=bh + 6, mat="stone", cap=False)
    x, y = P(cx, cy, bh + 50)
    s += (f'<path d="M{x - 10:.1f},{y + 2:.1f} Q{x - 12:.1f},{y - 16:.1f} {x + 2:.1f},{y - 20:.1f} L{x + 20:.1f},{y - 14:.1f} L{x + 12:.1f},{y - 8:.1f} L{x + 22:.1f},{y - 4:.1f} '
          f'L{x + 6:.1f},{y + 2:.1f} Z" fill="{grad(SCALE, "left")}" stroke="{OUT}" stroke-width="1.8"/>')
    s += f'<path d="M{x - 4:.1f},{y - 20:.1f} l-4,-10 8,6 Z M{x + 4:.1f},{y - 20:.1f} l2,-10 4,9 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.2"/>'
    s += f'<circle cx="{x + 6:.1f}" cy="{y - 14:.1f}" r="1.8" fill="{EMBER}" class="rglow"/>'
    s += f'<g class="spark">{flame(x + 26, y - 8, 0.55)}</g>'
    # anvil + brazier in the yard
    x, y = P(gx + 1.7, gy + 1.7)
    s += path(f"M{x - 13:.1f},{y - 8:.1f} h20 q4,0 6,-5 h-27 Z", OBS_LT, OUT, 1.6) + path(f"M{x - 5:.1f},{y:.1f} h10 l-2,-8 h-6 Z", OBS_DK, OUT, 1.4)
    s += f'<circle cx="{x - 4:.1f}" cy="{y - 14:.1f}" r="1.6" fill="#FFE15A" class="spark"/><circle cx="{x + 2:.1f}" cy="{y - 16:.1f}" r="1.2" fill="{EMBER}" class="spark"/>'
    return s


def mill(gx=0, gy=0):
    """Wyrmwing mill: an obsidian tower turning four crimson dragon-wing sails."""
    s = ground_shadow(gx + 0.25, gy + 0.25, 1.5, 1.5)
    cx, cy = gx + 1.0, gy + 1.0
    s += cylinder(cx, cy, 0.5, 96, OBS, mat="stone", cap=False, seed=441)
    for z in (30, 64):
        x, y = P(cx, cy + 0.5, z)
        s += f'<path d="M{x - 4:.1f},{y:.1f} v-10 l4,-5 4,5 v10 Z" fill="#FFB04A" stroke="{OUT}" stroke-width="1.4" class="win"/>'
    x, y = P(cx, cy, 96)
    rx, ry = ellipse_r(0.5)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/>'
    s += cone_roof(cx, cy, 0.5, 96, 56, SCALE)
    hx, hy = P(cx + 0.35, cy + 0.35, 112)
    blades = ""
    for k in range(4):
        blades += (f'<g transform="rotate({k * 90})"><path d="M0,-4 L-4,-60 Q4,-54 10,-62 Q8,-44 16,-40 Q8,-26 6,-6 Z" fill="{SCALE}" stroke="{OUT}" stroke-width="1.6" stroke-linejoin="round"/>'
                   f'<path d="M0,-6 L-3,-58" stroke="{GOLD}" stroke-width="2.4"/></g>')
    s += (f'<g transform="translate({hx:.1f},{hy:.1f}) scale(1,1.05) skewY(-10)"><g class="sails">{blades}</g>'
          f'<circle r="8" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/><circle r="3.4" fill="{EMBER}" class="rglow"/></g>')
    return s


def storehouse(gx=0, gy=0):
    """Dragon hoard vault: gold claw door and heaps of treasure."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.25, 1.6, 1.3, 32
    s += obsidian_wall(bx, by, bw, bd, bh, seed=451)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    x, y = L.at(0.8, 13)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="14" ry="15" fill="{GOLD}" stroke="{OUT}" stroke-width="2.4"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="11" fill="{OBS_DK}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{x - 6:.1f},{y - 6:.1f} q3,6 0,12 M{x:.1f},{y - 8:.1f} q3,8 0,16 M{x + 6:.1f},{y - 6:.1f} q3,6 0,12" stroke="{GOLD}" stroke-width="2.2" fill="none"/>'
    s += ember_window(R, 0.3, 14, 0.28, 12) + ember_window(R, 0.9, 14, 0.28, 12)
    s += scale_roof(bx, by, bw, bd, bh, 22, SCALE_DK, seed=452)
    # treasure heap
    x, y = P(gx + 1.6, gy + 1.7)
    s += f'<path d="M{x - 18:.1f},{y:.1f} Q{x:.1f},{y - 22:.1f} {x + 18:.1f},{y:.1f} Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.8"/>'
    for dx, dy in ((-8, -5), (2, -10), (9, -4), (-2, -3)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="2.6" fill="#FFE7A0" stroke="{OUT}" stroke-width=".8"/>'
    s += f'<path d="M{x + 3:.1f},{y - 15:.1f} l3,-5 3,5 -3,4 Z" fill="#D8342F" stroke="{OUT}" stroke-width="1"/>'
    return s


def seer_spire(gx=0, gy=0):
    """Dragonglass spire: an obsidian tower crowned by floating purple crystals and gold rings."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    cx, cy = gx + 0.95, gy + 0.95
    s += obsidian_wall(gx + 0.35, gy + 0.35, 1.2, 1.2, 26, col=OBS_DK, seed=461)
    s += needle(cx, cy, 26, 160, 22, OBS_LT)
    for (zz, rr, col, cls) in ((120, 30, DGLASS, "ring"), (160, 22, GOLD, "ring rev")):
        x, y = P(cx, cy, zz)
        s += (f'<g transform="translate({x:.1f},{y:.1f})"><ellipse rx="{rr}" ry="{rr * 0.3:.1f}" fill="none" stroke="{OUT}" stroke-width="4.4"/>'
              f'<ellipse rx="{rr}" ry="{rr * 0.3:.1f}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="10 6" class="{cls}"/></g>')
    x, y = P(cx, cy, 226)
    s += float_glass(x, y, 0.95) + float_glass(x - 30, y + 30, 0.4) + float_glass(x + 30, y + 26, 0.38)
    return s


def bakery(gx=0, gy=0):
    """Dragonfire bakery: obsidian ovens heated by a brazier of dragonfire."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.45, 1.25, 28
    s += obsidian_wall(bx, by, bw, bd, bh, col=OBS_LT, seed=471)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(L.quad(0.1, 0.8, 3, 18), "#1A1018", OUT, 1.8) + poly(L.quad(0.15, 0.75, 4, 10), "#FFB04A", None, 0, 'class="win"')
    for k in range(3):
        x, y = L.at(0.25 + k * 0.2, 6)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3" fill="#D98A3A" stroke="{OUT}" stroke-width="1"/>'
    s += poly(L.quad(0.95, 1.3, 0, 18), "#3A1E14", OUT, 1.8)
    s += ember_window(R, 0.35, 8, 0.3, 12)
    s += scale_roof(bx, by, bw, bd, bh, 22, JADE, seed=472)
    x, y = P(gx + 1.65, gy + 1.55)
    s += brazier(x, y, 1.1)
    return s


AGE4 = {
    "town_hall": (great_hall, 220),
    "cottage": (lambda gx=0, gy=0: home(gx, gy, SCALE, 411), 98),
    "cottage_red": (lambda gx=0, gy=0: home(gx, gy, JADE, 415), 98),
    "manor": (manor, 130),
    "workshop": (forge, 125),
    "windmill": (mill, 200),
    "storehouse": (storehouse, 95),
    "scholar_tower": (seer_spire, 250),
    "bakery": (bakery, 90),
}
