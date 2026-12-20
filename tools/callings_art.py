"""Art for the Calling buildings: per Calling and Age, a producer (shed + yard) and a workshop.
The Age decides the materials (timber, pale stone, starsteel, obsidian); the Calling decides the colours and props."""
import math
import random

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 arched_window, door, ground_shadow, ellipse_r, crystal, flame, banner)
from buildings_ages import dome, glass_box
import age3
import age4
from callings_data import CALLINGS

C = PAL


def _ground(gx, gy, age, seed):
    col = ["#B89A6A", "#D8D2C2", "#8A96A8", "#4C4654"][age]
    s = poly([P(gx + 0.1, gy + 0.1), P(gx + 1.9, gy + 0.1), P(gx + 1.9, gy + 1.9), P(gx + 0.1, gy + 1.9)], col, OUT, 1.4)
    rnd = random.Random(seed)
    for _ in range(10):
        x, y = P(gx + rnd.uniform(0.2, 1.8), gy + rnd.uniform(0.2, 1.8))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(3, 6):.1f}" ry="{rnd.uniform(1.4, 2.4):.1f}" fill="{shade(col, rnd.choice([-0.12, 0.1]))}"/>'
    if age == 1:
        a, b, c = P(gx + 0.1, gy + 1.9), P(gx + 1.9, gy + 1.9), P(gx + 1.9, gy + 0.1)
        s += path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}", "none", C["gold"], 2)
    if age >= 2:
        a, b, c = P(gx + 0.1, gy + 1.9), P(gx + 1.9, gy + 1.9), P(gx + 1.9, gy + 0.1)
        s += path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}", "none", C["rune"] if age == 2 else age4.EMBER, 1.6, 'class="rglow"')
    return s


def hall(bx, by, bw, bd, h, age, col, dark, seed, rise=22):
    """Walls, windows and roof in the Age's style, roof in the Calling's colour."""
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    if age == 0:
        s = wall_box(bx, by, bw, bd, h, "plaster", C["plaster"], seed=seed)
        s += arched_window(L, 0.15, h * 0.35, 0.24, 10) + arched_window(R, bd - 0.45, h * 0.35, 0.24, 10)
        s += roof_gable(bx, by, bw, bd, h, rise, col, "shingle", seed=seed + 1)
    elif age == 1:
        s = wall_box(bx, by, bw, bd, h, "stone", "#E6E9F0", seed=seed)
        s += arched_window(L, 0.15, h * 0.35, 0.24, 11, rune=True) + arched_window(R, bd - 0.45, h * 0.35, 0.24, 11, rune=True)
        s += line(L.at(0, h - 2), L.at(bw, h - 2), C["gold"], 2.6) + line(R.at(0, h - 2), R.at(bd, h - 2), C["gold"], 2.6)
        s += roof_gable(bx, by, bw, bd, h, rise, col, "slate", seed=seed + 1)
    elif age == 2:
        s = age3.plate_wall(bx, by, bw, bd, h, seed=seed)
        s += age3.glass_strip(L, 0.1, min(0.6, bw - 0.1), h * 0.3, h * 0.65) + age3.glass_strip(R, max(0.1, bd - 0.6), bd - 0.1, h * 0.3, h * 0.65)
        s += roof_gable(bx, by, bw, bd, h, rise, col, "steel", seed=seed + 1)
    else:
        s = age4.obsidian_wall(bx, by, bw, bd, h, seed=seed)
        s += age4.ember_window(L, 0.15, h * 0.3, 0.26, 12) + age4.ember_window(R, bd - 0.45, h * 0.3, 0.26, 12)
        s += age4.scale_roof(bx, by, bw, bd, h, rise, col, seed=seed + 1)
    return s, L, R


