"""Age II · Age of Jarls: redesigned core buildings.

Age I was timber and turf. In Age II the clan builds in pale stone with blue slate roofs, gold trim,
tall towers and brighter rune light. Every core building is redrawn, so reaching Age II changes the
whole village at once.
"""
import math

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 arched_window, door, ground_shadow, ellipse_r, rune_strip, crystal, round_shield)
import buildings as B

C = PAL
STONE = "#C9CFD9"      # pale dressed stone
STONE_DK = "#9AA3B2"
SLATE = "#46557A"      # blue slate roofs
GOLD = "#E8B23A"
PLASTER = "#EFE8DA"


def gold_band(face, v, u0, u1):
    return line(face.at(u0, v), face.at(u1, v), OUT, 4.4) + line(face.at(u0, v), face.at(u1, v), GOLD, 2.4)


def rune_rings(cx, cy, r, zs):
    rx, ry = ellipse_r(r)
    s = ""
    for z in zs:
        x, y = P(cx, cy, z)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", OUT, 4)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2, 'class="rglow"')
    return s


def lantern_post(x, y, h=30):
    s = line((x, y), (x, y - h), OUT, 4.4) + line((x, y), (x, y - h), "#4A5262", 2.4)
    s += line((x, y - h), (x + 7, y - h), OUT, 2.4)
    s += f'<path d="M{x + 3},{y - h + 2} h8 l-1,10 h-6 Z" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    s += f'<path d="M{x + 2},{y - h + 2} h10 l-2,-4 h-6 Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.2"/>'
    return s


# ---------------------------------------------------------------- Great Hall
def great_hall(gx=0, gy=0, vane=True):
    fx, fy, fw, fd = gx, gy + 1.0, 4.0, 3.0      # foundation = exactly the hall's 4x3 tiles (no unusable strip around it)
    s = ground_shadow(fx, fy, fw, fd)
    pz = 14
    s += wall_box(fx, fy, fw, fd, pz, "stone", STONE_DK, seed=201)
    s += rune_strip(Face(fx, fy, fw, fd, 0, "L"), 7, 0.2, fw - 0.2, 10, seed=1)
    s += rune_strip(Face(fx, fy, fw, fd, 0, "R"), 7, 0.2, fd - 0.2, 10, seed=4)
    # grand stairs
    for k in range(3):
        s += wall_box(gx + 1.3 + k * 0.05, gy + 4.0 - 0.18 * (k + 1), 1.4 - k * 0.1, 0.18, pz - 4 * k, "stone", STONE, seed=202 + k)
    # main hall: stone ground floor, timber-framed upper floor
    hx, hy, hw, hd = gx + 0.4, gy + 1.25, 3.2, 2.3
    s += wall_box(hx, hy, hw, hd, 26, "stone", STONE, z=pz, top=False, seed=205)
    s += wall_box(hx, hy, hw, hd, 26, "plaster", PLASTER, z=pz + 26, top=False, seed=206)
    L, R = Face(hx, hy, hw, hd, pz, "L"), Face(hx, hy, hw, hd, pz, "R")
    s += door(L, 1.3, 0.6, 30)
    for u in (0.3, 0.75, 2.2, 2.65):
        s += arched_window(L, u, 7, 0.28, 14, rune=True)
    for u in (0.35, 1.0, 1.65):
        s += arched_window(R, u, 7, 0.3, 14, rune=True)
    L2, R2 = Face(hx, hy, hw, hd, pz + 26, "L"), Face(hx, hy, hw, hd, pz + 26, "R")
    for u in (0.35, 0.95, 1.55, 2.15, 2.75):
        s += arched_window(L2, u, 6, 0.24, 13)
    for u in (0.45, 1.25):
        s += arched_window(R2, u, 6, 0.28, 13)
    s += gold_band(L, 26, 0, hw) + gold_band(R, 26, 0, hd)
    for k, u in enumerate((0.15, 0.55, 0.95, 2.05, 2.45, 2.85)):
        x, y = L.at(u + 0.08, 22)
        s += round_shield(x, y, 6, [C["banner_r"], C["banner_b"], GOLD][k % 3])
    s += roof_gable(hx, hy, hw, hd, pz + 52, 56, SLATE, "shingle", seed=207)
    # crown crystal on the ridge
    x, y = P(hx + hw / 2, hy + hd / 2, pz + 52 + 56 + 24)
    if vane: s += (f'<g class="hover"><g transform="translate({x:.1f},{y:.1f})"><ellipse rx="30" ry="9" fill="none" stroke="{OUT}" stroke-width="5"/>'
          f'<ellipse rx="30" ry="9" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-dasharray="12 7" class="ring"/></g>'
          f'{crystal(x, y, 1.1, C["rune"])}{B.weathervane(x, y - 18, 22)}</g>')
    # banners and braziers
    for (bxp, byp, col) in ((gx + 0.2, gy + 3.8, C["banner_b"]), (gx + 3.8, gy + 3.8, GOLD), (gx + 3.8, gy + 1.9, C["banner_b"])):
        bx, by = P(bxp, byp, pz)
        s += B.rune_banner(bx, by, col, 66, 1.3)
    s += B.brazier(gx + 1.15, gy + 3.85, pz, 0.9) + B.brazier(gx + 2.85, gy + 3.85, pz, 0.9)
    return s


