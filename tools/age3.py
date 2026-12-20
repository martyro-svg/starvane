"""Age III · The Starsteel Age: redesigned core buildings.

Age I was timber and turf, Age II pale stone and blue slate. In Age III the clan builds with starsteel plating,
teal rune-glass, steel roofs, copper storm coils, glass domes and hovering crystals. Everything glows a little more.
"""
import math

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 arched_window, door, ground_shadow, ellipse_r, crystal)
import buildings as B
from buildings_ages import glass_box, dome, needle

C = PAL
STEEL = "#7F8EA6"
STEEL_DK = "#56627A"
STEEL_LT = "#B9C6D6"
COPPER = "#D9834A"
TEAL = "#6FE3E0"
GOLD = "#E8B23A"


def plate_wall(bx, by, bw, bd, h, z=0, col=STEEL, seed=0):
    """Starsteel-plated walls: plate seams, rivets and a glowing rune band."""
    s = wall_box(bx, by, bw, bd, h, "plain", col, z=z, top=False, seed=seed)
    for side, ln in (("L", bw), ("R", bd)):
        F = Face(bx, by, bw, bd, z, side)
        n = max(2, int(ln / 0.4))
        for k in range(1, n):
            s += line(F.at(ln * k / n, 0), F.at(ln * k / n, h), shade(col, -0.25), 1.2)
        s += line(F.at(0, h * 0.5), F.at(ln, h * 0.5), shade(col, -0.25), 1.2)
        for k in range(n):
            for v in (3, h - 3):
                x, y = F.at(ln * (k + 0.5) / n, v)
                s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.1" fill="{shade(col, 0.35)}"/>'
        s += line(F.at(0, h * 0.5 + 3), F.at(ln, h * 0.5 + 3), C["rune"], 1.8, 0.9, 'class="rglow"')
    return s


def glass_strip(F, u0, u1, v0, v1):
    """A band of teal rune-glass windows set into a wall face."""
    s = poly(F.quad(u0, u1, v0, v1), TEAL, OUT, 1.6, 'class="win rwin"')
    n = max(2, int((u1 - u0) / 0.22))
    for k in range(1, n):
        u = u0 + (u1 - u0) * k / n
        s += line(F.at(u, v0), F.at(u, v1), STEEL_DK, 1.4)
    s += poly(F.quad(u0 + (u1 - u0) * 0.1, u0 + (u1 - u0) * 0.25, v0 + 1, v1 - 1), "#FFFFFF", None, 0, 'opacity=".35"')
    return s


def coil(cx, cy, z, h, r=0.16):
    """Copper storm coil with a crackling spark on top."""
    s = cylinder(cx, cy, r * 0.55, h, STEEL_DK, z=z, cap=True)
    rx, ry = ellipse_r(r)
    for k in range(5):
        x, y = P(cx, cy, z + 6 + k * (h - 10) / 5)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{OUT}" stroke-width="4"/>'
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{COPPER}" stroke-width="2.2"/>'
    x, y = P(cx, cy, z + h + 6)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    s += f'<path d="M{x - 8:.1f},{y - 4:.1f} l4,3 -3,2 5,4 M{x + 8:.1f},{y - 6:.1f} l-4,3 3,2 -5,4" stroke="#E6FDFF" stroke-width="1.6" fill="none" class="spark"/>'
    return s


def hover_crystal(x, y, scale=0.7, col=None):
    return f'<g class="hover">{crystal(x, y, scale, col or C["rune"])}</g><ellipse cx="{x:.1f}" cy="{y + 26 * scale:.1f}" rx="{12 * scale:.1f}" ry="{4 * scale:.1f}" fill="{C["rune"]}" fill-opacity=".25"/>'


