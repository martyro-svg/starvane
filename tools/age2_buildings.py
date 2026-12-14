"""Age II (eras 6–10) research buildings, drawn in the Age II style: pale stone, blue slate, gold trim, bright runes."""
import math
import random

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 arched_window, door, ground_shadow, ellipse_r, rune_strip, crystal, round_shield)
import buildings as B
from age2 import STONE, STONE_DK, SLATE, GOLD, PLASTER, gold_band, rune_rings

C = PAL


def _ground(gx, gy, col, seed, specks):
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], col, OUT, 1.4)
    rnd = random.Random(seed)
    for _ in range(18):
        x, y = P(gx + rnd.uniform(0.15, 1.85), gy + rnd.uniform(0.15, 1.85))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(3, 7):.1f}" ry="{rnd.uniform(1.6, 3):.1f}" fill="{rnd.choice(specks)}"/>'
    return s


def _hall(gx, gy, bx, by, bw, bd, bh, roof=SLATE, seed=300, upper=False):
    """Standard Age II hall: stone (optionally a plaster upper floor), gold band, slate roof. Returns (svg, L, R)."""
    s = wall_box(bx, by, bw, bd, bh, "stone", STONE, top=False, seed=seed)
    top = bh
    if upper:
        s += wall_box(bx, by, bw, bd, 18, "plaster", PLASTER, z=bh, top=False, seed=seed + 1)
        top = bh + 18
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += gold_band(L, bh, 0, bw) + gold_band(R, bh, 0, bd)
    return s, L, R, top


# ---------------------------------------------------------------- Era 6 · Age of Jarls
def crystal_mine(gx=0, gy=0):
    s = _ground(gx, gy, "#8E8A9E", 601, ["#7A768C", "#A39EB4", "#6FAE4E"])
    x, y = P(gx + 0.75, gy + 0.7)
    s += f'<path d="M{x - 40:.1f},{y + 8:.1f} Q{x - 36:.1f},{y - 26:.1f} {x - 6:.1f},{y - 30:.1f} Q{x + 24:.1f},{y - 30:.1f} {x + 38:.1f},{y - 4:.1f} Q{x + 40:.1f},{y + 10:.1f} {x + 22:.1f},{y + 12:.1f} H{x - 30:.1f} Z" fill="#9A95AE" stroke="{OUT}" stroke-width="2"/>'
    # mine mouth with timber frame
    s += f'<path d="M{x - 12:.1f},{y + 8:.1f} V{y - 8:.1f} Q{x:.1f},{y - 20:.1f} {x + 12:.1f},{y - 8:.1f} V{y + 8:.1f} Z" fill="#1E1A26"/>'
    s += f'<path d="M{x - 14:.1f},{y + 8:.1f} V{y - 10:.1f} H{x + 14:.1f} V{y + 8:.1f}" fill="none" stroke="{OUT}" stroke-width="5"/><path d="M{x - 14:.1f},{y + 8:.1f} V{y - 10:.1f} H{x + 14:.1f} V{y + 8:.1f}" fill="none" stroke="{C["wood"]}" stroke-width="2.6"/>'
    for (dx, dy, h, col) in ((-28, -12, 22, "#4FF3FF"), (-20, -22, 28, "#9D7BFF"), (22, -14, 20, "#4FF3FF"), (30, -4, 14, "#FF8AD8")):
        s += f'<path d="M{x + dx - 6:.1f},{y + dy:.1f} L{x + dx:.1f},{y + dy - h:.1f} L{x + dx + 6:.1f},{y + dy:.1f} Z" fill="{col}" stroke="{OUT}" stroke-width="1.6" class="rglow"/>'
        s += f'<path d="M{x + dx:.1f},{y + dy - h:.1f} L{x + dx + 6:.1f},{y + dy:.1f} L{x + dx + 1:.1f},{y + dy:.1f} Z" fill="#FFFFFF" opacity=".45"/>'
    # rails and a crystal cart
    x1, y1 = P(gx + 0.8, gy + 1.0); x2, y2 = P(gx + 1.5, gy + 1.8)
    for off in (-4, 4):
        s += line((x1 + off, y1), (x2 + off, y2), "#5A6070", 2)
    cx, cy = P(gx + 1.25, gy + 1.45)
    s += f'<path d="M{cx - 13:.1f},{cy - 14:.1f} H{cx + 13:.1f} L{cx + 9:.1f},{cy - 2:.1f} H{cx - 9:.1f} Z" fill="#6E4A30" stroke="{OUT}" stroke-width="1.6"/>'
    for dx, col in ((-6, "#4FF3FF"), (0, "#9D7BFF"), (6, "#4FF3FF")):
        s += f'<path d="M{cx + dx - 3:.1f},{cy - 14:.1f} l3,-7 3,7 Z" fill="{col}" stroke="{OUT}" stroke-width="1"/>'
    # gold lantern post
    lx, ly = P(gx + 1.75, gy + 0.4)
    s += line((lx, ly), (lx, ly - 34), OUT, 4) + line((lx, ly), (lx, ly - 34), GOLD, 2) + f'<circle cx="{lx:.1f}" cy="{ly - 37:.1f}" r="4.4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
    return s