# ---------------------------------------------------------------- homes
def home(gx=0, gy=0, roof=SLATE, seed=211):
    """Clean, simple Age II house: pale stone ground floor, smooth upper floor, slate roof, one chimney."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd = gx + 0.22, gy + 0.3, 1.5, 1.35
    s += wall_box(bx, by, bw, bd, 15, "stone", STONE, top=False, seed=seed)
    s += wall_box(bx, by, bw, bd, 16, "plain", "#F4F0E6", z=15, top=False, seed=seed + 1)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.95, 0.34, 17)
    s += arched_window(L, 0.3, 4, 0.3, 9, rune=True)
    s += arched_window(R, 0.5, 4, 0.32, 9, rune=True)
    L2, R2 = Face(bx, by, bw, bd, 15, "L"), Face(bx, by, bw, bd, 15, "R")
    s += arched_window(L2, 0.55, 4, 0.3, 9)
    s += gold_band(L2, 0, 0, bw) + gold_band(R2, 0, 0, bd)
    s += B.chimney(bx + 1.1, by + 0.25, 40, 12)
    s += roof_gable(bx, by, bw, bd, 31, 28, roof, "slate", seed=seed + 2)
    return s


def manor(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.1, gy + 0.3, 1.6, 1.45
    s += wall_box(bx, by, bw, bd, 22, "stone", STONE, top=False, seed=221)
    s += wall_box(bx, by, bw, bd, 22, "plaster", PLASTER, z=22, top=False, seed=222)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.65, 0.38, 20)
    for u in (0.15, 1.2):
        s += arched_window(L, u, 6, 0.28, 12, rune=True)
    s += arched_window(R, 0.5, 6, 0.3, 12, rune=True)
    L2 = Face(bx, by, bw, bd, 22, "L")
    for u in (0.2, 0.7, 1.2):
        s += arched_window(L2, u, 5, 0.24, 11)
    s += gold_band(L, 22, 0, bw) + gold_band(R, 22, 0, bd)
    s += roof_gable(bx, by, bw, bd, 44, 32, SLATE, "slate", seed=223)
    # corner turret
    return s


# ---------------------------------------------------------------- producers
def forge(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.2, 1.35, 1.55, 32
    s += wall_box(bx, by, bw, bd, bh, "stone", STONE, top=False, seed=231)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(R.quad(0.3, 1.2, 0, 22), "#1B2433", OUT, 2)
    s += poly(R.quad(0.4, 1.1, 0, 12), "#FF9F2E", None, 0, 'opacity=".9" class="rglow"')
    s += poly(R.quad(0.5, 1.0, 0, 6), "#FFE15A", None, 0, 'opacity=".9"')
    s += arched_window(L, 0.4, 9, 0.32, 13, rune=True)
    s += rune_strip(L, 26, 0.1, 1.25, 4, seed=5)
    s += gold_band(R, 24, 0, bd)
    # tall twin chimneys with glowing caps
    for (cxp, cyp, hh) in ((bx + 0.25, by + 0.35, 34), (bx + 0.25, by + 0.95, 26)):
        s += wall_box(cxp, cyp, 0.26, 0.26, hh, "stone", STONE_DK, z=bh + 8, seed=232)
        x, y = P(cxp + 0.13, cyp + 0.13, bh + 8 + hh)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="3" fill="#FF9F2E" class="rglow"/>'
        s += (f'<g class="smoke"><circle cx="{x:.1f}" cy="{y - 8:.1f}" r="6" fill="#DDE3EE" opacity=".8"/>'
              f'<circle cx="{x + 6:.1f}" cy="{y - 18:.1f}" r="8" fill="#DDE3EE" opacity=".55"/></g>')
    s += roof_gable(bx, by, bw, bd, bh, 24, SLATE, "slate", seed=233)
    # anvil, ingots and a gold banner
    x, y = P(gx + 1.7, gy + 1.7)
    s += path(f"M{x - 5:.1f},{y:.1f} h10 l-2,-8 h-6 Z", "#3A3F4C", OUT, 1.4)
    s += path(f"M{x - 13:.1f},{y - 8:.1f} h20 q4,0 6,-5 h-27 Z", "#5A6070", OUT, 1.6)
    for k in range(3):
        x2, y2 = P(gx + 1.7, gy + 0.5 + k * 0.28, 4)
        s += path(f"M{x2 - 8:.1f},{y2 + 3:.1f} h16 l-3,-6 h-10 Z", grad(C["steel_lt"], "top"), OUT, 1.3)
    return s


def mill(gx=0, gy=0):
    s = ground_shadow(gx + 0.25, gy + 0.25, 1.5, 1.5)
    cx, cy = gx + 1, gy + 1
    s += cylinder(cx, cy, 0.62, 80, STONE, mat="stone", cap=False, seed=243)
    rx, ry = ellipse_r(0.62)
    for zz in (26, 54):
        x, y = P(cx, cy, zz)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", OUT, 5)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", GOLD, 2.6)
    s += rune_rings(cx, cy, 0.62, (40,))
    s += door(Face(cx - 0.44, cy - 0.44, 0.88, 0.88, 0, "L"), 0.25, 0.34, 18)
    for zz in (34, 62):
        x, y = P(cx, cy, zz)
        s += f'<rect x="{x - 16:.1f}" y="{y - 12:.1f}" width="8" height="11" rx="4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="2" class="win rwin"/>'
    s += cone_roof(cx, cy, 0.62, 80, 34, SLATE)
    hx, hy = P(cx + 0.5, cy + 0.5, 90)
    blades = ""
    for k in range(4):
        blades += (f'<g transform="rotate({k * 90})">'
                   f'<rect x="-2.4" y="-56" width="4.8" height="54" fill="{C["dtimber"]}" stroke="{OUT}" stroke-width="1.4"/>'
                   f'<rect x="2.4" y="-54" width="14" height="42" fill="#F4F1E8" stroke="{OUT}" stroke-width="1.4"/>'
                   f'<line x1="16" y1="-53" x2="16" y2="-13" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>'
                   f'<line x1="2.4" y1="-33" x2="16" y2="-33" stroke="{GOLD}" stroke-width="1.6"/></g>')
    s += (f'<g transform="translate({hx:.1f},{hy:.1f}) scale(1.1,1.02) skewY(-12)"><g class="sails">{blades}</g>'
          f'<circle r="7" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/><circle r="3.4" fill="{C["rune"]}" class="rglow"/></g>')
    return s


def storehouse(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.25, 1.65, 1.3, 30
    s += wall_box(bx, by, bw, bd, bh, "stone", STONE, top=False, seed=251)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    # big double door with a gold rune lock
    s += poly(L.quad(0.55, 1.1, 0, 22), shade(C["wood"], -0.2), OUT, 2)
    s += line(L.at(0.825, 0), L.at(0.825, 22), OUT, 1.6)
    x, y = L.at(0.825, 11)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="{C["rune"]}" class="rglow"/>'
    s += arched_window(R, 0.5, 12, 0.3, 11, rune=True)
    s += gold_band(L, 24, 0, bw) + gold_band(R, 24, 0, bd)
    s += roof_gable(bx, by, bw, bd, bh, 24, SLATE, "slate", seed=252)
    return s


def seer_spire(gx=0, gy=0):
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    cx, cy = gx + 0.8, gy + 0.8
    s += cylinder(cx, cy, 0.52, 104, STONE, mat="stone", cap=False, seed=263)
    s += rune_rings(cx, cy, 0.52, (14, 58, 100))
    for zz in (30, 52, 80):
        x, y = P(cx, cy, zz)
        s += f'<rect x="{x - 4:.1f}" y="{y - 13:.1f}" width="8" height="14" rx="4" fill="{C["aether"]}" stroke="{OUT}" stroke-width="2" class="win rwin"/>'
    # observatory dome with a telescope
    rx, ry = ellipse_r(0.6)
    x, y = P(cx, cy, 104)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 3:.1f}" ry="{ry + 2:.1f}" fill="{GOLD}" stroke="{OUT}" stroke-width="2"/>'
    d = f"M{x - rx:.1f},{y:.1f} C{x - rx:.1f},{y - 44:.1f} {x + rx:.1f},{y - 44:.1f} {x + rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x - rx:.1f},{y:.1f} Z"
    s += path(d, grad("#5B6FB8", "cyl"), OUT, 2.2)
    s += path(f"M{x - 4:.1f},{y - 30:.1f} L{x + 4:.1f},{y - 30:.1f} L{x + 3:.1f},{y:.1f} L{x - 3:.1f},{y:.1f} Z", C["rune"], None, 0, 'opacity=".7" class="rglow"')
    s += line((x + 4, y - 22), (x + 26, y - 40), OUT, 7) + line((x + 4, y - 22), (x + 26, y - 40), GOLD, 4)
    for k in range(5):
        a = k * 72
        sx2 = x + 14 * math.cos(math.radians(a)); sy2 = y - 20 + 6 * math.sin(math.radians(a))
        s += f'<circle cx="{sx2:.1f}" cy="{sy2:.1f}" r="1.6" fill="#FFFFFF" opacity=".9"/>'
    # double floating rings and crystal
    x, y = P(cx, cy, 176)
    s += (f'<g transform="translate({x:.1f},{y:.1f})"><ellipse rx="26" ry="8" fill="none" stroke="{OUT}" stroke-width="4.4"/>'
          f'<ellipse rx="26" ry="8" fill="none" stroke="{C["aether"]}" stroke-width="2.2" class="ring"/>'
          f'<ellipse rx="18" ry="5.4" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 5" class="ring"/></g>')
    s += crystal(x, y, 0.9, C["aether"])
    return s


def bakery(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.45, 1.25, 28
    s += wall_box(bx, by, bw, bd, bh, "stone", STONE, top=False, seed=271)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.95, 0.34, 18)
    s += arched_window(L, 0.25, 6, 0.34, 12)
    s += arched_window(R, 0.45, 6, 0.36, 12)
    s += gold_band(L, 22, 0, bw) + gold_band(R, 22, 0, bd)
    # striped awning over the window
    a, b = L.at(0.15, 22), L.at(0.75, 22)
    c, d = L.at(0.75, 15), L.at(0.15, 15)
    d2 = (d[0] - 6, d[1] + 8); c2 = (c[0] - 6, c[1] + 8)
    s += poly([a, b, c2, d2], "#F4F1E8", OUT, 1.6)
    for k in range(1, 4, 2):
        t0, t1 = k / 4, (k + 1) / 4
        p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0); p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
        q1 = (d2[0] + (c2[0] - d2[0]) * t1, d2[1] + (c2[1] - d2[1]) * t1); q0 = (d2[0] + (c2[0] - d2[0]) * t0, d2[1] + (c2[1] - d2[1]) * t0)
        s += poly([p0, p1, q1, q0], C["banner_b"], None, 0)
    s += B.chimney(bx + 1.0, by + 0.3, bh + 10, 16)
    s += roof_gable(bx, by, bw, bd, bh, 24, SLATE, "slate", seed=272)
    return s


# key -> (generator, bubble height)
AGE2 = {
    "town_hall": (great_hall, 190),
    "cottage": (lambda gx=0, gy=0: home(gx, gy, SLATE, 211), 100),
    "cottage_red": (lambda gx=0, gy=0: home(gx, gy, "#9E3B2E", 215), 100),
    "manor": (manor, 135),
    "workshop": (forge, 105),
    "windmill": (mill, 200),
    "storehouse": (storehouse, 100),
    "scholar_tower": (seer_spire, 220),
    "bakery": (bakery, 85),
}