# ---------------------------------------------------------------- Great Hall
def great_hall(gx=0, gy=0):
    fx, fy, fw, fd = gx, gy + 1.0, 4.0, 3.0      # foundation = exactly the hall's 4x3 tiles (no unusable strip around it)
    s = ground_shadow(fx, fy, fw, fd)
    pz = 14
    s += wall_box(fx, fy, fw, fd, pz, "plain", STEEL_DK, seed=301)
    for side in ("L", "R"):
        F = Face(fx, fy, fw, fd, 0, side)
        s += line(F.at(0.1, 7), F.at((fw if side == "L" else fd) - 0.1, 7), C["rune"], 2.4, 1, 'class="rglow"')
    # stairs of light
    for k in range(3):
        s += wall_box(gx + 1.35, gy + 4.0 - 0.18 * (k + 1), 1.3, 0.18, pz - 4 * k, "plain", STEEL_LT, seed=302)
    # main hall: plated ground floor, glass upper floor, steel roof
    hx, hy, hw, hd = gx + 0.45, gy + 1.3, 3.15, 2.25
    s += plate_wall(hx, hy, hw, hd, 28, z=pz, seed=305)
    s += glass_box(hx, hy, hw, hd, 24, z=pz + 28, tint="#7FE0F0", rows=2)
    L, R = Face(hx, hy, hw, hd, pz, "L"), Face(hx, hy, hw, hd, pz, "R")
    # grand arched portal with gold frame
    s += poly(L.quad(1.25, 1.9, 0, 24), "#1B2433", OUT, 2.2)
    s += poly(L.quad(1.33, 1.82, 0, 20), C["rune"], None, 0, 'opacity=".55" class="rglow"')
    s += line(L.at(1.25, 24), L.at(1.9, 24), GOLD, 3)
    s += glass_strip(L, 0.2, 1.0, 8, 20) + glass_strip(L, 2.15, 2.95, 8, 20) + glass_strip(R, 0.3, 1.95, 8, 20)
    s += roof_gable(hx, hy, hw, hd, pz + 52, 50, STEEL, "steel", seed=306)
    # roof ridge coils
    for u in (0.9, 2.3):
        s += coil(hx + u, hy + hd / 2, pz + 52 + 44, 22, 0.1)
    x, y = P(hx + hw / 2, hy + hd / 2, pz + 52 + 50 + 28)
    s += (f'<g transform="translate({x:.1f},{y:.1f})"><ellipse rx="34" ry="10" fill="none" stroke="{OUT}" stroke-width="5"/>'
          f'<ellipse rx="34" ry="10" fill="none" stroke="{C["rune"]}" stroke-width="2.6" stroke-dasharray="14 8" class="ring"/>'
          f'<ellipse rx="24" ry="7" fill="none" stroke="{GOLD}" stroke-width="2" class="ring"/></g>')
    s += hover_crystal(x, y - 24, 1.0)
    # crystal pylons and banners at the front
    for (u, v) in ((0.25, 3.8), (3.8, 3.8)):
        x, y = P(gx + u, gy + v, pz)
        s += f'<path d="M{x - 5:.1f},{y:.1f} L{x - 3:.1f},{y - 26:.1f} H{x + 3:.1f} L{x + 5:.1f},{y:.1f} Z" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.6"/>'
        s += hover_crystal(x, y - 44, 0.6)
    x, y = P(gx + 3.85, gy + 2.0, pz)
    s += B.rune_banner(x, y, "#14A3A3", 70, 1.3)
    return s