def jewelers_hall(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    h, L, R, top = _hall(gx, gy, gx + 0.15, gy + 0.25, 1.6, 1.35, 24, seed=611, upper=True)
    s += h
    s += door(L, 0.7, 0.36, 18)
    s += arched_window(L, 0.2, 5, 0.3, 12, rune=True) + arched_window(L, 1.15, 5, 0.3, 12, rune=True)
    s += arched_window(R, 0.5, 5, 0.34, 12, rune=True)
    s += roof_gable(gx + 0.15, gy + 0.25, 1.6, 1.35, top, 28, SLATE, "shingle", seed=612)
    # giant floating gem above the roof
    x, y = P(gx + 0.95, gy + 0.9, top + 66)
    s += (f'<g class="hover"><circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="#FF8AD8" fill-opacity=".2"/>'
          f'<path d="M{x - 14:.1f},{y - 4:.1f} L{x - 8:.1f},{y - 12:.1f} H{x + 8:.1f} L{x + 14:.1f},{y - 4:.1f} L{x:.1f},{y + 14:.1f} Z" fill="#FF8AD8" stroke="{OUT}" stroke-width="2"/>'
          f'<path d="M{x - 14:.1f},{y - 4:.1f} H{x + 14:.1f} M{x - 8:.1f},{y - 12:.1f} L{x - 4:.1f},{y - 4:.1f} L{x:.1f},{y + 14:.1f} M{x + 8:.1f},{y - 12:.1f} L{x + 4:.1f},{y - 4:.1f} L{x:.1f},{y + 14:.1f}" fill="none" stroke="{OUT}" stroke-width="1.2"/>'
          f'<path d="M{x - 8:.1f},{y - 12:.1f} L{x - 4:.1f},{y - 4:.1f} H{x - 14:.1f} Z" fill="#FFFFFF" opacity=".55"/></g>')
    # display case
    cx, cy = P(gx + 1.65, gy + 1.7)
    s += f'<rect x="{cx - 14:.1f}" y="{cy - 14:.1f}" width="28" height="14" fill="{C["wood"]}" stroke="{OUT}" stroke-width="1.6"/><rect x="{cx - 12:.1f}" y="{cy - 26:.1f}" width="24" height="12" fill="#BFFBFF" fill-opacity=".55" stroke="{OUT}" stroke-width="1.4"/>'
    for dx, col in ((-6, GOLD), (0, "#4FF3FF"), (6, "#FF8AD8")):
        s += f'<circle cx="{cx + dx:.1f}" cy="{cy - 19:.1f}" r="2.6" fill="{col}" stroke="{OUT}" stroke-width=".8"/>'
    return s


def royal_meadhall(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.1, gy + 0.2, 1.8, 1.2
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 26, seed=621)
    s += h
    s += door(L, 0.75, 0.4, 20)
    for u in (0.2, 1.35):
        s += arched_window(L, u, 6, 0.28, 12)
    s += arched_window(R, 0.45, 6, 0.3, 12)
    for k, u in enumerate((0.25, 0.55, 1.25, 1.55)):
        x, y = L.at(u, 22)
        s += round_shield(x, y, 5, [C["banner_r"], GOLD][k % 2])
    s += roof_gable(bx, by, bw, bd, top, 30, "#6E3A2E", "shingle", seed=622)
    # mead barrels and a giant golden horn sign
    for (u, v) in ((0.45, 1.65), (0.75, 1.72), (0.6, 1.55)):
        x, y = P(gx + u, gy + v)
        s += f'<rect x="{x - 7:.1f}" y="{y - 14:.1f}" width="14" height="14" rx="4" fill="#8A5A3A" stroke="{OUT}" stroke-width="1.4"/><ellipse cx="{x:.1f}" cy="{y - 14:.1f}" rx="7" ry="2.6" fill="#B97A45" stroke="{OUT}" stroke-width="1.2"/><path d="M{x - 7:.1f},{y - 8:.1f} h14" stroke="{GOLD}" stroke-width="1.6"/>'
    x, y = P(gx + 1.85, gy + 1.5)
    s += line((x, y), (x, y - 40), OUT, 4) + line((x, y), (x, y - 40), C["wood"], 2)
    s += f'<path d="M{x - 2:.1f},{y - 40:.1f} Q{x + 22:.1f},{y - 44:.1f} {x + 26:.1f},{y - 26:.1f} L{x + 18:.1f},{y - 26:.1f} Q{x + 14:.1f},{y - 36:.1f} {x - 2:.1f},{y - 34:.1f} Z" fill="{GOLD}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<ellipse cx="{x + 22:.1f}" cy="{y - 26:.1f}" rx="4" ry="2" fill="#FFE15A" stroke="{OUT}" stroke-width="1"/>'
    return s


# ---------------------------------------------------------------- Era 7 · Forge Guilds
def ember_pit(gx=0, gy=0):
    s = _ground(gx, gy, "#6F655E", 701, ["#5A524C", "#857A72", "#3E3834"])
    x, y = P(gx + 0.9, gy + 0.9)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="44" ry="20" fill="#3E3834" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="34" ry="14" fill="#FF8A3D" class="rglow"/><ellipse cx="{x:.1f}" cy="{y + 3:.1f}" rx="20" ry="8" fill="#FFE15A"/>'
    rnd = random.Random(702)
    for _ in range(9):
        dx, dy = rnd.uniform(-28, 28), rnd.uniform(-8, 10)
        s += f'<path d="M{x + dx - 5:.1f},{y + dy:.1f} l2,-6 6,-1 3,5 -3,5 Z" fill="#2A2420" stroke="{OUT}" stroke-width="1"/><circle cx="{x + dx:.1f}" cy="{y + dy - 2:.1f}" r="1.4" fill="#FF8A3D"/>'
    # winch frame
    for u in (0.25, 1.55):
        bx, by = P(gx + u, gy + 0.9)
        s += line((bx, by), (bx, by - 50), OUT, 5) + line((bx, by), (bx, by - 50), "#5A6070", 3)
    p1, p2 = P(gx + 0.25, gy + 0.9), P(gx + 1.55, gy + 0.9)
    s += line((p1[0], p1[1] - 48), (p2[0], p2[1] - 48), OUT, 5) + line((p1[0], p1[1] - 48), (p2[0], p2[1] - 48), "#8A93A6", 3)
    s += line((x, y - 52), (x, y - 14), OUT, 1.4)
    s += f'<path d="M{x - 9:.1f},{y - 14:.1f} h18 l-3,8 h-12 Z" fill="#5A6070" stroke="{OUT}" stroke-width="1.4"/><circle cx="{x:.1f}" cy="{y - 9:.1f}" r="2.4" fill="#FF8A3D"/>'
    # guild banner
    bx, by = P(gx + 1.85, gy + 1.8)
    s += B.rune_banner(bx, by, "#E86A1A", 48, 1.1)
    return s


def guild_foundry(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.12, gy + 0.2, 1.4, 1.55
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 34, seed=711)
    s += h
    s += poly(R.quad(0.3, 1.25, 0, 24), "#1B2433", OUT, 2)
    s += poly(R.quad(0.4, 1.15, 0, 14), "#FF8A3D", None, 0, 'class="rglow"')
    s += arched_window(L, 0.45, 10, 0.34, 14, rune=True)
    s += roof_gable(bx, by, bw, bd, top, 22, "#4A5262", "steel", seed=712)
    # three smokestacks
    for k, (u, v) in enumerate(((0.35, 0.4), (0.75, 0.4), (1.15, 0.4))):
        cx, cy = bx + u, by + v
        hh = 36 + k * 8
        s += cylinder(cx, cy, 0.12, hh, "#5A6070", z=top + 6, cap=True)
        x, y = P(cx, cy, top + 6 + hh)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="2.4" fill="#FF8A3D" class="rglow"/>'
        s += f'<g class="smoke"><circle cx="{x:.1f}" cy="{y - 8:.1f}" r="5" fill="#C9CFD9" opacity=".75"/><circle cx="{x + 5:.1f}" cy="{y - 18:.1f}" r="7" fill="#C9CFD9" opacity=".5"/></g>'
    # gear sign
    x, y = L.at(0.95, 26)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{OUT}" stroke-width="7" stroke-dasharray="3.4 3"/><circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="3.4 3"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{GOLD}" stroke="{OUT}" stroke-width="1.2"/>'
    # gear pile
    x, y = P(gx + 1.75, gy + 1.65)
    for dx, dy in ((-6, 0), (6, -2), (0, -8)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="5" fill="#8A93A6" stroke="{OUT}" stroke-width="1.2" stroke-dasharray="2 1.4"/><circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="1.6" fill="{OUT}"/>'
    return s


def clockwright(gx=0, gy=0):
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    bx, by, bw, bd = gx + 0.2, gy + 0.45, 1.5, 1.3
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 24, seed=721, upper=True)
    s += h
    s += door(L, 0.6, 0.36, 18)
    s += arched_window(L, 0.15, 5, 0.3, 12, rune=True) + arched_window(R, 0.5, 5, 0.34, 12, rune=True)
    s += roof_gable(bx, by, bw, bd, top, 26, SLATE, "shingle", seed=722)
    # clock tower
    tx, ty = gx + 0.5, gy + 0.4
    s += wall_box(tx - 0.3, ty - 0.25, 0.6, 0.55, 96, "stone", STONE, seed=723, top=False)
    F = Face(tx - 0.3, ty - 0.25, 0.6, 0.55, 0, "L")
    x, y = F.at(0.3, 74)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#F4F1E8" stroke="{OUT}" stroke-width="2.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="none" stroke="{GOLD}" stroke-width="2"/>'
    s += f'<g class="clockhand" style="transform-origin:{x:.1f}px {y:.1f}px"><path d="M{x:.1f},{y:.1f} V{y - 9:.1f}" stroke="{OUT}" stroke-width="2"/></g><path d="M{x:.1f},{y:.1f} h6" stroke="{OUT}" stroke-width="2"/>'
    s += roof_gable(tx - 0.3, ty - 0.25, 0.6, 0.55, 96, 30, GOLD, "steel", seed=724)
    # gear ring floating beside the tower
    x, y = P(gx + 1.5, gy + 0.6, 70)
    s += f'<g class="orbit2"><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="{OUT}" stroke-width="8" stroke-dasharray="4 3.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="{C["rune"]}" stroke-width="5" stroke-dasharray="4 3.4"/></g>'
    return s


# ---------------------------------------------------------------- Era 8 · Skyship Age
def cloud_harvester(gx=0, gy=0):
    s = _ground(gx, gy, "#A8C4DE", 801, ["#C9DDF0", "#8FB0D0", "#6FAE4E"])
    cx, cy = gx + 1, gy + 1
    s += cylinder(cx, cy, 0.4, 60, STONE, mat="stone", cap=False, seed=802)
    s += rune_rings(cx, cy, 0.4, (20, 46))
    s += cone_roof(cx, cy, 0.4, 60, 16, SLATE)
    # funnel catching clouds
    x, y = P(cx, cy, 82)
    s += f'<path d="M{x - 30:.1f},{y - 22:.1f} L{x - 6:.1f},{y:.1f} H{x + 6:.1f} L{x + 30:.1f},{y - 22:.1f} Z" fill="#C9D2E8" stroke="{OUT}" stroke-width="2"/><path d="M{x - 26:.1f},{y - 19:.1f} H{x + 26:.1f}" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>'
    for (dx, dy, r) in ((-18, -36, 12), (0, -42, 15), (18, -36, 12), (-6, -54, 10), (10, -52, 9)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="{r}" fill="#FFFFFF" stroke="#BFD0E8" stroke-width="1.4"/>'
    # silk spools
    for (u, v) in ((0.4, 1.6), (0.7, 1.75)):
        x2, y2 = P(gx + u, gy + v)
        s += f'<ellipse cx="{x2:.1f}" cy="{y2 - 8:.1f}" rx="7" ry="9" fill="#EAF6FF" stroke="{OUT}" stroke-width="1.4"/><path d="M{x2 - 6:.1f},{y2 - 12:.1f} h12 M{x2 - 7:.1f},{y2 - 7:.1f} h14 M{x2 - 6:.1f},{y2 - 2:.1f} h12" stroke="#9FD6F5" stroke-width="1.2"/>'
    return s


def sailmakers_loft(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.15, gy + 0.2, 1.7, 1.2
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 22, seed=811, upper=True)
    s += h
    s += door(L, 0.75, 0.36, 18)
    for u in (0.2, 1.3):
        s += arched_window(L, u, 5, 0.28, 11, rune=True)
    s += roof_gable(bx, by, bw, bd, top, 30, SLATE, "shingle", seed=812)
    # big sail drying on a mast in front
    x, y = P(gx + 1.0, gy + 1.75)
    s += line((x, y), (x, y - 70), OUT, 5) + line((x, y), (x, y - 70), C["wood"], 2.6)
    s += f'<path d="M{x + 2:.1f},{y - 66:.1f} Q{x + 34:.1f},{y - 52:.1f} {x + 30:.1f},{y - 22:.1f} L{x + 2:.1f},{y - 20:.1f} Z" fill="#F4F1E8" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x + 4:.1f},{y - 52:.1f} Q{x + 22:.1f},{y - 44:.1f} {x + 30:.1f},{y - 38:.1f} M{x + 4:.1f},{y - 36:.1f} Q{x + 20:.1f},{y - 32:.1f} {x + 30:.1f},{y - 28:.1f}" stroke="#3FA8D6" stroke-width="3" fill="none"/>'
    s += f'<path d="M{x + 14:.1f},{y - 44:.1f} l4,-6 4,6 -4,6 Z" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
    return s


def skyship_yard(gx=0, gy=0):
    s = ""
    s += wall_box(gx + 0.05, gy + 0.05, 1.9, 1.9, 8, "stone", STONE_DK, seed=821)
    for (u, v) in ((0.15, 0.15), (1.85, 0.15), (1.85, 1.85)):
        s += cylinder(gx + u, gy + v, 0.1, 74, "#8A93A6", z=8, cap=True)
    for (a, b) in (((0.15, 0.15), (1.85, 0.15)), ((1.85, 0.15), (1.85, 1.85))):
        p1, p2 = P(gx + a[0], gy + a[1], 80), P(gx + b[0], gy + b[1], 80)
        s += line(p1, p2, OUT, 5) + line(p1, p2, "#8A93A6", 3)
    # skyship under construction, hovering in the scaffold
    cx, cy = P(gx + 1.0, gy + 1.0, 44)
    s += f'<ellipse cx="{cx:.1f}" cy="{cy + 38:.1f}" rx="44" ry="10" fill="#4FF3FF" fill-opacity=".22" class="rglow"/>'
    s += f'<g class="bob"><path d="M{cx - 50:.1f},{cy - 4:.1f} Q{cx - 40:.1f},{cy + 22:.1f} {cx:.1f},{cy + 22:.1f} Q{cx + 40:.1f},{cy + 22:.1f} {cx + 50:.1f},{cy - 4:.1f} Z" fill="#8A5A3A" stroke="{OUT}" stroke-width="2.2"/>'
    for k in range(6):
        s += f'<path d="M{cx - 40 + k * 16:.1f},{cy - 2:.1f} v{14 - abs(k - 2.5) * 2:.1f}" stroke="#5A3A22" stroke-width="1.2"/>'
    s += f'<path d="M{cx - 42:.1f},{cy + 8:.1f} Q{cx:.1f},{cy + 16:.1f} {cx + 42:.1f},{cy + 8:.1f}" stroke="{C["rune"]}" stroke-width="2.4" fill="none" class="rglow"/>'
    s += f'<rect x="{cx - 12:.1f}" y="{cy - 20:.1f}" width="24" height="16" rx="3" fill="#5A6070" stroke="{OUT}" stroke-width="1.8"/><circle cx="{cx:.1f}" cy="{cy - 12:.1f}" r="5" fill="{C["rune"]}" class="rglow"/>'
    s += f'<path d="M{cx + 22:.1f},{cy - 4:.1f} V{cy - 46:.1f}" stroke="{OUT}" stroke-width="4"/><path d="M{cx + 22:.1f},{cy - 44:.1f} q16,8 14,26 h-14 Z" fill="#F4F1E8" stroke="{OUT}" stroke-width="1.6" opacity=".9"/></g>'
    # crane arm
    x, y = P(gx + 1.85, gy + 0.15, 82)
    s += line((x, y), (x - 50, y + 12), OUT, 5) + line((x, y), (x - 50, y + 12), GOLD, 2.6)
    s += line((x - 46, y + 11), (x - 46, y + 34), OUT, 1.2)
    return s


# ---------------------------------------------------------------- Era 9 · Age of Seers
def starbloom_garden(gx=0, gy=0):
    s = _ground(gx, gy, "#4E6A8E", 901, ["#3E5A7E", "#6A86AA", "#2E4A6E"])
    rnd = random.Random(902)
    for _ in range(14):
        u, v = rnd.uniform(0.2, 1.8), rnd.uniform(0.2, 1.8)
        x, y = P(gx + u, gy + v)
        h = rnd.uniform(10, 20)
        col = rnd.choice(["#FFE7A0", "#9D7BFF", "#4FF3FF", "#FF8AD8"])
        s += line((x, y), (x, y - h), "#2E6A3E", 1.8)
        s += f'<g class="twinkle" style="animation-delay:{rnd.uniform(0, 3):.1f}s"><path d="M{x:.1f},{y - h - 6:.1f} l2,4 4,2 -4,2 -2,4 -2,-4 -4,-2 4,-2 Z" fill="{col}" stroke="{OUT}" stroke-width=".8"/></g>'
    # moonstone circle and a star-glass gazing pool
    x, y = P(gx + 1.0, gy + 1.0)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="22" ry="11" fill="#2C2F5A" stroke="{OUT}" stroke-width="2"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="16" ry="7" fill="#9D7BFF" fill-opacity=".6" class="rglow"/>'
    for k in range(6):
        a = k * math.pi / 3
        sx2, sy2 = x + 34 * math.cos(a), y + 17 * math.sin(a)
        s += f'<path d="M{sx2 - 4:.1f},{sy2 + 2:.1f} L{sx2 - 3:.1f},{sy2 - 14:.1f} Q{sx2:.1f},{sy2 - 18:.1f} {sx2 + 3:.1f},{sy2 - 14:.1f} L{sx2 + 4:.1f},{sy2 + 2:.1f} Z" fill="#C9D2E8" stroke="{OUT}" stroke-width="1.4"/><circle cx="{sx2:.1f}" cy="{sy2 - 10:.1f}" r="1.6" fill="{C["aether"]}" class="rglow"/>'
    return s


def alchemist_tower(gx=0, gy=0):
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    s += wall_box(gx + 1.0, gy + 1.0, 0.85, 0.8, 18, "stone", STONE, top=False, seed=911)
    s += roof_gable(gx + 1.0, gy + 1.0, 0.85, 0.8, 18, 14, SLATE, "shingle", seed=912)
    cx, cy = gx + 0.8, gy + 0.8
    s += cylinder(cx, cy, 0.5, 90, "#5B6FB8", mat="stone", cap=False, seed=913)
    s += rune_rings(cx, cy, 0.5, (18, 52, 86))
    for zz in (34, 68):
        x, y = P(cx, cy, zz)
        s += f'<rect x="{x - 4:.1f}" y="{y - 13:.1f}" width="8" height="14" rx="4" fill="#7DFF9A" stroke="{OUT}" stroke-width="2" class="win rwin"/>'
    s += cone_roof(cx, cy, 0.5, 90, 46, "#4B3F8F")
    # bubbling flask on the roof tip and swirling vapour
    x, y = P(cx, cy, 142)
    s += f'<path d="M{x - 4:.1f},{y - 18:.1f} h8 v6 l8,14 q2,6 -4,6 h-16 q-6,0 -4,-6 l8,-14 Z" fill="#7DFF9A" stroke="{OUT}" stroke-width="1.8" class="rglow"/>'
    s += f'<g class="smoke"><circle cx="{x:.1f}" cy="{y - 26:.1f}" r="5" fill="#B9FFD0" opacity=".8"/><circle cx="{x + 6:.1f}" cy="{y - 36:.1f}" r="6" fill="#D9C8FF" opacity=".6"/></g>'
    # cauldron in the yard
    x, y = P(gx + 1.65, gy + 0.45)
    s += f'<path d="M{x - 12:.1f},{y - 12:.1f} Q{x - 12:.1f},{y + 2:.1f} {x:.1f},{y + 2:.1f} Q{x + 12:.1f},{y + 2:.1f} {x + 12:.1f},{y - 12:.1f} Z" fill="#3A3F4C" stroke="{OUT}" stroke-width="1.8"/><ellipse cx="{x:.1f}" cy="{y - 12:.1f}" rx="12" ry="4" fill="#7DFF9A" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    return s


def scriptorium(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.12, gy + 0.22, 1.75, 1.35
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 28, seed=921, upper=True)
    s += h
    s += door(L, 0.75, 0.4, 20)
    for u in (0.15, 0.45, 1.2, 1.5):
        s += arched_window(L, u, 6, 0.22, 14, rune=True)
    s += arched_window(R, 0.5, 6, 0.3, 14, rune=True)
    s += roof_gable(bx, by, bw, bd, top, 30, "#4B3F8F", "shingle", seed=922)
    # rose window on the gable side
    x, y = R.at(0.68, 38)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#FFE7A0" stroke="{OUT}" stroke-width="2" class="rglow"/><path d="M{x - 8:.1f},{y:.1f} h16 M{x:.1f},{y - 8:.1f} v16" stroke="{OUT}" stroke-width="1.2"/>'
    # floating open book with drifting runes
    x, y = P(gx + 1.0, gy + 0.9, top + 56)
    s += (f'<g class="hover"><path d="M{x - 18:.1f},{y:.1f} Q{x - 9:.1f},{y - 6:.1f} {x:.1f},{y:.1f} Q{x + 9:.1f},{y - 6:.1f} {x + 18:.1f},{y:.1f} V{y + 10:.1f} Q{x + 9:.1f},{y + 4:.1f} {x:.1f},{y + 10:.1f} Q{x - 9:.1f},{y + 4:.1f} {x - 18:.1f},{y + 10:.1f} Z" fill="#F4F1E8" stroke="{OUT}" stroke-width="1.8"/>'
          f'<path d="M{x:.1f},{y:.1f} V{y + 10:.1f}" stroke="{OUT}" stroke-width="1.2"/><circle cx="{x:.1f}" cy="{y - 10:.1f}" r="16" fill="#FFE7A0" fill-opacity=".2"/>'
          f'<path d="M{x - 10:.1f},{y - 14:.1f} l2,-4 2,4 M{x + 6:.1f},{y - 20:.1f} v-5 l3,2" stroke="{C["rune"]}" stroke-width="1.4" fill="none" class="rglow"/></g>')
    return s


# ---------------------------------------------------------------- Era 10 · High Kingdom
def marble_quarry(gx=0, gy=0):
    s = _ground(gx, gy, "#C9C4B8", 1001, ["#E2DED4", "#B0AA9C", "#6FAE4E"])
    # stepped white marble cliff
    for k, (u, v, w, d, h) in enumerate(((0.15, 0.15, 1.1, 0.8, 34), (0.15, 0.95, 0.7, 0.5, 20), (1.25, 0.15, 0.55, 0.6, 24))):
        s += wall_box(gx + u, gy + v, w, d, h, "stone", "#F2EEE4", seed=1002 + k)
    x, y = P(gx + 0.7, gy + 0.55, 34)
    s += f'<path d="M{x - 18:.1f},{y + 4:.1f} l10,-4 8,6 10,-6" stroke="#B0AA9C" stroke-width="1.4" fill="none"/>'
    # cut blocks and a gold-veined slab
    for (u, v) in ((1.3, 1.25), (1.6, 1.45), (1.45, 1.7)):
        s += wall_box(gx + u, gy + v, 0.28, 0.24, 12, "plain", "#F2EEE4", seed=1006)
    x, y = P(gx + 1.45, gy + 1.36, 12)
    s += f'<path d="M{x - 8:.1f},{y:.1f} l6,-2 6,3" stroke="{GOLD}" stroke-width="1.6" fill="none"/>'
    # rune crane
    x, y = P(gx + 1.85, gy + 0.9)
    s += line((x, y), (x, y - 58), OUT, 5) + line((x, y), (x, y - 58), GOLD, 2.6)
    s += line((x, y - 56), (x - 38, y - 44), OUT, 4) + line((x, y - 56), (x - 38, y - 44), GOLD, 2.2)
    s += line((x - 36, y - 44), (x - 36, y - 24), OUT, 1.2)
    s += f'<rect x="{x - 44:.1f}" y="{y - 24:.1f}" width="16" height="12" fill="#F2EEE4" stroke="{OUT}" stroke-width="1.4"/><circle cx="{x:.1f}" cy="{y - 60:.1f}" r="3.6" fill="{C["rune"]}" class="rglow"/>'
    return s


def royal_mason(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.15, gy + 0.2, 1.5, 1.2
    h, L, R, top = _hall(gx, gy, bx, by, bw, bd, 26, seed=1011)
    s += h
    s += door(L, 0.6, 0.38, 19)
    s += arched_window(L, 0.15, 6, 0.28, 12, rune=True) + arched_window(R, 0.45, 6, 0.32, 12, rune=True)
    s += roof_gable(bx, by, bw, bd, top, 26, SLATE, "shingle", seed=1012)
    # half-carved statue on a plinth in the yard
    x, y = P(gx + 1.55, gy + 1.65)
    s += f'<path d="M{x - 12:.1f},{y:.1f} h24 v-8 h-24 Z" fill="#F2EEE4" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{x - 7:.1f},{y - 8:.1f} V{y - 30:.1f} Q{x:.1f},{y - 38:.1f} {x + 7:.1f},{y - 30:.1f} V{y - 8:.1f} Z" fill="#E6E2D6" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 40:.1f}" r="5.4" fill="#E6E2D6" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 6:.1f},{y - 44:.1f} l3,-5 3,4 3,-4 3,5" fill="{GOLD}" stroke="{OUT}" stroke-width="1"/>'
    s += f'<path d="M{x + 7:.1f},{y - 26:.1f} l9,-8" stroke="{OUT}" stroke-width="3"/><circle cx="{x + 17:.1f}" cy="{y - 35:.1f}" r="3.4" fill="{GOLD}" stroke="{OUT}" stroke-width="1" class="rglow"/>'
    # chisel sparks
    s += f'<circle cx="{x - 12:.1f}" cy="{y - 22:.1f}" r="1.6" fill="#FFE15A"/><circle cx="{x - 16:.1f}" cy="{y - 18:.1f}" r="1.2" fill="#4FF3FF"/>'
    return s


def court_workshop(gx=0, gy=0):
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.12, gy + 0.22, 1.75, 1.4
    s += wall_box(bx, by, bw, bd, 30, "stone", "#F2EEE4", top=False, seed=1021)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += gold_band(L, 30, 0, bw) + gold_band(R, 30, 0, bd) + gold_band(L, 6, 0, bw) + gold_band(R, 6, 0, bd)
    # columns
    for u in (0.2, 0.55, 1.2, 1.55):
        x1, y1 = L.at(u, 6); x2, y2 = L.at(u, 30)
        s += line((x1, y1), (x2, y2), OUT, 7) + line((x1, y1), (x2, y2), "#FFFFFF", 4)
    s += door(L, 0.75, 0.38, 22)
    s += arched_window(R, 0.5, 8, 0.36, 14, rune=True)
    s += roof_gable(bx, by, bw, bd, 30, 26, GOLD, "steel", seed=1022)
    # golden dome
    x, y = P(bx + bw / 2, by + bd / 2, 56)
    s += f'<path d="M{x - 18:.1f},{y:.1f} Q{x - 18:.1f},{y - 26:.1f} {x:.1f},{y - 28:.1f} Q{x + 18:.1f},{y - 26:.1f} {x + 18:.1f},{y:.1f} Z" fill="{GOLD}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 10:.1f},{y - 6:.1f} Q{x - 8:.1f},{y - 20:.1f} {x:.1f},{y - 24:.1f}" stroke="#FFF4C8" stroke-width="2.4" fill="none"/>'
    s += crystal(x, y - 44, 0.8, "#FFE7A0")
    for (bxp, byp) in ((gx + 0.1, gy + 1.85), (gx + 1.9, gy + 1.85)):
        bx2, by2 = P(bxp, byp)
        s += B.rune_banner(bx2, by2, GOLD, 50, 1.1)
    return s


ART = {
    "crystal_mine": (crystal_mine, 2, 2, 70), "jewelers_hall": (jewelers_hall, 2, 2, 120), "royal_meadhall": (royal_meadhall, 2, 2, 80),
    "ember_pit": (ember_pit, 2, 2, 70), "guild_foundry": (guild_foundry, 2, 2, 120), "clockwright": (clockwright, 2, 2, 140),
    "cloud_harvester": (cloud_harvester, 2, 2, 140), "sailmakers_loft": (sailmakers_loft, 2, 2, 90), "skyship_yard": (skyship_yard, 2, 2, 110),
    "starbloom_garden": (starbloom_garden, 2, 2, 50), "alchemist_tower": (alchemist_tower, 2, 2, 175), "scriptorium": (scriptorium, 2, 2, 125),
    "marble_quarry": (marble_quarry, 2, 2, 90), "royal_mason": (royal_mason, 2, 2, 80), "court_workshop": (court_workshop, 2, 2, 120),
}
B.CATALOG.update(ART)