def _flag(x, y, col, age):
    s = line((x, y), (x, y - 46), OUT, 3.4) + line((x, y), (x, y - 46), ["#7A4E2A", C["gold"], "#B9C6D6", age4.GOLD][age], 1.8)
    s += f'<path class="flag" d="M{x + 1:.1f},{y - 44:.1f} l18,4 -18,8 Z" fill="{col}" stroke="{OUT}" stroke-width="1.4"/>'
    return s


def _age_touch(gx, gy, age, col):
    """A small Age detail in the back corner: banner, gold flag, hover crystal, brazier."""
    x, y = P(gx + 1.6, gy + 0.25)    # inside the tiles: the flag must not stick out past the corner
    if age == 0:
        return _flag(x, y, col, age)
    if age == 1:
        return _flag(x, y, col, age) + f'<circle cx="{x:.1f}" cy="{y - 50:.1f}" r="3" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1"/>'
    if age == 2:
        return age3.hover_crystal(x, y - 40, 0.45, col) + line((x, y), (x, y - 14), OUT, 3.4) + line((x, y), (x, y - 14), age3.STEEL_DK, 1.8)
    return age4.brazier(x, y, 0.75)


# ---------------------------------------------------------------- producer yards
def _yard_healer(gx, gy, age, raw_col, acc):
    s = ""
    for r, v in enumerate((0.95, 1.35, 1.75)):
        a, b = P(gx + 0.9, gy + v), P(gx + 1.85, gy + v)
        s += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#5A3A26" stroke-width="12" stroke-linecap="round"/><path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#7A4E2A" stroke-width="8" stroke-linecap="round"/>'
        for k in range(4):
            x, y = P(gx + 1.0 + k * 0.24, gy + v)
            if age == 3:
                s += f'<path d="M{x:.1f},{y - 2:.1f} v-8" stroke="#3E7A2A" stroke-width="2"/>' + "".join(f'<ellipse cx="{x:.1f}" cy="{y - 14:.1f}" rx="2.6" ry="5" fill="{raw_col}" stroke="{OUT}" stroke-width=".8" transform="rotate({t} {x:.1f} {y - 11:.1f})"/>' for t in (0, 72, 144, 216, 288))
            else:
                s += f'<path d="M{x - 5:.1f},{y - 2:.1f} q2,-12 5,-14 q3,2 5,14 Z" fill="{raw_col}" stroke="{OUT}" stroke-width="1.2"/><circle cx="{x:.1f}" cy="{y - 14:.1f}" r="1.8" fill="{acc}"/>'
    if age == 2:
        x, y = P(gx + 1.6, gy + 0.45)
        s += f'<rect x="{x - 9:.1f}" y="{y - 34:.1f}" width="18" height="34" rx="8" fill="#DFF6FF" fill-opacity=".6" stroke="{OUT}" stroke-width="1.8"/><rect x="{x - 7:.1f}" y="{y - 22:.1f}" width="14" height="20" rx="6" fill="{raw_col}" class="rglow"/>'
    return s