# ---------------------------------------------------------------- homes
def home(gx=0, gy=0, roof=STEEL, seed=311):
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd = gx + 0.22, gy + 0.3, 1.5, 1.35
    s += plate_wall(bx, by, bw, bd, 16, seed=seed)
    s += glass_box(bx - 0.04, by - 0.03, bw + 0.07, bd + 0.06, 16, z=16, tint="#7FE0F0", rows=1)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(L.quad(0.85, 1.2, 0, 13), "#1B2433", OUT, 1.8) + poly(L.quad(0.9, 1.15, 0, 10), C["rune"], None, 0, 'opacity=".5"')
    s += glass_strip(R, 0.25, 1.1, 4, 11)
    s += roof_gable(bx - 0.04, by - 0.03, bw + 0.07, bd + 0.06, 32, 26, roof, "steel", seed=seed + 2)
    # rune solar panel on the roof
    x, y = P(bx + 0.5, by + 0.5, 46)
    s += f'<path d="M{x - 12:.1f},{y:.1f} l12,-6 12,6 -12,6 Z" fill="#2C3A6E" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 6:.1f},{y - 3:.1f} l12,6 M{x:.1f},{y - 6:.1f} v12" stroke="{C["rune"]}" stroke-width="1" class="rglow"/>'
    return s


