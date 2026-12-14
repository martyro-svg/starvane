"""Age III (eras 11–15) research buildings: starsteel plating, rune-glass, storm coils and hovering crystals."""
import math
import random

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 ground_shadow, ellipse_r, crystal)
import buildings as B
from buildings_ages import glass_box, dome, needle
from age3 import STEEL, STEEL_DK, STEEL_LT, COPPER, TEAL, GOLD, plate_wall, glass_strip, coil, hover_crystal

C = PAL


def _pad(gx, gy, col, seed, specks):
    """Steel deck with a glowing rune edge (Age III ground plate)."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], col, OUT, 1.4)
    s += path(f"M{P(gx + 0.06, gy + 1.94)[0]:.1f},{P(gx + 0.06, gy + 1.94)[1]:.1f} L{P(gx + 1.94, gy + 1.94)[0]:.1f},{P(gx + 1.94, gy + 1.94)[1]:.1f} L{P(gx + 1.94, gy + 0.06)[0]:.1f},{P(gx + 1.94, gy + 0.06)[1]:.1f}",
              "none", C["rune"], 1.6, 'class="rglow"')
    rnd = random.Random(seed)
    for _ in range(12):
        x, y = P(gx + rnd.uniform(0.2, 1.8), gy + rnd.uniform(0.2, 1.8))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(3, 6):.1f}" ry="{rnd.uniform(1.4, 2.6):.1f}" fill="{rnd.choice(specks)}"/>'
    return s


def _hall(bx, by, bw, bd, h, roof=STEEL, col=STEEL, glass=0, seed=0):
    s = plate_wall(bx, by, bw, bd, h, col=col, seed=seed)
    top = h
    if glass:
        s += glass_box(bx, by, bw, bd, glass, z=h, tint="#7FE0F0", rows=1)
        top = h + glass
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    return s, L, R, top


def _tank(x, y, h, col):
    s = f'<rect x="{x - 9:.1f}" y="{y - h:.1f}" width="18" height="{h}" rx="8" fill="#DFF6FF" fill-opacity=".55" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<rect x="{x - 7:.1f}" y="{y - h * 0.62:.1f}" width="14" height="{h * 0.62 - 2:.1f}" rx="6" fill="{col}" class="rglow"/>'
    s += f'<circle cx="{x - 2:.1f}" cy="{y - h * 0.4:.1f}" r="1.8" fill="#FFFFFF" class="twinkle"/><circle cx="{x + 2:.1f}" cy="{y - h * 0.55:.1f}" r="1.2" fill="#FFFFFF" class="twinkle"/>'
    s += f'<rect x="{x - 10:.1f}" y="{y - h - 4:.1f}" width="20" height="6" rx="2" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.4"/>'
    return s


# ---------------------------------------------------------------- Era 11 · Aether Alchemy
def aether_well(gx=0, gy=0):
    s = _pad(gx, gy, "#5E7A86", 1101, ["#4E6A76", "#6E8A96"])
    x, y = P(gx + 0.9, gy + 1.0)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="40" ry="18" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 2:.1f}" rx="32" ry="13" fill="#7DFF9A" class="rglow"/><ellipse cx="{x - 8:.1f}" cy="{y - 5:.1f}" rx="12" ry="4" fill="#E6FFF0" opacity=".6"/>'
    # pump rig
    px, py = P(gx + 1.55, gy + 0.5)
    s += f'<rect x="{px - 10:.1f}" y="{py - 46:.1f}" width="20" height="46" rx="3" fill="{STEEL}" stroke="{OUT}" stroke-width="1.8"/>'
    s += line((px - 10, py - 20), (px + 10, py - 20), C["rune"], 1.8, 1, 'class="rglow"')
    s += f'<path d="M{px - 10:.1f},{py - 36:.1f} Q{x + 10:.1f},{py - 50:.1f} {x + 6:.1f},{y - 10:.1f}" stroke="{OUT}" stroke-width="6" fill="none"/><path d="M{px - 10:.1f},{py - 36:.1f} Q{x + 10:.1f},{py - 50:.1f} {x + 6:.1f},{y - 10:.1f}" stroke="{COPPER}" stroke-width="3" fill="none"/>'
    s += _tank(px - 26, py + 10, 30, "#7DFF9A")
    return s


def aether_refinery(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.15, gy + 0.2, 1.2, 1.5, 30, seed=1111)
    s += h + glass_strip(L, 0.15, 1.05, 12, 24)
    s += roof_gable(gx + 0.15, gy + 0.2, 1.2, 1.5, top, 20, STEEL_DK, "steel", seed=1112)
    for k, (u, v) in enumerate(((1.6, 0.45), (1.62, 0.95), (1.64, 1.45))):
        x, y = P(gx + u, gy + v)
        s += _tank(x, y, 40 + k * 4, ["#7DFF9A", "#4FF3FF", "#9D7BFF"][k])
    x1, y1 = P(gx + 1.35, gy + 0.5, 34)
    x2, y2 = P(gx + 1.35, gy + 1.5, 34)
    s += line((x1, y1), (x2, y2), OUT, 6) + line((x1, y1), (x2, y2), COPPER, 3)
    s += coil(gx + 0.5, gy + 0.6, top + 12, 26, 0.1)
    return s


def transmuter(gx=0, gy=0):
    s = _pad(gx, gy, "#3E4A5E", 1121, ["#4E5A6E", "#2E3A4E"])
    x, y = P(gx + 1.0, gy + 1.0)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="46" ry="22" fill="none" stroke="{OUT}" stroke-width="6"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="46" ry="22" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="34" ry="16" fill="none" stroke="{C["rune"]}" stroke-width="2" stroke-dasharray="6 5" class="ring rglow"/>'
    for k in range(6):
        a = k * math.pi / 3
        rx2, ry2 = x + 46 * math.cos(a), y + 22 * math.sin(a)
        s += f'<path d="M{rx2 - 4:.1f},{ry2:.1f} V{ry2 - 22:.1f} L{rx2:.1f},{ry2 - 28:.1f} L{rx2 + 4:.1f},{ry2 - 22:.1f} V{ry2:.1f} Z" fill="{STEEL_LT}" stroke="{OUT}" stroke-width="1.4"/><circle cx="{rx2:.1f}" cy="{ry2 - 18:.1f}" r="2" fill="{C["rune"]}" class="rglow"/>'
    # floating crucible with molten alloy
    s += (f'<g class="hover"><path d="M{x - 16:.1f},{y - 44:.1f} Q{x - 16:.1f},{y - 22:.1f} {x:.1f},{y - 22:.1f} Q{x + 16:.1f},{y - 22:.1f} {x + 16:.1f},{y - 44:.1f} Z" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="2"/>'
          f'<ellipse cx="{x:.1f}" cy="{y - 44:.1f}" rx="16" ry="5" fill="#FFB25A" stroke="{OUT}" stroke-width="1.6" class="rglow"/>'
          f'<circle cx="{x:.1f}" cy="{y - 60:.1f}" r="5" fill="#7DFF9A" class="twinkle"/></g>')
    s += f'<path d="M{x:.1f},{y - 4:.1f} L{x:.1f},{y - 20:.1f}" stroke="{C["rune"]}" stroke-width="3" opacity=".6" class="rglow"/>'
    return s


# ---------------------------------------------------------------- Era 12 · Clockwork Runes
def quicksilver_spring(gx=0, gy=0):
    s = _pad(gx, gy, "#6A7488", 1201, ["#7A8498", "#5A6478"])
    x, y = P(gx + 0.85, gy + 1.0)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="40" ry="18" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 2:.1f}" rx="32" ry="13" fill="#DDE6F2"/>'
    s += f'<ellipse cx="{x - 10:.1f}" cy="{y - 6:.1f}" rx="14" ry="4" fill="#FFFFFF" opacity=".85"/><ellipse cx="{x + 12:.1f}" cy="{y + 2:.1f}" rx="8" ry="2.6" fill="#AFC0D8"/>'
    px, py = P(gx + 1.6, gy + 0.55)
    s += cylinder(gx + 1.6, gy + 0.55, 0.18, 44, STEEL_LT, cap=True)
    s += f'<path d="M{px:.1f},{py - 40:.1f} Q{x + 20:.1f},{py - 56:.1f} {x + 10:.1f},{y - 12:.1f}" stroke="{OUT}" stroke-width="6" fill="none"/><path d="M{px:.1f},{py - 40:.1f} Q{x + 20:.1f},{py - 56:.1f} {x + 10:.1f},{y - 12:.1f}" stroke="#DDE6F2" stroke-width="3" fill="none"/>'
    s += f'<circle cx="{px:.1f}" cy="{py - 50:.1f}" r="7" fill="none" stroke="{OUT}" stroke-width="6" stroke-dasharray="3 2.6"/><circle cx="{px:.1f}" cy="{py - 50:.1f}" r="7" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="3 2.6"/>'
    for (u, v) in ((0.35, 1.7), (0.6, 1.78)):
        x2, y2 = P(gx + u, gy + v)
        s += f'<path d="M{x2 - 5:.1f},{y2:.1f} V{y2 - 12:.1f} Q{x2:.1f},{y2 - 16:.1f} {x2 + 5:.1f},{y2 - 12:.1f} V{y2:.1f} Z" fill="#DDE6F2" stroke="{OUT}" stroke-width="1.4"/>'
    return s


def runecircuit_lab(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.15, gy + 0.2, 1.65, 1.4
    h, L, R, top = _hall(bx, by, bw, bd, 18, glass=20, seed=1211)
    s += h
    s += poly(L.quad(0.7, 1.0, 0, 15), "#1B2433", OUT, 1.8)
    # flat glass roof with glowing circuit runes
    pts = [P(bx, by, top), P(bx + bw, by, top), P(bx + bw, by + bd, top), P(bx, by + bd, top)]
    s += poly(pts, "#2C3A6E", OUT, 2)
    rnd = random.Random(1212)
    for _ in range(9):
        u, v = rnd.uniform(0.15, bw - 0.2), rnd.uniform(0.15, bd - 0.2)
        x, y = P(bx + u, by + v, top)
        x2, y2 = P(bx + u + 0.25, by + v, top)
        x3, y3 = P(bx + u + 0.25, by + v + 0.2, top)
        s += f'<path d="M{x:.1f},{y:.1f} L{x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f}" stroke="{C["rune"]}" stroke-width="1.6" fill="none" class="rglow"/><circle cx="{x3:.1f}" cy="{y3:.1f}" r="1.8" fill="#7DFF9A"/>'
    s += coil(gx + 1.7, gy + 0.3, 0, 60, 0.13)
    x, y = P(bx + 0.4, by + 0.4, top)
    s += f'<rect x="{x - 3:.1f}" y="{y - 30:.1f}" width="6" height="30" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.4"/>' + hover_crystal(x, y - 44, 0.5, "#7DFF9A")
    return s


def golem_foundry(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.1, gy + 0.15, 1.3, 1.5
    h, L, R, top = _hall(bx, by, bw, bd, 34, col=STEEL_DK, seed=1221)
    s += h
    s += poly(R.quad(0.25, 1.25, 0, 28), "#1B2433", OUT, 2) + poly(R.quad(0.35, 1.15, 0, 18), "#FF9F2E", None, 0, 'opacity=".6"')
    s += roof_gable(bx, by, bw, bd, top, 24, STEEL, "steel", seed=1222)
    # the golem standing guard
    x, y = P(gx + 1.7, gy + 1.55)
    s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="16" ry="5" fill="#1E3A12" opacity=".25"/>'
    s += f'<rect x="{x - 9:.1f}" y="{y - 14:.1f}" width="7" height="14" rx="2" fill="{STEEL}" stroke="{OUT}" stroke-width="1.6"/><rect x="{x + 2:.1f}" y="{y - 14:.1f}" width="7" height="14" rx="2" fill="{STEEL}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<rect x="{x - 13:.1f}" y="{y - 40:.1f}" width="26" height="28" rx="6" fill="{STEEL_LT}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 27:.1f}" r="5" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
    s += f'<rect x="{x - 20:.1f}" y="{y - 38:.1f}" width="7" height="22" rx="3" fill="{STEEL}" stroke="{OUT}" stroke-width="1.6"/><rect x="{x + 13:.1f}" y="{y - 38:.1f}" width="7" height="22" rx="3" fill="{STEEL}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<rect x="{x - 8:.1f}" y="{y - 54:.1f}" width="16" height="14" rx="4" fill="{STEEL_LT}" stroke="{OUT}" stroke-width="1.8"/><rect x="{x - 5:.1f}" y="{y - 49:.1f}" width="10" height="3" rx="1.4" fill="{C["rune"]}" class="rglow"/>'
    return s


# ---------------------------------------------------------------- Era 13 · Storm Age
def storm_catcher(gx=0, gy=0):
    s = _pad(gx, gy, "#4A5470", 1301, ["#3A4460", "#5A6480"])
    cx, cy = gx + 1.0, gy + 1.0
    s += cylinder(cx, cy, 0.38, 24, STEEL_DK, mat="plain", cap=True, seed=1302)
    s += needle(cx, cy, 24, 120, 14, STEEL_LT)
    for k in range(4):
        x, y = P(cx, cy, 40 + k * 22)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{14 - k * 2}" ry="{4 - k * 0.5:.1f}" fill="none" stroke="{OUT}" stroke-width="4"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{14 - k * 2}" ry="{4 - k * 0.5:.1f}" fill="none" stroke="{COPPER}" stroke-width="2"/>'
    # storm cloud with lightning down to the rod
    x, y = P(cx, cy, 168)
    s += f'<g class="bob"><path d="M{x - 40:.1f},{y:.1f} q0,-18 18,-18 q6,-16 24,-12 q18,-6 24,12 q14,4 10,18 Z" fill="#5A6680" stroke="{OUT}" stroke-width="2.4"/><path d="M{x - 30:.1f},{y - 6:.1f} q10,-6 22,-2" stroke="#7E8AA6" stroke-width="3" fill="none"/></g>'
    s += f'<path d="M{x + 2:.1f},{y + 2:.1f} l-8,14 h8 l-6,16" stroke="#FFE15A" stroke-width="3.4" fill="none" class="spark"/><path d="M{x + 2:.1f},{y + 2:.1f} l-8,14 h8 l-6,16" stroke="#FFFFFF" stroke-width="1.2" fill="none" class="spark"/>'
    x2, y2 = P(cx, cy, 146)
    s += f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="7" fill="#B9E6FF" stroke="{OUT}" stroke-width="1.6" class="rglow"/>'
    return s


def capacitor_hall(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.15, gy + 0.2, 1.1, 1.55, 28, seed=1311)
    s += h + glass_strip(L, 0.15, 0.95, 10, 22)
    s += roof_gable(gx + 0.15, gy + 0.2, 1.1, 1.55, top, 20, STEEL_DK, "steel", seed=1312)
    for k, (u, v) in enumerate(((1.6, 0.45), (1.62, 1.0), (1.64, 1.55))):
        x, y = P(gx + u, gy + v)
        s += f'<rect x="{x - 10:.1f}" y="{y - 44:.1f}" width="20" height="44" rx="5" fill="#DFF6FF" fill-opacity=".5" stroke="{OUT}" stroke-width="1.8"/>'
        for z in range(3):
            s += f'<rect x="{x - 8:.1f}" y="{y - 40 + z * 13:.1f}" width="16" height="9" rx="2" fill="{COPPER}" stroke="{OUT}" stroke-width="1"/>'
        s += f'<rect x="{x - 11:.1f}" y="{y - 50:.1f}" width="22" height="7" rx="2" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.4"/><circle cx="{x:.1f}" cy="{y - 56:.1f}" r="4" fill="#B9E6FF" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
        if k < 2:
            x2, y2 = P(gx + 1.62 + 0.01, gy + v + 0.55)
            s += f'<path d="M{x:.1f},{y - 56:.1f} l{(x2 - x) * 0.3:.1f},-6 l{(x2 - x) * 0.3:.1f},8 l{(x2 - x) * 0.4:.1f},{y2 - y - 2:.1f}" stroke="#FFE15A" stroke-width="2" fill="none" class="spark"/>'
    return s


def thunder_forge(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.12, gy + 0.2, 1.35, 1.5, 32, col=STEEL_DK, seed=1321)
    s += h
    s += poly(R.quad(0.3, 1.2, 0, 24), "#1B2433", OUT, 2) + poly(R.quad(0.4, 1.1, 0, 14), "#B9E6FF", None, 0, 'class="rglow"')
    s += roof_gable(gx + 0.12, gy + 0.2, 1.35, 1.5, top, 22, STEEL, "steel", seed=1322)
    s += coil(gx + 0.45, gy + 0.5, top + 14, 40, 0.14)
    # anvil being struck by lightning
    x, y = P(gx + 1.7, gy + 1.7)
    s += path(f"M{x - 5:.1f},{y:.1f} h10 l-2,-8 h-6 Z", "#3A3F4C", OUT, 1.4) + path(f"M{x - 13:.1f},{y - 8:.1f} h20 q4,0 6,-5 h-27 Z", "#5A6070", OUT, 1.6)
    s += f'<path d="M{x + 10:.1f},{y - 80:.1f} l-10,22 h9 l-12,24 h8 l-6,18" stroke="#FFE15A" stroke-width="3.4" fill="none" class="spark"/><path d="M{x + 10:.1f},{y - 80:.1f} l-10,22 h9 l-12,24 h8 l-6,18" stroke="#FFFFFF" stroke-width="1.2" fill="none" class="spark"/>'
    s += f'<circle cx="{x - 2:.1f}" cy="{y - 14:.1f}" r="8" fill="#B9E6FF" fill-opacity=".45" class="rglow"/>'
    return s


# ---------------------------------------------------------------- Era 14 · Age of Wonders
def prism_dunes(gx=0, gy=0):
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], "#F2E2C0", OUT, 1.4)
    cols = ["#FF8AD8", "#FFE15A", "#7DFF9A", "#4FF3FF", "#9D7BFF"]
    for k, col in enumerate(cols):
        x1, y1 = P(gx + 0.15 + k * 0.32, gy + 0.2); x2, y2 = P(gx + 0.15 + k * 0.32, gy + 1.8)
        s += f'<path d="M{x1:.1f},{y1:.1f} Q{(x1 + x2) / 2 + 10:.1f},{(y1 + y2) / 2:.1f} {x2:.1f},{y2:.1f}" stroke="{col}" stroke-width="7" fill="none" opacity=".45"/>'
    for (u, v, h, col) in ((0.5, 0.6, 34, "#FF8AD8"), (1.3, 0.5, 46, "#4FF3FF"), (0.9, 1.2, 40, "#FFE15A"), (1.5, 1.4, 28, "#9D7BFF")):
        x, y = P(gx + u, gy + v)
        s += f'<path d="M{x - 8:.1f},{y:.1f} L{x - 4:.1f},{y - h:.1f} L{x + 4:.1f},{y - h - 6:.1f} L{x + 8:.1f},{y:.1f} Z" fill="{col}" stroke="{OUT}" stroke-width="1.8" class="rglow"/>'
        s += f'<path d="M{x - 4:.1f},{y - h:.1f} L{x + 4:.1f},{y - h - 6:.1f} L{x:.1f},{y:.1f} Z" fill="#FFFFFF" opacity=".5"/>'
        s += f'<path d="M{x + 6:.1f},{y - h * 0.6:.1f} l18,-4" stroke="{col}" stroke-width="2" opacity=".7"/>'
    return s


def rune_glassworks(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.12, gy + 0.2, 1.5, 1.2, 26, glass=14, seed=1411)
    s += h
    s += roof_gable(gx + 0.12, gy + 0.2, 1.5, 1.2, top, 22, STEEL, "steel", seed=1412)
    # glass furnace dome
    x, y = P(gx + 1.65, gy + 1.0)
    s += f'<path d="M{x - 16:.1f},{y:.1f} Q{x - 16:.1f},{y - 30:.1f} {x:.1f},{y - 30:.1f} Q{x + 16:.1f},{y - 30:.1f} {x + 16:.1f},{y:.1f} Z" fill="{COPPER}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 10:.1f}" rx="7" ry="6" fill="#FFB25A" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    # rack of stained panes
    x, y = P(gx + 0.85, gy + 1.7)
    for k, col in enumerate(("#FF8AD8", "#4FF3FF", "#FFE15A", "#9D7BFF")):
        s += f'<rect x="{x - 26 + k * 13:.1f}" y="{y - 26:.1f}" width="11" height="22" fill="{col}" fill-opacity=".85" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 26 + k * 13:.1f},{y - 15:.1f} h11" stroke="{OUT}" stroke-width="1"/>'
    s += line((x - 28, y - 2), (x + 26, y - 2), OUT, 3) + line((x - 28, y - 2), (x + 26, y - 2), STEEL, 1.6)
    return s


def orrery_workshop(gx=0, gy=0):
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    s += plate_wall(gx + 0.4, gy + 0.4, 1.2, 1.2, 24, col=STEEL_DK, seed=1421)
    s += dome(gx + 1.0, gy + 1.0, 0.56, 24, 34, "#8FD8F5")
    # grand orrery above the dome
    x, y = P(gx + 1.0, gy + 1.0, 110)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#FFE15A" stroke="{OUT}" stroke-width="2" class="rglow"/>'
    for (rx, ry, col, pc, r) in ((30, 10, "#BFD6F0", "#4FF3FF", 4), (44, 14, "#BFD6F0", "#FF8AD8", 5), (58, 18, "#9D7BFF", "#7DFF9A", 3.4)):
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="1.6"/>'
        s += f'<g class="orbit2"><circle cx="{x + rx:.1f}" cy="{y:.1f}" r="{r}" fill="{pc}" stroke="{OUT}" stroke-width="1.2"/><circle cx="{x - rx:.1f}" cy="{y:.1f}" r="1" fill="none"/></g>'
    x2, y2 = P(gx + 1.0, gy + 1.0, 58)
    s += line((x2, y2), (x, y + 9), OUT, 4) + line((x2, y2), (x, y + 9), GOLD, 2)
    return s


# ---------------------------------------------------------------- Era 15 · Golden Mead Age
def golden_hives(gx=0, gy=0):
    s = _pad(gx, gy, "#8FBF6A", 1501, ["#7FAF5A", "#9FCF7A", "#FFE15A"])
    for k, (u, v, h) in enumerate(((0.55, 0.55, 70), (1.4, 0.6, 56), (0.65, 1.4, 50), (1.45, 1.45, 64))):
        cx, cy = gx + u, gy + v
        s += cylinder(cx, cy, 0.24, h, "#F2C14E", mat="plain", cap=False, seed=1502 + k)
        rx, ry = ellipse_r(0.24)
        for z in range(10, h, 12):
            x, y = P(cx, cy, z)
            s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", "#B5781A", 1.6)
        s += dome(cx, cy, 0.24, h, 14, "#FFF4C8", ribs=False)
        x, y = P(cx, cy, 20)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#3A2A10"/>'
    for k in range(6):
        u, v = 0.4 + (k % 3) * 0.5, 0.5 + (k // 3) * 0.8
        x, y = P(gx + u, gy + v, 80 + k * 6)
        s += f'<g class="bob" style="animation-delay:{k * 0.3:.1f}s"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.4" ry="2.6" fill="#FFD23F" stroke="{OUT}" stroke-width="1"/><ellipse cx="{x - 1:.1f}" cy="{y - 3:.1f}" rx="2.4" ry="1.4" fill="#FFFFFF" opacity=".9"/></g>'
    return s


def golden_meadery(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.12, gy + 0.2, 1.4, 1.3, 28, col="#C9A266", seed=1511)
    s += h + glass_strip(L, 0.2, 1.2, 10, 22)
    s += roof_gable(gx + 0.12, gy + 0.2, 1.4, 1.3, top, 24, GOLD, "steel", seed=1512)
    # gold-and-copper still
    x, y = P(gx + 1.7, gy + 0.8)
    s += f'<path d="M{x - 13:.1f},{y:.1f} V{y - 22:.1f} Q{x - 13:.1f},{y - 38:.1f} {x:.1f},{y - 38:.1f} Q{x + 13:.1f},{y - 38:.1f} {x + 13:.1f},{y - 22:.1f} V{y:.1f} Z" fill="{GOLD}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 13:.1f},{y - 14:.1f} H{x + 13:.1f}" stroke="{C["rune"]}" stroke-width="2" class="rglow"/><path d="M{x:.1f},{y - 38:.1f} V{y - 48:.1f} H{x - 20:.1f} V{y - 30:.1f}" stroke="{OUT}" stroke-width="5" fill="none"/><path d="M{x:.1f},{y - 38:.1f} V{y - 48:.1f} H{x - 20:.1f} V{y - 30:.1f}" stroke="{COPPER}" stroke-width="2.6" fill="none"/>'
    for (u, v) in ((1.3, 1.7), (1.6, 1.68), (1.45, 1.55)):
        bx, by = P(gx + u, gy + v)
        s += f'<rect x="{bx - 7:.1f}" y="{by - 15:.1f}" width="14" height="15" rx="4" fill="#E8B23A" stroke="{OUT}" stroke-width="1.4"/><ellipse cx="{bx:.1f}" cy="{by - 15:.1f}" rx="7" ry="2.6" fill="#FFE7A0" stroke="{OUT}" stroke-width="1.2"/><path d="M{bx - 7:.1f},{by - 8:.1f} h14" stroke="#B5781A" stroke-width="1.6"/>'
    return s


def rune_mint(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx + 0.12, gy + 0.2, 1.6, 1.3, 30, col=STEEL_LT, seed=1521)
    s += h
    x, y = L.at(0.8, 13)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="13" ry="14" fill="{GOLD}" stroke="{OUT}" stroke-width="2.2"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="10" fill="#FFE7A0" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 3:.1f},{y - 5:.1f} h6 l-6,10 h6" stroke="#B5781A" stroke-width="1.8" fill="none"/>'
    s += glass_strip(R, 0.25, 1.05, 14, 24)
    s += roof_gable(gx + 0.12, gy + 0.2, 1.6, 1.3, top, 22, GOLD, "steel", seed=1522)
    # coin press and gold stacks
    x, y = P(gx + 1.7, gy + 1.65)
    s += f'<rect x="{x - 10:.1f}" y="{y - 36:.1f}" width="20" height="8" rx="2" fill="{STEEL_DK}" stroke="{OUT}" stroke-width="1.6"/><path d="M{x:.1f},{y - 28:.1f} V{y - 14:.1f}" stroke="{OUT}" stroke-width="5"/><rect x="{x - 12:.1f}" y="{y - 14:.1f}" width="24" height="14" fill="{STEEL}" stroke="{OUT}" stroke-width="1.6"/>'
    for (dx, n) in ((-26, 5), (-16, 3), (20, 4)):
        for k in range(n):
            s += f'<ellipse cx="{x + dx:.1f}" cy="{y - 2 - k * 3.4:.1f}" rx="6" ry="2.2" fill="{GOLD}" stroke="{OUT}" stroke-width="1"/>'
    s += hover_crystal(*P(gx + 0.35, gy + 0.35, top + 40), 0.55, "#FFE7A0")
    return s


ART = {
    "aether_well": (aether_well, 2, 2, 70), "aether_refinery": (aether_refinery, 2, 2, 120), "transmuter": (transmuter, 2, 2, 110),
    "quicksilver_spring": (quicksilver_spring, 2, 2, 70), "runecircuit_lab": (runecircuit_lab, 2, 2, 110), "golem_foundry": (golem_foundry, 2, 2, 130),
    "storm_catcher": (storm_catcher, 2, 2, 190), "capacitor_hall": (capacitor_hall, 2, 2, 115), "thunder_forge": (thunder_forge, 2, 2, 120),
    "prism_dunes": (prism_dunes, 2, 2, 70), "rune_glassworks": (rune_glassworks, 2, 2, 115), "orrery_workshop": (orrery_workshop, 2, 2, 140),
    "golden_hives": (golden_hives, 2, 2, 120), "golden_meadery": (golden_meadery, 2, 2, 110), "rune_mint": (rune_mint, 2, 2, 110),
}
B.CATALOG.update(ART)