def _yard_forge(gx, gy, age, raw_col, acc):
    x, y = P(gx + 1.3, gy + 0.55)
    rock = ["#8C8578", "#A8A296", "#6E7886", "#3A3346"][age]
    s = f'<path d="M{x - 34:.1f},{y + 10:.1f} Q{x - 26:.1f},{y - 40:.1f} {x:.1f},{y - 44:.1f} Q{x + 28:.1f},{y - 40:.1f} {x + 34:.1f},{y + 10:.1f} Z" fill="{grad(rock, "left")}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 14:.1f},{y + 8:.1f} V{y - 12:.1f} Q{x:.1f},{y - 26:.1f} {x + 14:.1f},{y - 12:.1f} V{y + 8:.1f} Z" fill="#1A1420" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 16:.1f},{y + 8:.1f} V{y - 12:.1f} M{x + 16:.1f},{y + 8:.1f} V{y - 12:.1f} M{x - 18:.1f},{y - 14:.1f} H{x + 18:.1f}" stroke="#7A4E2A" stroke-width="4"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 4:.1f}" r="3" fill="{acc}" class="rglow"/>'
    cx, cy = P(gx + 1.3, gy + 1.35)
    s += f'<path d="M{cx - 18:.1f},{cy - 16:.1f} h36 l-5,14 h-26 Z" fill="#7A4E2A" stroke="{OUT}" stroke-width="1.8"/><circle cx="{cx - 10:.1f}" cy="{cy:.1f}" r="4.4" fill="#3A3346" stroke="{OUT}" stroke-width="1.4"/><circle cx="{cx + 10:.1f}" cy="{cy:.1f}" r="4.4" fill="#3A3346" stroke="{OUT}" stroke-width="1.4"/>'
    for dx in (-9, 0, 9):
        s += f'<path d="M{cx + dx - 6:.1f},{cy - 16:.1f} l3,-7 h6 l3,7 Z" fill="{raw_col}" stroke="{OUT}" stroke-width="1.2"/><circle cx="{cx + dx:.1f}" cy="{cy - 19:.1f}" r="1.4" fill="{acc}"/>'
    s += line(P(gx + 0.9, gy + 1.8), P(gx + 1.8, gy + 1.8), "#5A3A26", 3)
    return s


def _yard_trader(gx, gy, age, raw_col, acc):
    s = ""
    x, y = P(gx + 1.5, gy + 1.0)
    awn = ["#E8463A", "#2F63D6", "#7F8EA6", "#B0243A"][age]
    s += f'<rect x="{x - 22:.1f}" y="{y - 20:.1f}" width="44" height="20" fill="#A86E3C" stroke="{OUT}" stroke-width="1.8"/>'
    s += line((x - 22, y), (x - 22, y - 42), OUT, 3) + line((x + 22, y), (x + 22, y - 42), OUT, 3)
    for k in range(4):
        s += f'<path d="M{x - 26 + k * 13:.1f},{y - 42:.1f} h13 l-2,12 q-4.5,4 -9,0 Z" fill="{awn if k % 2 == 0 else "#F4F1EA"}" stroke="{OUT}" stroke-width="1.4"/>'
    for dx, c in ((-12, raw_col), (0, acc), (12, raw_col)):
        s += f'<path d="M{x + dx - 5:.1f},{y - 20:.1f} q5,-10 10,0 Z" fill="{c}" stroke="{OUT}" stroke-width="1.2"/>'
    for (u, v) in ((0.95, 1.7), (1.25, 1.85), (1.85, 1.55)):
        bx, by = P(gx + u, gy + v)
        s += f'<path d="M{bx - 8:.1f},{by - 2:.1f} q0,-14 8,-14 q8,0 8,14 Z" fill="#C9A46A" stroke="{OUT}" stroke-width="1.4"/><path d="M{bx - 4:.1f},{by - 14:.1f} l4,-3 4,3" stroke="{OUT}" stroke-width="1.4" fill="none"/><circle cx="{bx:.1f}" cy="{by - 6:.1f}" r="2.4" fill="{raw_col}"/>'
    return s