def manor(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.1, gy + 0.3, 1.6, 1.45
    s += plate_wall(bx, by, bw, bd, 22, seed=321)
    s += glass_box(bx, by, bw, bd, 22, z=22, tint="#7FE0F0", rows=2)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(L.quad(0.6, 0.95, 0, 17), "#1B2433", OUT, 1.8) + line(L.at(0.6, 17), L.at(0.95, 17), GOLD, 2.4)
    s += glass_strip(L, 0.1, 0.45, 6, 15) + glass_strip(L, 1.1, 1.5, 6, 15) + glass_strip(R, 0.3, 1.2, 6, 15)
    s += roof_gable(bx, by, bw, bd, 44, 30, STEEL, "steel", seed=323)
    return s


# ---------------------------------------------------------------- producers
def forge(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.2, 1.35, 1.55, 34
    s += plate_wall(bx, by, bw, bd, bh, col=STEEL_DK, seed=331)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(R.quad(0.3, 1.25, 0, 24), "#1B2433", OUT, 2)
    s += poly(R.quad(0.4, 1.15, 0, 14), "#FF9F2E", None, 0, 'class="rglow"')
    s += poly(R.quad(0.55, 1.0, 0, 7), "#FFE15A", None, 0)
    s += glass_strip(L, 0.2, 1.15, 14, 26)
    s += roof_gable(bx, by, bw, bd, bh, 22, STEEL, "steel", seed=332)
    # coil chimney stack
    s += cylinder(bx + 0.3, by + 0.4, 0.18, 56, STEEL, z=bh + 6, cap=True)
    x, y = P(bx + 0.3, by + 0.4, bh + 62)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7" ry="3.4" fill="#FF9F2E" class="rglow"/><g class="smoke"><circle cx="{x:.1f}" cy="{y - 10:.1f}" r="6" fill="#DDE3EE" opacity=".8"/><circle cx="{x + 6:.1f}" cy="{y - 20:.1f}" r="8" fill="#DDE3EE" opacity=".55"/></g>'
    s += coil(bx + 0.9, by + 0.4, bh + 6, 30, 0.12)
    # robotic forge arm over the anvil
    x, y = P(gx + 1.7, gy + 1.7)
    s += path(f"M{x - 13:.1f},{y - 8:.1f} h20 q4,0 6,-5 h-27 Z", "#5A6070", OUT, 1.6) + path(f"M{x - 5:.1f},{y:.1f} h10 l-2,-8 h-6 Z", "#3A3F4C", OUT, 1.4)
    s += line((x + 14, y - 2), (x + 14, y - 30), OUT, 6) + line((x + 14, y - 2), (x + 14, y - 30), STEEL_LT, 3.4)
    s += line((x + 14, y - 30), (x - 2, y - 22), OUT, 5) + line((x + 14, y - 30), (x - 2, y - 22), STEEL_LT, 3)
    s += f'<circle cx="{x + 14:.1f}" cy="{y - 30:.1f}" r="3.4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2"/><path d="M{x - 2:.1f},{y - 22:.1f} l-3,6 6,0 Z" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.2"/>'
    s += f'<circle cx="{x - 4:.1f}" cy="{y - 12:.1f}" r="1.6" fill="#FFE15A" class="spark"/><circle cx="{x + 2:.1f}" cy="{y - 14:.1f}" r="1.2" fill="#4FF3FF" class="spark"/>'
    return s


def mill(gx=0, gy=0):
    """Rune wind turbine: a starsteel mast with three glowing blades, plus a glass grain silo."""
    s = ground_shadow(gx + 0.25, gy + 0.25, 1.5, 1.5)
    s += glass_box(gx + 0.22, gy + 1.25, 0.62, 0.55, 22, tint="#F2D35A", rows=2)
    s += roof_gable(gx + 0.22, gy + 1.25, 0.62, 0.55, 22, 10, STEEL, "steel", seed=341)
    cx, cy = gx + 1.05, gy + 0.95
    s += cylinder(cx, cy, 0.42, 14, STEEL_DK, mat="plain", cap=True, seed=342)
    x0, y0 = P(cx, cy, 14)
    s += poly([(x0 - 7, y0), (x0 - 3, y0 - 110), (x0 + 3, y0 - 110), (x0 + 7, y0)], grad(STEEL_LT, "left"), OUT, 2)
    for k in range(4):
        s += line((x0 - 5 + k * 0.6, y0 - 20 - k * 24), (x0 + 5 - k * 0.6, y0 - 20 - k * 24), C["rune"], 1.6, 1, 'class="rglow"')
    hx, hy = x0 + 4, y0 - 114
    s += f'<rect x="{hx - 10:.1f}" y="{hy - 6:.1f}" width="22" height="12" rx="5" fill="{STEEL}" stroke="{OUT}" stroke-width="1.8"/>'
    blades = ""
    for k in range(3):
        blades += (f'<g transform="rotate({k * 120})"><path d="M-3,-4 Q-6,-34 0,-64 Q7,-36 3,-4 Z" fill="#F4F7FF" stroke="{OUT}" stroke-width="1.6"/>'
                   f'<path d="M0,-12 Q-1,-36 0,-58" stroke="{C["rune"]}" stroke-width="2" fill="none" class="rglow"/></g>')
    s += (f'<g transform="translate({hx - 4:.1f},{hy:.1f}) scale(.97,1.02) skewY(-10)"><g class="sails">{blades}</g>'
          f'<circle r="7" fill="{GOLD}" stroke="{OUT}" stroke-width="1.6"/><circle r="3.2" fill="{C["rune"]}" class="rglow"/></g>')
    return s


def storehouse(gx=0, gy=0):
    """Starsteel vault: round vault door with a gold rim, and supply crates hovering on rune pads."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.12, gy + 0.25, 1.6, 1.3, 32
    s += plate_wall(bx, by, bw, bd, bh, col=STEEL, seed=351)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    x, y = L.at(0.8, 13)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="14" ry="15" fill="{GOLD}" stroke="{OUT}" stroke-width="2.4"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="11" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{x - 7:.1f},{y:.1f} h14 M{x:.1f},{y - 8:.1f} v16" stroke="{C["rune"]}" stroke-width="2" class="rglow"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{GOLD}" stroke="{OUT}" stroke-width="1"/>'
    s += glass_strip(R, 0.25, 1.05, 16, 26)
    s += roof_gable(bx, by, bw, bd, bh, 20, STEEL_DK, "steel", seed=352)
    # hovering crates on rune pads
    for (u, v, z) in ((1.75, 1.55, 14), (1.5, 1.8, 8)):
        x, y = P(gx + u, gy + v)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="4" fill="{C["rune"]}" fill-opacity=".35" stroke="{C["rune"]}" stroke-width="1.2" class="rglow"/>'
        s += f'<g class="hover"><rect x="{x - 8:.1f}" y="{y - z - 14:.1f}" width="16" height="13" rx="2" fill="{STEEL_LT}" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 8:.1f},{y - z - 8:.1f} h16" stroke="{C["rune"]}" stroke-width="1.6"/></g>'
    s += coil(gx + 0.25, gy + 0.3, 0, 54, 0.13)
    return s


def seer_spire(gx=0, gy=0):
    """Seer's Needle: a glass-domed observatory base with a tall needle and two counter-rotating rune rings."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    cx, cy = gx + 0.95, gy + 0.95
    s += plate_wall(gx + 0.35, gy + 0.35, 1.2, 1.2, 22, col=STEEL_DK, seed=361)
    s += dome(cx, cy, 0.55, 22, 30, "#9D7BFF")
    s += needle(cx, cy, 58, 150, 18, STEEL_LT)
    for (zz, rr, col, cls) in ((110, 30, C["aether"], "ring"), (150, 22, GOLD, "ring rev")):
        x, y = P(cx, cy, zz)
        s += (f'<g transform="translate({x:.1f},{y:.1f})"><ellipse rx="{rr}" ry="{rr * 0.3:.1f}" fill="none" stroke="{OUT}" stroke-width="4.4"/>'
              f'<ellipse rx="{rr}" ry="{rr * 0.3:.1f}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="10 6" class="{cls}"/></g>')
    x, y = P(cx, cy, 222)
    s += hover_crystal(x, y, 0.9, C["aether"])
    for k in range(6):
        a = k * 60
        x2 = x + 24 * math.cos(math.radians(a)); y2 = y + 8 * math.sin(math.radians(a))
        s += f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.6" fill="#FFFFFF" class="twinkle"/>'
    return s


def bakery(gx=0, gy=0):
    """Glass-fronted rune bakery with a copper steam oven."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.45, 1.25, 28
    s += plate_wall(bx, by, bw, bd, bh, col=STEEL_LT, seed=371)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += glass_strip(L, 0.1, 0.8, 3, 20)
    s += poly(L.quad(0.95, 1.3, 0, 18), "#1B2433", OUT, 1.8) + poly(L.quad(1.0, 1.25, 0, 15), "#FFD27A", None, 0, 'opacity=".75"')
    s += glass_strip(R, 0.3, 1.0, 8, 20)
    # bread display behind the glass
    for k in range(3):
        x, y = L.at(0.25 + k * 0.2, 6)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3" fill="#D98A3A" stroke="{OUT}" stroke-width="1"/>'
    s += roof_gable(bx, by, bw, bd, bh, 22, COPPER, "steel", seed=372)
    # copper steam oven in the yard
    x, y = P(gx + 1.65, gy + 1.55)
    s += f'<path d="M{x - 15:.1f},{y:.1f} V{y - 18:.1f} Q{x:.1f},{y - 30:.1f} {x + 15:.1f},{y - 18:.1f} V{y:.1f} Z" fill="{COPPER}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<rect x="{x - 7:.1f}" y="{y - 14:.1f}" width="14" height="10" rx="3" fill="#FF9F2E" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    s += line((x + 8, y - 26), (x + 8, y - 42), OUT, 5) + line((x + 8, y - 26), (x + 8, y - 42), STEEL, 3)
    s += f'<g class="smoke"><circle cx="{x + 8:.1f}" cy="{y - 50:.1f}" r="6" fill="#FFFFFF" opacity=".85"/><circle cx="{x + 14:.1f}" cy="{y - 60:.1f}" r="8" fill="#FFFFFF" opacity=".6"/></g>'
    return s


AGE3 = {
    "town_hall": (great_hall, 200),
    "cottage": (lambda gx=0, gy=0: home(gx, gy, STEEL, 311), 92),
    "cottage_red": (lambda gx=0, gy=0: home(gx, gy, COPPER, 315), 92),
    "manor": (manor, 125),
    "workshop": (forge, 120),
    "windmill": (mill, 200),
    "storehouse": (storehouse, 95),
    "scholar_tower": (seer_spire, 240),
    "bakery": (bakery, 85),
}