def _yard_seer(gx, gy, age, raw_col, acc):
    x, y = P(gx + 1.2, gy + 1.15)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="34" ry="15" fill="#8C8578" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 2:.1f}" rx="28" ry="10.5" fill="{raw_col}" class="rglow"/>'
    for dx, dy in ((-16, -4), (6, -6), (18, 0), (-4, 2)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="1.6" fill="#fff" class="twinkle"/>'
    sx, sy = P(gx + 1.75, gy + 0.55)
    s += f'<path d="M{sx - 8:.1f},{sy:.1f} l2,-46 q6,-6 12,0 l2,46 Z" fill="{["#9C9AA6", "#E6E9F0", "#7F8EA6", "#4A4058"][age]}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<path d="M{sx - 2:.1f},{sy - 34:.1f} v12 l4,-4 4,4 v-12" stroke="{acc}" stroke-width="2.2" fill="none" class="rglow"/>'
    return s


def _yard_beast(gx, gy, age, raw_col, acc):
    s = ""
    pts = [P(gx + 0.9, gy + 0.9), P(gx + 1.9, gy + 0.9), P(gx + 1.9, gy + 1.9), P(gx + 0.9, gy + 1.9)]
    s += poly(pts, "#7FC25A" if age < 3 else "#5A7A4A", None, 0, 'opacity=".9"')
    wood = ["#9C6A40", "#E6E9F0", "#7F8EA6", "#4A4058"][age]
    for i in (3, 2, 1):
        a, b = pts[i], pts[(i + 1) % 4] if i != 3 else pts[2]
    for (a, b) in ((pts[3], pts[2]), (pts[2], pts[1])):
        for dz in (8, 16):
            s += line((a[0], a[1] - dz), (b[0], b[1] - dz), OUT, 3.6) + line((a[0], a[1] - dz), (b[0], b[1] - dz), wood, 2)
        for t in (0, 0.33, 0.66, 1):
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            s += line((x, y), (x, y - 20), OUT, 4) + line((x, y), (x, y - 20), wood, 2.4)
    x, y = P(gx + 1.4, gy + 1.35)
    body = ["#8A5A3A", "#F2E2C2", "#5A6070", "#2F9F7F"][age]
    s += f'<ellipse cx="{x:.1f}" cy="{y - 12:.1f}" rx="16" ry="10" fill="{body}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<path d="M{x - 10:.1f},{y - 4:.1f} v8 M{x - 4:.1f},{y - 3:.1f} v8 M{x + 6:.1f},{y - 3:.1f} v8 M{x + 11:.1f},{y - 4:.1f} v8" stroke="{OUT}" stroke-width="3"/>'
    s += f'<circle cx="{x - 18:.1f}" cy="{y - 18:.1f}" r="7" fill="{body}" stroke="{OUT}" stroke-width="1.8"/><circle cx="{x - 20:.1f}" cy="{y - 20:.1f}" r="1.4" fill="{OUT}"/>'
    if age == 0:
        s += f'<path d="M{x - 22:.1f},{y - 24:.1f} q-6,-6 -2,-10 M{x - 14:.1f},{y - 24:.1f} q4,-6 0,-10" stroke="#F3E7C9" stroke-width="2.4" fill="none"/>'
    elif age == 1:
        s += f'<path d="M{x - 2:.1f},{y - 18:.1f} q8,-20 20,-14 q-6,6 -6,12 Z" fill="#F4F1EA" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 24:.1f},{y - 18:.1f} l-6,2 6,2 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1"/>'
    elif age == 2:
        s += f'<path d="M{x - 20:.1f},{y - 26:.1f} l2,-6 3,5 M{x - 14:.1f},{y - 26:.1f} l3,-6 1,6" stroke="{OUT}" stroke-width="1.6" fill="{body}"/><path d="M{x + 14:.1f},{y - 14:.1f} l6,-4 -3,6 5,-2" stroke="{acc}" stroke-width="2" fill="none" class="rglow"/>'
    else:
        s += f'<path d="M{x - 2:.1f},{y - 18:.1f} L{x + 18:.1f},{y - 40:.1f} L{x + 14:.1f},{y - 22:.1f} L{x + 24:.1f},{y - 24:.1f} L{x + 10:.1f},{y - 12:.1f} Z" fill="{shade(body, -0.2)}" stroke="{OUT}" stroke-width="1.6"/><path d="M{x - 20:.1f},{y - 24:.1f} l-2,-6 4,3 Z" fill="{age4.GOLD}"/>'
    tx, ty = P(gx + 1.75, gy + 1.75)
    s += f'<path d="M{tx - 12:.1f},{ty - 8:.1f} h24 l-3,8 h-18 Z" fill="#7A4E2A" stroke="{OUT}" stroke-width="1.4"/><ellipse cx="{tx:.1f}" cy="{ty - 8:.1f}" rx="10" ry="2.6" fill="{raw_col}"/>'
    return s


YARDS = {"healer": _yard_healer, "forge": _yard_forge, "trader": _yard_trader, "seer": _yard_seer, "beast": _yard_beast}


# ---------------------------------------------------------------- workshop props
def _prop_healer(gx, gy, age, col, acc, L, R, h):
    x, y = L.at(0.75, h + 6)
    s = f'<rect x="{x - 10:.1f}" y="{y - 10:.1f}" width="20" height="20" rx="4" fill="#F4F1EA" stroke="{OUT}" stroke-width="1.8"/><path d="M{x - 3:.1f},{y - 7:.1f} h6 v4 h4 v6 h-4 v4 h-6 v-4 h-4 v-6 h4 Z" fill="{col}" stroke="{OUT}" stroke-width="1.2"/>'
    cx, cy = P(gx + 1.65, gy + 1.65)
    s += f'<path d="M{cx - 16:.1f},{cy - 16:.1f} Q{cx - 18:.1f},{cy:.1f} {cx:.1f},{cy + 2:.1f} Q{cx + 18:.1f},{cy:.1f} {cx + 16:.1f},{cy - 16:.1f} Z" fill="#3A3346" stroke="{OUT}" stroke-width="2"/>'
    s += f'<ellipse cx="{cx:.1f}" cy="{cy - 16:.1f}" rx="16" ry="5" fill="{acc}" stroke="{OUT}" stroke-width="1.6" class="rglow"/>'
    s += f'<g class="smoke"><circle cx="{cx:.1f}" cy="{cy - 26:.1f}" r="5" fill="#E8FFF4" opacity=".8"/><circle cx="{cx + 3:.1f}" cy="{cy - 26:.1f}" r="6" fill="#E8FFF4" opacity=".7"/><circle cx="{cx - 3:.1f}" cy="{cy - 26:.1f}" r="7" fill="#E8FFF4" opacity=".6"/></g>'
    s += f'<g>{flame(cx, cy + 4, 0.45)}</g>'
    for k, c in enumerate((acc, col, "#FF8A5A")):
        bx, by = R.at(0.3 + k * 0.18, 4)
        s += f'<path d="M{bx - 3:.1f},{by:.1f} v-6 l-2,-4 h10 l-2,4 v6 Z" fill="{c}" stroke="{OUT}" stroke-width="1"/>'
    return s


def _prop_forge(gx, gy, age, col, acc, L, R, h):
    s = poly(R.quad(0.35, 1.0, 0, h * 0.6), "#1A1420", OUT, 2) + poly(R.quad(0.42, 0.93, 0, h * 0.35), "#FF9F2E", None, 0, 'class="rglow"')
    cx, cy = P(gx + 0.45, gy + 0.5)
    s += cylinder(gx + 0.45, gy + 0.5, 0.16, h + 46, ["#8C8578", "#E6E9F0", age3.STEEL, age4.OBS][age], z=0, mat="stone" if age < 2 else "plain", cap=True)
    x, y = P(gx + 0.45, gy + 0.5, h + 48)
    s += f'<g class="smoke"><circle cx="{x:.1f}" cy="{y - 6:.1f}" r="6" fill="#C9C2D0" opacity=".8"/><circle cx="{x + 3:.1f}" cy="{y - 6:.1f}" r="7" fill="#C9C2D0" opacity=".6"/><circle cx="{x - 2:.1f}" cy="{y - 6:.1f}" r="8" fill="#C9C2D0" opacity=".5"/></g>'
    ax, ay = P(gx + 1.7, gy + 1.7)
    s += path(f"M{ax - 13:.1f},{ay - 8:.1f} h20 q4,0 6,-5 h-27 Z", "#5A6070", OUT, 1.6) + path(f"M{ax - 5:.1f},{ay:.1f} h10 l-2,-8 h-6 Z", "#3A3F4C", OUT, 1.4)
    s += f'<circle cx="{ax - 4:.1f}" cy="{ay - 14:.1f}" r="1.6" fill="#FFE15A" class="spark"/><circle cx="{ax + 2:.1f}" cy="{ay - 16:.1f}" r="1.2" fill="{acc}" class="spark"/>'
    x, y = L.at(0.5, h * 0.7)
    s += f'<path d="M{x - 8:.1f},{y:.1f} l8,-10 8,10 -8,4 Z" fill="{col}" stroke="{OUT}" stroke-width="1.4"/>'
    return s


def _prop_trader(gx, gy, age, col, acc, L, R, h):
    awn = ["#E8463A", "#2F63D6", "#7F8EA6", "#B0243A"][age]
    s = ""
    n = 5
    for k in range(n):
        a, b = L.at(0.1 + k * 0.26, h * 0.62), L.at(0.1 + (k + 1) * 0.26, h * 0.62)
        s += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{b[0]:.1f},{b[1] + 12:.1f} Q{(a[0] + b[0]) / 2:.1f},{(a[1] + b[1]) / 2 + 17:.1f} {a[0]:.1f},{a[1] + 12:.1f} Z" fill="{awn if k % 2 == 0 else "#F4F1EA"}" stroke="{OUT}" stroke-width="1.4"/>'
    x, y = R.at(0.7, h + 4)
    s += f'<rect x="{x - 12:.1f}" y="{y - 12:.1f}" width="24" height="18" rx="3" fill="{col}" stroke="{OUT}" stroke-width="1.6"/><path d="M{x:.1f},{y - 9:.1f} v12 M{x - 8:.1f},{y - 5:.1f} h16 M{x - 8:.1f},{y - 5:.1f} l-2,6 h4 Z M{x + 8:.1f},{y - 5:.1f} l-2,6 h4 Z" stroke="{OUT}" stroke-width="1.4" fill="#F4F1EA"/>'
    for (u, v, c) in ((1.5, 1.55, acc), (1.7, 1.3, col), (1.3, 1.7, "#A86E3C")):
        cx, cy = P(gx + u, gy + v); cy -= 9    # the crate stands on its spot (it used to sink into the next tile)
        s += f'<path d="M{cx - 8:.1f},{cy - 4:.1f} l8,-4 8,4 v10 l-8,4 -8,-4 Z" fill="{c}" stroke="{OUT}" stroke-width="1.4"/><path d="M{cx - 8:.1f},{cy - 4:.1f} l8,4 8,-4 M{cx:.1f},{cy:.1f} v10" stroke="{OUT}" stroke-width="1" fill="none"/>'
    return s


def _prop_seer(gx, gy, age, col, acc, L, R, h, bx, by, bw, bd, rise):
    cx, cy = bx + bw * 0.45, by + bd * 0.5
    s = dome(cx, cy, 0.42, h + rise - 6, 30, ["#5A4A9A", "#3B5FA8", "#7FE0F0", age4.DGLASS][age])
    x, y = P(cx, cy, h + rise + 18)
    s += f'<path d="M{x - 4:.1f},{y:.1f} L{x + 26:.1f},{y - 18:.1f}" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/><path d="M{x - 4:.1f},{y:.1f} L{x + 26:.1f},{y - 18:.1f}" stroke="{C["gold"]}" stroke-width="4" stroke-linecap="round"/>'
    s += f'<circle cx="{x + 27:.1f}" cy="{y - 19:.1f}" r="3" fill="{acc}" class="rglow"/>'
    bx2, by2 = P(gx + 1.7, gy + 1.65)
    s += f'<g class="hover"><path d="M{bx2 - 12:.1f},{by2 - 30:.1f} q6,-4 12,0 q6,-4 12,0 v14 q-6,-4 -12,0 q-6,-4 -12,0 Z" fill="{col}" stroke="{OUT}" stroke-width="1.6"/><path d="M{bx2:.1f},{by2 - 30:.1f} v14" stroke="{OUT}" stroke-width="1.2"/></g>'
    s += f'<ellipse cx="{bx2:.1f}" cy="{by2 - 4:.1f}" rx="10" ry="3.4" fill="{acc}" fill-opacity=".35"/>'
    return s


def _prop_beast(gx, gy, age, col, acc, L, R, h):
    q = L.quad(0.45, 1.05, 0, h * 0.75)
    s = poly(q, "#5A3A26", OUT, 2) + line(q[0], q[2], "#C9A46A", 2) + line(q[1], q[3], "#C9A46A", 2)
    x, y = L.at(0.75, h * 0.75 + 8)
    s += f'<path d="M{x - 8:.1f},{y + 4:.1f} q-2,-12 8,-14 q10,2 8,14 l-4,0 q0,-8 -4,-9 q-4,1 -4,9 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.4"/>'
    for (u, v) in ((1.65, 1.7), (1.85, 1.45)):
        hx, hy = P(gx + u, gy + v)
        s += f'<path d="M{hx - 10:.1f},{hy - 4:.1f} l10,-5 10,5 v8 l-10,5 -10,-5 Z" fill="#E9C46A" stroke="{OUT}" stroke-width="1.4"/><path d="M{hx - 10:.1f},{hy - 4:.1f} l10,5 10,-5 M{hx - 6:.1f},{hy:.1f} l10,-5" stroke="#B08452" stroke-width="1"/>'
    return s


def producer(cls, age, gx=0, gy=0):
    Cl = CALLINGS[cls]
    A = Cl["ages"][age]
    raw_col, acc = A["raw"][2][1], A["raw"][2][2]
    s = _ground(gx, gy, age, hash((cls, age, 1)) % 9999)
    t, L, R = hall(gx + 0.12, gy + 0.15, 0.75, 0.75, 22, age, Cl["col"], Cl["dark"], 3100 + age * 10, rise=18)
    s += t + door(L, 0.25, 0.25, 15) if age < 2 else t
    s += YARDS[cls](gx, gy, age, raw_col, acc)
    s += _age_touch(gx, gy, age, Cl["col"])
    return s


def workshop(cls, age, gx=0, gy=0):
    Cl = CALLINGS[cls]
    A = Cl["ages"][age]
    acc = A["goods"][4][2][1]
    s = _ground(gx, gy, age, hash((cls, age, 2)) % 9999)
    bx, by, bw, bd, h, rise = gx + 0.15, gy + 0.2, 1.4, 1.25, [30, 32, 30, 32][age], 24
    t, L, R = hall(bx, by, bw, bd, h, age, Cl["col"], Cl["dark"], 3200 + age * 10, rise)
    if cls != "seer":
        s += t + door(L, 0.95, 0.3, 18)
    else:
        s += t + door(L, 0.95, 0.3, 18)
    if cls == "seer":
        s += _prop_seer(gx, gy, age, Cl["col"], acc, L, R, h, bx, by, bw, bd, rise)
    else:
        s += {"healer": _prop_healer, "forge": _prop_forge, "trader": _prop_trader, "beast": _prop_beast}[cls](gx, gy, age, Cl["col"], acc, L, R, h)
    s += _age_touch(gx, gy, age, Cl["col"])
    return s


def key(cls, age, kind):
    return f"cl_{cls}_{age + 1}_{kind}"


ART = {}
for _c in CALLINGS:
    for _a in range(4):
        ART[key(_c, _a, "farm")] = ((lambda c, a: lambda gx=0, gy=0: producer(c, a, gx, gy))(_c, _a), 2, 2, 85)
        ART[key(_c, _a, "lab")] = ((lambda c, a: lambda gx=0, gy=0: workshop(c, a, gx, gy))(_c, _a), 2, 2, 120 if _c == "seer" else 105)
