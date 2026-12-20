"""Era 1 buildings & props — rune-tech Viking style (timber, turf, slate and starsteel, lit by glowing runes)."""
import math
import random

from iso import (PAL, OUT, OW, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof,
                 arched_window, door, banner, ground_shadow, flame, ellipse_r, uid, rune_strip, rune_glyph, crystal,
                 round_shield, dragon_horns)

C = PAL


def star(x, y, r=7, fill=C["gold"], cls=""):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    c = f' class="{cls}"' if cls else ""
    return poly(pts, fill, OUT, 1.4, c)


def weathervane(x, y, h=26):
    """The Starvane: a golden star weathervane — the game's emblem."""
    s = line((x, y), (x, y - h), OUT, 3.4) + line((x, y), (x, y - h), C["gold_dk"], 1.6)
    s += line((x - 9, y - h * 0.45), (x + 9, y - h * 0.45), OUT, 2.6) + line((x - 9, y - h * 0.45), (x + 9, y - h * 0.45), C["gold"], 1.2)
    s += f'<circle cx="{x:.1f}" cy="{y - h - 4:.1f}" r="12" fill="{C["gold"]}" opacity="0.35" class="glowpulse"/>'
    s += star(x, y - h - 4, 8)
    return s


def chimney(gx, gy, z, h, smoke=True):
    s = wall_box(gx, gy, 0.22, 0.22, h, "stone", C["stone_dk"], z=z, seed=9)
    if smoke:
        x, y = P(gx + 0.11, gy + 0.11, z + h + 4)
        s += (f'<g class="smoke"><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#FFFFFF" opacity="0.7"/>'
              f'<circle cx="{x + 5:.1f}" cy="{y - 9:.1f}" r="7" fill="#FFFFFF" opacity="0.5"/>'
              f'<circle cx="{x + 12:.1f}" cy="{y - 20:.1f}" r="9" fill="#FFFFFF" opacity="0.3"/></g>')
    return s


# ---------------------------------------------------------------- buildings (rune-tech Viking)
def rune_banner(x, y, color=C["banner_b"], h=34, size=1.0):
    """Banner pole topped with a small aether crystal."""
    s = banner(x, y, color, h, size)
    s += f'<circle cx="{x:.1f}" cy="{y - h - 2:.1f}" r="5" fill="{C["rune"]}" opacity=".45" class="rglow"/>'
    return s


def brazier(gx, gy, z=0, s_=0.7):
    x, y = P(gx, gy, z)
    s = path(f"M{x - 7:.1f},{y:.1f} L{x - 4:.1f},{y - 12:.1f} M{x + 7:.1f},{y:.1f} L{x + 4:.1f},{y - 12:.1f}", "none", OUT, 2.6)
    s += path(f"M{x - 9:.1f},{y - 14:.1f} L{x + 9:.1f},{y - 14:.1f} L{x + 6:.1f},{y - 9:.1f} L{x - 6:.1f},{y - 9:.1f} Z", C["steel"], OUT, 1.4)
    s += flame(x, y - 14, s_, rune=True)
    return s


def town_hall(gx=0, gy=0, vane=True):
    """The Great Hall: a carved longhouse on a rune-lit plinth, with the Starvane spire behind it."""
    # a stone foundation that hugs the hall (not a slab over the whole plot)
    fx, fy, fw, fd = gx, gy + 1.0, 4.0, 3.0      # foundation = exactly the hall's 4x3 tiles (no unusable strip around it)
    s = ground_shadow(fx, fy, fw, fd)
    s += wall_box(fx, fy, fw, fd, 12, "stone", C["slate_st"], seed=11)
    s += rune_strip(Face(fx, fy, fw, fd, 0, "L"), 6, 0.2, fw - 0.2, 9, seed=0)
    s += rune_strip(Face(fx, fy, fw, fd, 0, "R"), 6, 0.2, fd - 0.2, 9, seed=3)
    # longhouse hall
    hx, hy, hw, hd, hh = gx + 0.45, gy + 1.3, 3.1, 2.25, 36
    s += wall_box(hx, hy, hw, hd, hh, "wood", C["dtimber"], z=12, top=False, seed=13)
    L, R = Face(hx, hy, hw, hd, 12, "L"), Face(hx, hy, hw, hd, 12, "R")
    s += door(L, 1.35, 0.42, 24)
    for u in (0.3, 2.35):
        s += arched_window(L, u, 6, 0.3, 13)
    for u in (0.35, 1.5):
        s += arched_window(R, u, 6, 0.3, 13, rune=True)
    for k, u in enumerate((0.2, 0.62, 1.04, 1.95, 2.37, 2.8)):
        x, y = L.at(u + 0.08, 29)
        s += round_shield(x, y, 6.5, [C["banner_r"], C["banner_b"], C["bronze"]][k % 3])
    s += roof_gable(hx, hy, hw, hd, 12 + hh, 40, C["shingle"], "shingle", seed=14)
    # the Starvane floats above the ridge: crystal in a spinning ring, with the vane on top
    cx, cy = P(hx + hw / 2, hy + hd / 2, 12 + hh + 40 + 26)
    if vane: s += (f'<g class="hover"><g transform="translate({cx:.1f},{cy:.1f})"><ellipse rx="22" ry="7" fill="none" stroke="{OUT}" stroke-width="4"/>'
          f'<ellipse rx="22" ry="7" fill="none" stroke="{C["bronze"]}" stroke-width="2" class="ring"/></g>{crystal(cx, cy, 0.9)}{weathervane(cx, cy - 14, 20)}</g>')
    # banners + rune braziers by the steps
    for bxp, byp, col in ((gx + 0.25, gy + 3.75, C["banner_b"]), (gx + 3.75, gy + 3.75, C["banner_r"])):
        bx, by = P(bxp, byp, 12)
        s += rune_banner(bx, by, col, 40)
    s += wall_box(gx + 1.6, gy + 3.55, 0.8, 0.45, 6, "stone", C["stone_dk"], seed=15)
    s += brazier(gx + 1.35, gy + 3.85, 12) + brazier(gx + 2.65, gy + 3.85, 12)
    return s


def cottage(gx=0, gy=0, roof="turf", seed=21):
    """Turf hut: timber walls, grassy roof, warm hearth light and a rune lamp."""
    s = ground_shadow(gx + 0.15, gy + 0.2, 1.7, 1.6)
    bx, by, bw, bd, bh = gx + 0.25, gy + 0.35, 1.5, 1.3, 22
    s += wall_box(bx, by, bw, bd, 5, "stone", C["slate_st"], seed=seed)
    s += wall_box(bx, by, bw, bd, bh - 5, "wood", "#8A5A3A", z=5, top=False, seed=seed)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.95, 0.32, 17)
    s += arched_window(L, 0.25, 8, 0.3, 10)
    s += arched_window(R, 0.45, 8, 0.32, 10)
    x, y = L.at(0.65, 15)
    s += round_shield(x, y, 5, C["banner_b"] if roof == "turf" else C["banner_r"])
    s += chimney(bx + 1.05, by + 0.25, bh + 8, 10)
    color = C["turf"] if roof == "turf" else C["shingle"]
    s += roof_gable(bx, by, bw, bd, bh, 24, color, roof, seed=seed)
    # rune lamp post
    x, y = P(gx + 0.15, gy + 1.85)
    s += line((x, y), (x, y - 24), OUT, 3.4) + line((x, y), (x, y - 24), C["steel"], 1.6)
    s += f'<circle cx="{x:.1f}" cy="{y - 27:.1f}" r="4.5" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    return s


def workshop(gx=0, gy=0):
    """Rune Forge: stone smithy that hammers Starsteel ingots over an aether furnace."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.25, 1.5, 24
    s += wall_box(bx, by, bw, bd, bh, "stone", C["slate_st"], top=False, seed=31)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += poly(R.quad(0.35, 1.15, 0, 17), "#1B2433", OUT, 2)
    s += poly(R.quad(0.45, 1.05, 0, 9), C["rune"], None, 0, 'opacity=".85" class="rglow"')
    s += arched_window(L, 0.45, 8, 0.32, 10, rune=True)
    s += rune_strip(L, 19, 0.1, 1.15, 3, seed=2)
    s += chimney(bx + 0.3, by + 0.4, bh + 10, 18)
    s += roof_gable(bx, by, bw, bd, bh, 20, C["shingle"], "shingle", seed=32)
    # starsteel ingot stack
    for (lx, ly, lz) in ((1.5, 0.45, 0), (1.5, 0.85, 0), (1.5, 1.25, 0), (1.5, 0.65, 7), (1.5, 1.05, 7), (1.5, 0.85, 14)):
        x, y = P(gx + lx, gy + ly, lz + 4)
        s += path(f"M{x - 9:.1f},{y + 3:.1f} L{x + 9:.1f},{y + 3:.1f} L{x + 6:.1f},{y - 4:.1f} L{x - 6:.1f},{y - 4:.1f} Z", grad(C["steel_lt"], "top"), OUT, 1.5)
        s += line((x - 5, y - 1), (x + 5, y - 1), C["rune"], 1.2, 0.8, 'class="rglow"')
    # anvil
    x, y = P(gx + 0.55, gy + 1.75, 0)
    s += path(f"M{x - 4:.1f},{y:.1f} L{x + 4:.1f},{y:.1f} L{x + 3:.1f},{y - 7:.1f} L{x - 3:.1f},{y - 7:.1f} Z", C["steel_dk"], OUT, 1.4)
    s += path(f"M{x - 11:.1f},{y - 7:.1f} L{x + 9:.1f},{y - 7:.1f} L{x + 7:.1f},{y - 12:.1f} L{x - 6:.1f},{y - 12:.1f} Q{x - 10:.1f},{y - 11:.1f} {x - 11:.1f},{y - 7:.1f} Z", grad(C["steel"], "top"), OUT, 1.5)
    s += f'<circle cx="{x + 2:.1f}" cy="{y - 15:.1f}" r="2.2" fill="{C["rune"]}" class="spark"/>'
    return s


def windmill(gx=0, gy=0):
    """Aether Mill: stone tower, steel cap, sailcloth blades edged with rune light."""
    s = ground_shadow(gx + 0.3, gy + 0.3, 1.4, 1.4)
    cx, cy = gx + 1, gy + 1
    s += cylinder(cx, cy, 0.58, 56, C["slate_st"], mat="stone", cap=False, seed=41)
    x, y = P(cx, cy, 20)
    rx, ry = ellipse_r(0.58)
    s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2, 'class="rglow"')
    s += door(Face(cx - 0.4, cy - 0.4, 0.8, 0.8, 0, "L"), 0.25, 0.32, 16)
    xw, yw = P(cx, cy, 36)
    s += f'<rect x="{xw - 14:.1f}" y="{yw:.1f}" width="8" height="10" rx="4" fill="{C["window"]}" stroke="{OUT}" stroke-width="2" class="win"/>'
    s += cone_roof(cx, cy, 0.58, 56, 30, C["steel"])
    hx, hy = P(cx + 0.45, cy + 0.45, 66)
    blades = ""
    for k in range(4):
        blades += (f'<g transform="rotate({k * 90})">'
                   f'<rect x="-2" y="-46" width="4" height="44" fill="{C["dtimber"]}" stroke="{OUT}" stroke-width="1.4"/>'
                   f'<rect x="2" y="-44" width="11" height="34" fill="#34405E" stroke="{OUT}" stroke-width="1.4"/>'
                   f'<line x1="12" y1="-43" x2="12" y2="-11" stroke="{C["rune"]}" stroke-width="1.6" class="rglow"/>'
                   f'<line x1="2" y1="-27" x2="13" y2="-27" stroke="{OUT}" stroke-width="0.8" opacity=".6"/></g>')
    s += (f'<g transform="translate({hx:.1f},{hy:.1f}) scale(1.3,1.12) skewY(-12)"><g class="sails">{blades}</g>'
          f'<circle r="6" fill="{C["steel"]}" stroke="{OUT}" stroke-width="1.6"/><circle r="3" fill="{C["rune"]}" class="rglow"/></g>')
    return s


def storehouse(gx=0, gy=0):
    """Clan Vault: stone base, riveted starsteel walls, a round rune-lock door."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.7, 1.25, 26
    s += wall_box(bx, by, bw, bd, 7, "stone", C["slate_st"], seed=61)
    s += wall_box(bx, by, bw, bd, bh - 7, "plain", C["steel"], z=7, top=False, seed=62)
    L, R = Face(bx, by, bw, bd, 7, "L"), Face(bx, by, bw, bd, 7, "R")
    for u in (0.4, 0.85, 1.3):
        s += line(L.at(u, 0), L.at(u, bh - 7), C["steel_dk"], 1.4, 0.8)
    for u in (0.4, 0.85):
        s += line(R.at(u, 0), R.at(u, bh - 7), OUT, 1.2, 0.5)
    x, y = L.at(0.85, 9)
    s += (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="10" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="2"/>'
          f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6.5" ry="6.5" fill="none" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>')
    s += rune_glyph(x, y, 4, 0.7)
    s += roof_gable(bx, by, bw, bd, bh, 22, C["steel"], "steel", seed=63)
    for (bxp, byp) in ((gx + 1.75, gy + 1.6), (gx + 1.45, gy + 1.8)):
        s += cylinder(bxp, byp, 0.15, 14, C["wood"], mat="wood")
        x, y = P(bxp, byp, 4)
        rx, ry = ellipse_r(0.15)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["steel_dk"], 1.6)
    s += wall_box(gx + 0.2, gy + 1.55, 0.35, 0.35, 10, "wood", C["wood_lt"], seed=64)
    return s



def _coins(x, y, n, r=7):
    """A little stack of rune coins."""
    s = ""
    for k in range(n):
        yy = y - k * 3.2
        s += (f'<ellipse cx="{x:.1f}" cy="{yy + 1.4:.1f}" rx="{r:.1f}" ry="{r * 0.48:.1f}" fill="{C["gold_dk"]}" stroke="{OUT}" stroke-width="1.3"/>'
              f'<ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="{r:.1f}" ry="{r * 0.48:.1f}" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.3"/>')
    return s


def coin_hoard(gx=0, gy=0):
    """Runecoin Treasury: a round stone strongroom with a golden dome, a big rune coin over the door, coins piled outside."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 1.7, 1.7)
    s += wall_box(gx + 0.25, gy + 0.25, 1.5, 1.5, 6, "stone", C["slate_st"], seed=811)
    cx, cy = gx + 0.95, gy + 0.95
    s += cylinder(cx, cy, 0.6, 30, C["stone_bl"], z=6, mat="stone", cap=False, seed=812)
    rx, ry = ellipse_r(0.6)
    for zz in (14, 32):
        x, y = P(cx, cy, zz)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["gold"] if zz == 32 else C["rune"], 2.4, 'class="rglow"' if zz == 14 else "")
    x, y = P(cx, cy, 36)
    s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x + rx:.1f},{y:.1f} Z", C["gold_dk"], OUT, 2)
    s += path(f"M{x - rx:.1f},{y:.1f} C{x - rx:.1f},{y - 34:.1f} {x + rx:.1f},{y - 34:.1f} {x + rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x - rx:.1f},{y:.1f} Z",
              grad(C["gold"], "left"), OUT, 2.4)
    s += path(f"M{x - rx * 0.55:.1f},{y - 8:.1f} C{x - rx * 0.5:.1f},{y - 20:.1f} {x - rx * 0.2:.1f},{y - 24:.1f} {x:.1f},{y - 25:.1f}", "none", "#FFF6C8", 2.2, 'opacity=".8"')
    s += (f'<circle cx="{x:.1f}" cy="{y - 28:.1f}" r="5.5" fill="{C["gold"]}" stroke="{OUT}" stroke-width="2"/>'
          f'<circle cx="{x:.1f}" cy="{y - 28:.1f}" r="2.4" fill="{C["rune"]}" class="rglow"/>')
    dx, dy = P(cx + 0.42, cy + 0.42, 6)
    s += (f'<path d="M{dx - 8:.1f},{dy:.1f} L{dx - 8:.1f},{dy - 13:.1f} Q{dx:.1f},{dy - 21:.1f} {dx + 8:.1f},{dy - 13:.1f} L{dx + 8:.1f},{dy:.1f} Z" '
          f'fill="{C["dtimber"]}" stroke="{OUT}" stroke-width="2"/>'
          f'<circle cx="{dx:.1f}" cy="{dy - 25:.1f}" r="8.5" fill="{C["gold"]}" stroke="{OUT}" stroke-width="2"/>'
          f'<circle cx="{dx:.1f}" cy="{dy - 25:.1f}" r="5.6" fill="none" stroke="{C["gold_dk"]}" stroke-width="1.4"/>')
    s += rune_glyph(dx, dy - 25, 2, 0.55, C["gold_dk"], "")
    for (u, v, n) in ((1.6, 1.15, 4), (1.15, 1.6, 3), (1.55, 1.5, 2)):
        x, y = P(gx + u, gy + v)
        s += _coins(x, y - 2, n)
    return s


def steel_depot(gx=0, gy=0):
    """Starsteel Depot: a steel-roofed open shed on a stone floor, stacked glowing starsteel bars inside, a crate by the side."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    s += wall_box(gx + 0.15, gy + 0.15, 1.7, 1.7, 5, "stone", C["slate_st"], seed=821)
    bx, by, bw, bd, bh = gx + 0.25, gy + 0.25, 1.5, 1.15, 28
    s += wall_box(bx, by, bw, 0.18, bh - 5, "plain", C["steel_dk"], z=5, seed=822)          # back wall
    s += wall_box(bx, by, 0.18, bd, bh - 5, "plain", C["steel"], z=5, seed=823)            # side wall
    for k in range(3):                                                                        # ingot stacks
        for j, (u, v) in enumerate(((0.55, 0.55), (1.0, 0.55), (0.55, 0.95), (1.0, 0.95))):
            if k == 2 and j > 1:
                continue
            s += wall_box(gx + u, gy + v, 0.36, 0.2, 4.5, "plain", C["steel_lt"], z=5 + k * 4.5, seed=830 + k * 4 + j)
    for (u, v) in ((0.73, 0.65), (1.18, 1.05)):
        x, y = P(gx + u, gy + v, 19)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{C["rune"]}" class="rglow"/>'
    for (u, v) in ((bx + bw, by + bd), (bx + bw, by)):                                       # front posts
        s += line(P(u, v, 5), P(u, v, bh), OUT, 5) + line(P(u, v, 5), P(u, v, bh), C["steel"], 3)
    s += roof_gable(bx, by, bw, bd, bh, 14, C["steel"], "steel", over=0.08, seed=824)
    x, y = P(bx + bw / 2, by + bd / 2, bh + 14)
    s += crystal(x, y - 2, 0.55)
    s += wall_box(gx + 0.3, gy + 1.45, 0.4, 0.38, 11, "wood", C["wood_lt"], z=5, seed=825)
    s += rune_strip(Face(gx + 0.3, gy + 1.45, 0.4, 0.38, 5, "L"), 6, 0.15, 0.85, 1, seed=8)
    return s

def scholar_tower(gx=0, gy=0):
    """Seer's Spire: rune-banded stone tower, a crystal orbiting above the roof."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 1.7, 1.7)
    s += wall_box(gx + 0.9, gy + 0.95, 0.9, 0.85, 18, "wood", C["dtimber"], top=False, seed=71)
    s += roof_gable(gx + 0.9, gy + 0.95, 0.9, 0.85, 18, 14, C["turf"], "turf", seed=72)
    cx, cy = gx + 0.8, gy + 0.8
    s += cylinder(cx, cy, 0.5, 70, C["stone_bl"], mat="stone", cap=False, seed=73)
    rx, ry = ellipse_r(0.5)
    for zz in (12, 62):
        x, y = P(cx, cy, zz)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2, 'class="rglow"')
    for zz in (24, 46):
        x, y = P(cx, cy, zz)
        s += f'<rect x="{x - 4:.1f}" y="{y - 12:.1f}" width="8" height="13" rx="4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="2" class="win rwin"/>'
    s += cone_roof(cx, cy, 0.5, 70, 40, "#4B3F8F")
    x, y = P(cx, cy, 128)
    s += (f'<g transform="translate({x:.1f},{y:.1f})"><ellipse rx="18" ry="6" fill="none" stroke="{OUT}" stroke-width="3.6"/>'
          f'<ellipse rx="18" ry="6" fill="none" stroke="{C["aether"]}" stroke-width="1.8" class="ring"/></g>')
    s += crystal(x, y, 0.8, C["aether"])
    x2, y2 = P(cx + 0.45, cy + 0.2, 56)
    s += line((x2, y2), (x2 + 16, y2 - 10), OUT, 5) + line((x2, y2), (x2 + 16, y2 - 10), C["bronze"], 3)
    s += f'<circle cx="{x2 + 16:.1f}" cy="{y2 - 10:.1f}" r="2.2" fill="{C["rune"]}" class="rglow"/>'
    return s


def bonfire(gx=0, gy=0):
    """Rune Brazier: stone ring and a cold blue aether flame."""
    s = ""
    cx, cy = gx + 0.5, gy + 0.5
    rnd = random.Random(81)
    for k in range(8):
        a = k / 8 * math.tau
        x, y = P(cx + 0.32 * math.cos(a), cy + 0.32 * math.sin(a), 0)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5.5" ry="4" fill="{shade(C["slate_st"], rnd.uniform(-0.2, 0.1))}" stroke="{OUT}" stroke-width="1.4"/>'
        if k % 2 == 0:
            s += f'<circle cx="{x:.1f}" cy="{y - 1:.1f}" r="1.3" fill="{C["rune"]}" class="rglow"/>'
    x, y = P(cx, cy, 2)
    s += line((x - 10, y + 2), (x + 10, y - 4), OUT, 5) + line((x - 10, y + 2), (x + 10, y - 4), C["dtimber"], 3)
    s += line((x - 9, y - 4), (x + 9, y + 2), OUT, 5) + line((x - 9, y - 4), (x + 9, y + 2), C["wood"], 3)
    s += flame(x, y - 2, 1.0, rune=True)
    return s


def well(gx=0, gy=0):
    """Crystal Well: glowing aether water under a little shingle roof."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 0.8, 0.8)
    cx, cy = gx + 0.5, gy + 0.5
    s += cylinder(cx, cy, 0.34, 14, C["slate_st"], mat="stone", cap=False, seed=91)
    x, y = P(cx, cy, 14)
    rx, ry = ellipse_r(0.34)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{C["stone_dk"]}" stroke="{OUT}" stroke-width="{OW}"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="{rx * 0.75:.1f}" ry="{ry * 0.7:.1f}" fill="{C["rune"]}" class="rglow"/>'
    for dx in (-rx + 3, rx - 3):
        s += line((x + dx, y + 2), (x + dx, y - 26), OUT, 4) + line((x + dx, y + 2), (x + dx, y - 26), C["dtimber"], 2)
    s += line((x - rx, y - 26), (x + rx, y - 26), OUT, 3) + line((x - rx, y - 26), (x + rx, y - 26), C["wood_lt"], 1.6)
    s += poly([(x - rx - 6, y - 24), (x, y - 40), (x + rx + 6, y - 24), (x, y - 20)], grad(C["shingle"], "roofl"), OUT, 2)
    s += crystal(x, y - 12, 0.45)
    return s


def watchtower(gx=0, gy=0):
    """Sky Beacon: timber lookout topped by a pulsing aether beacon."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    legs = [(0.2, 0.2), (0.8, 0.2), (0.8, 0.8), (0.2, 0.8)]
    for lx, ly in legs[:2] + legs[3:]:
        a, b = P(gx + lx, gy + ly, 0), P(gx + lx, gy + ly, 46)
        s += line(a, b, OUT, 5) + line(a, b, C["dtimber"], 3)
    a, b = P(gx + 0.2, gy + 0.8, 4), P(gx + 0.8, gy + 0.8, 40)
    s += line(a, b, OUT, 4) + line(a, b, C["wood"], 2)
    a, b = P(gx + 0.8, gy + 0.2, 4), P(gx + 0.8, gy + 0.8, 40)
    s += line(a, b, OUT, 4) + line(a, b, shade(C["wood"], -0.2), 2)
    a, b = P(gx + 0.8, gy + 0.8, 0), P(gx + 0.8, gy + 0.8, 46)
    s += line(a, b, OUT, 5) + line(a, b, C["dtimber"], 3)
    s += wall_box(gx + 0.05, gy + 0.05, 0.9, 0.9, 12, "wood", C["wood"], z=46, seed=101)
    s += rune_strip(Face(gx + 0.05, gy + 0.05, 0.9, 0.9, 46, "L"), 6, 0.08, 0.82, 2, seed=5)
    s += roof_gable(gx + 0.1, gy + 0.1, 0.8, 0.8, 64, 18, C["shingle"], "shingle", over=0.08, seed=102)   # eaves stay inside the tile
    x, y = P(gx + 0.5, gy + 0.5, 94)
    s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{C["rune"]}" opacity=".18" class="beacon"/>'
    s += crystal(x, y, 0.6)
    return s


def farm_field(gx=0, gy=0):
    s = poly([P(gx + 0.08, gy + 0.08), P(gx + 1.92, gy + 0.08), P(gx + 1.92, gy + 1.92), P(gx + 0.08, gy + 1.92)],
             C["dirt"], OUT, 1.6)
    rnd = random.Random(51)
    for i in range(6):
        t = 0.25 + i * 0.3
        a, b = P(gx + 0.2, gy + t), P(gx + 1.8, gy + t)
        s += line(a, b, C["dirt_dk"], 3, 0.8)
    for i in range(6):
        t = 0.25 + i * 0.3
        for k in range(7):
            u = 0.25 + k * 0.23
            x, y = P(gx + u, gy + t)
            hgt = 9 + rnd.random() * 4
            s += path(f"M{x - 3:.1f},{y:.1f} Q{x - 2:.1f},{y - hgt:.1f} {x:.1f},{y - hgt - 2:.1f} Q{x + 2:.1f},{y - hgt:.1f} {x + 3:.1f},{y:.1f} Z",
                      C["crop"], OUT, 0.9, 'class="sway"')
    # fence along the front edges
    for k in range(9):
        u = k * 0.24
        for (a, b) in (((gx + u, gy + 2.0), None),):
            pass
    for k in range(9):
        x, y = P(gx + 0.04 + k * 0.24, gy + 2.0)
        s += line((x, y), (x, y - 10), OUT, 3.2) + line((x, y), (x, y - 10), C["wood_lt"], 1.6)
    s += line(P(gx + 0.04, gy + 2.0, 6), P(gx + 1.96, gy + 2.0, 6), OUT, 3) + line(P(gx + 0.04, gy + 2.0, 6), P(gx + 1.96, gy + 2.0, 6), C["wood_lt"], 1.4)
    return s



# ---------------------------------------------------------------- nature
def oak(gx=0, gy=0, s_=1.0, seed=1):
    x, y = P(gx + 0.5, gy + 0.5)
    rnd = random.Random(seed)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{18 * s_:.1f}" ry="{8 * s_:.1f}" fill="#1E3A12" opacity="0.25"/>'
    s += path(f"M{x - 4 * s_:.1f},{y:.1f} L{x - 2.5 * s_:.1f},{y - 24 * s_:.1f} L{x + 3 * s_:.1f},{y - 24 * s_:.1f} L{x + 4.5 * s_:.1f},{y:.1f} Z",
              grad(C["timber"], "cyl"), OUT, 1.8)
    blobs = [(-11, -30, 13), (11, -32, 13), (0, -44, 15), (-6, -36, 11), (7, -40, 11)]
    for bx, by, r in blobs:
        s += f'<circle cx="{x + bx * s_:.1f}" cy="{y + by * s_:.1f}" r="{(r + 1.6) * s_:.1f}" fill="{OUT}"/>'
    for bx, by, r in blobs:
        s += f'<circle cx="{x + bx * s_:.1f}" cy="{y + by * s_:.1f}" r="{r * s_:.1f}" fill="{C["leaf_dk"]}"/>'
    for bx, by, r in blobs:
        s += f'<circle cx="{x + (bx - 2) * s_:.1f}" cy="{y + (by - 3) * s_:.1f}" r="{r * 0.78 * s_:.1f}" fill="{C["leaf"]}"/>'
    for bx, by, r in blobs[2:4]:
        s += f'<circle cx="{x + (bx - 5) * s_:.1f}" cy="{y + (by - 6) * s_:.1f}" r="{r * 0.35 * s_:.1f}" fill="{C["grass_lt"]}" opacity="0.9"/>'
    if rnd.random() < 0.5:
        s += f'<circle cx="{x + 6 * s_:.1f}" cy="{y - 30 * s_:.1f}" r="{2.6 * s_:.1f}" fill="#E8463A" stroke="{OUT}" stroke-width="0.8"/>'
    return s


def pine(gx=0, gy=0, s_=1.0):
    x, y = P(gx + 0.5, gy + 0.5)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{14 * s_:.1f}" ry="{6 * s_:.1f}" fill="#1E3A12" opacity="0.25"/>'
    s += f'<rect x="{x - 3 * s_:.1f}" y="{y - 12 * s_:.1f}" width="{6 * s_:.1f}" height="{12 * s_:.1f}" fill="{C["timber"]}" stroke="{OUT}" stroke-width="1.6"/>'
    for k, (w, h, yy) in enumerate(((18, 22, -10), (15, 20, -24), (11, 18, -37))):
        w, h, yy = w * s_, h * s_, yy * s_
        s += path(f"M{x - w:.1f},{y + yy:.1f} L{x:.1f},{y + yy - h:.1f} L{x + w:.1f},{y + yy:.1f} Q{x:.1f},{y + yy + 5 * s_:.1f} {x - w:.1f},{y + yy:.1f} Z",
                  C["pine_dk"], OUT, 1.8)
        s += path(f"M{x - w * 0.8:.1f},{y + yy - 1:.1f} L{x:.1f},{y + yy - h + 2:.1f} L{x + w * 0.1:.1f},{y + yy + 1:.1f} Z",
                  C["pine"], None, 0)
    return s


def rock(gx=0, gy=0, s_=1.0, seed=3):
    x, y = P(gx + 0.5, gy + 0.5)
    rnd = random.Random(seed)
    w, h = 16 * s_, 12 * s_
    pts = [(x - w, y), (x - w * 0.7, y - h * 0.7), (x - w * 0.1, y - h), (x + w * 0.6, y - h * 0.8), (x + w, y - h * 0.1),
           (x + w * 0.5, y + h * 0.35), (x - w * 0.5, y + h * 0.3)]
    pts = [(px + rnd.uniform(-1.5, 1.5), py + rnd.uniform(-1.5, 1.5)) for px, py in pts]
    s = poly(pts, grad(C["stone"], "top"), OUT, 1.8)
    s += poly([pts[3], pts[4], pts[5], (x + w * 0.1, y - h * 0.2)], shade(C["stone"], -0.3), None, 0, 'opacity="0.8"')
    s += line((x - w * 0.6, y - h * 0.6), (x - w * 0.1, y - h * 0.85), "#FFFFFF", 1.6, 0.6)
    return s


def bush(gx=0, gy=0, s_=1.0, flowers=True):
    x, y = P(gx + 0.5, gy + 0.5)
    s = ""
    for bx, by, r in ((-7, -4, 7), (6, -4, 7), (0, -9, 8)):
        s += f'<circle cx="{x + bx * s_:.1f}" cy="{y + by * s_:.1f}" r="{(r + 1.5) * s_:.1f}" fill="{OUT}"/>'
    for bx, by, r in ((-7, -4, 7), (6, -4, 7), (0, -9, 8)):
        s += f'<circle cx="{x + bx * s_:.1f}" cy="{y + by * s_:.1f}" r="{r * s_:.1f}" fill="{C["leaf"]}"/>'
    if flowers:
        for fx, fy in ((-6, -8), (3, -12), (7, -5)):
            s += f'<circle cx="{x + fx * s_:.1f}" cy="{y + fy * s_:.1f}" r="{2 * s_:.1f}" fill="#FF7AA2"/>'
    return s


def road(gx=0, gy=0, seed=5):
    """Cobblestone road tile."""
    rnd = random.Random(seed + int(gx * 13 + gy * 7))
    s = poly([P(gx, gy, 1), P(gx + 1, gy, 1), P(gx + 1, gy + 1, 1), P(gx, gy + 1, 1)], C["cobble"], None, 0)
    for i in range(4):
        for j in range(4):
            u = gx + (i + 0.5) / 4 + rnd.uniform(-0.04, 0.04)
            v = gy + (j + 0.5) / 4 + rnd.uniform(-0.04, 0.04)
            x, y = P(u, v, 1)
            s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6.2" ry="3.3" fill="{shade(C["cobble"], rnd.uniform(-0.18, 0.06))}" stroke="{shade(C["cobble"], -0.4)}" stroke-width="0.8"/>'
    return s


CATALOG = {
    "town_hall":     (town_hall, 4, 4, 250),
    "cottage":       (cottage, 2, 2, 75),
    "cottage_red":   (lambda gx=0, gy=0: cottage(gx, gy, "shingle", 25), 2, 2, 75),
    "workshop":      (workshop, 2, 2, 70),
    "windmill":      (windmill, 2, 2, 165),
    "farm_field":    (farm_field, 2, 2, 25),
    "storehouse":    (storehouse, 2, 2, 70),
    "coin_hoard":    (coin_hoard, 2, 2, 78),
    "steel_depot":   (steel_depot, 2, 2, 62),
    "scholar_tower": (scholar_tower, 2, 2, 170),
    "bonfire":       (bonfire, 1, 1, 50),
    "well":          (well, 1, 1, 60),
    "watchtower":    (watchtower, 1, 1, 130),
    "oak":           (oak, 1, 1, 70),
    "pine":          (pine, 1, 1, 80),
    "rock":          (rock, 1, 1, 25),
    "bush":          (bush, 1, 1, 25),
    "road":          (road, 1, 1, 8),
}


# ---------------------------------------------------------------- economy buildings (storage & crafting update)
def manor(gx=0, gy=0):
    """Jarl's Longhouse: slow but rich. Stone hall, timber upper floor, rune-seamed steel roof."""
    s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
    bx, by, bw, bd = gx + 0.12, gy + 0.2, 1.76, 1.5
    s += wall_box(bx, by, bw, bd, 22, "stone", C["slate_st"], seed=111, top=False)
    s += wall_box(bx, by, bw, bd, 20, "wood", C["dtimber"], z=22, top=False, seed=112)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.7, 0.36, 18)
    for u in (0.2, 1.25):
        s += arched_window(L, u, 6, 0.28, 11)
    for u in (0.3, 0.95):
        s += arched_window(R, u, 6, 0.28, 11)
    s += rune_strip(L, 21, 0.05, 1.71, 5, seed=1)
    L2, R2 = Face(bx, by, bw, bd, 22, "L"), Face(bx, by, bw, bd, 22, "R")
    for k, u in enumerate((0.25, 0.8, 1.35)):
        x, y = L2.at(u + 0.08, 11)
        s += round_shield(x, y, 6, [C["banner_b"], C["bronze"], C["banner_r"]][k])
    s += arched_window(R2, 0.6, 4, 0.28, 10, rune=True)
    s += chimney(bx + 1.4, by + 0.25, 48, 14)
    s += roof_gable(bx, by, bw, bd, 42, 26, C["steel"], "steel", seed=113)
    x, y = P(bx + bw, by + bd, 22)
    s += rune_banner(x + 4, y, C["banner_b"], 30, 0.9)
    return s


def veg_garden(gx=0, gy=0):
    s = poly([P(gx + 0.08, gy + 0.08), P(gx + 1.92, gy + 0.08), P(gx + 1.92, gy + 1.92), P(gx + 0.08, gy + 1.92)], C["dirt"], OUT, 1.6)
    rnd = random.Random(121)
    for i in range(5):
        t = 0.3 + i * 0.35
        s += line(P(gx + 0.2, gy + t), P(gx + 1.8, gy + t), C["dirt_dk"], 4, 0.75)
    for i in range(5):
        t = 0.3 + i * 0.35
        for k in range(5):
            u = 0.3 + k * 0.35
            x, y = P(gx + u, gy + t)
            if (i + k) % 2:
                s += (f'<circle cx="{x:.1f}" cy="{y - 5:.1f}" r="6.5" fill="#5DBB3A" stroke="{OUT}" stroke-width="1.3"/>'
                      f'<circle cx="{x - 1.5:.1f}" cy="{y - 6.5:.1f}" r="3.4" fill="#9BE07A"/>')
            else:
                s += (f'<path d="M{x:.1f},{y:.1f} l-3,-9 M{x:.1f},{y:.1f} l0,-11 M{x:.1f},{y:.1f} l3,-9" stroke="#3E9B1F" stroke-width="2.4" stroke-linecap="round"/>'
                      f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="3" ry="2" fill="#FF8A2B" stroke="{OUT}" stroke-width="1"/>')
    # scarecrow
    x, y = P(gx + 1.65, gy + 0.35)
    s += line((x, y), (x, y - 30), OUT, 3.6) + line((x, y), (x, y - 30), C["wood"], 1.8)
    s += line((x - 10, y - 20), (x + 10, y - 20), OUT, 3.4) + line((x - 10, y - 20), (x + 10, y - 20), C["wood"], 1.6)
    s += f'<circle cx="{x:.1f}" cy="{y - 32:.1f}" r="5.5" fill="{C["thatch"]}" stroke="{OUT}" stroke-width="1.4"/>'
    s += poly([(x - 8, y - 36), (x + 8, y - 36), (x, y - 44)], C["roof_red"], OUT, 1.2)
    s += poly([(x - 6, y - 24), (x + 6, y - 24), (x + 5, y - 12), (x - 5, y - 12)], C["banner_b"], OUT, 1.2)
    return s


def orchard(gx=0, gy=0):
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], shade(C["grass"], -0.08), OUT, 1.4)
    for (u, v) in ((0.15, 0.15), (1.0, 0.2), (0.2, 1.0), (1.0, 1.0)):
        x, y = P(gx + u + 0.4, gy + v + 0.4)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="13" ry="6" fill="#1E3A12" opacity="0.22"/>'
        s += path(f"M{x - 3:.1f},{y:.1f} L{x - 2:.1f},{y - 16:.1f} L{x + 2:.1f},{y - 16:.1f} L{x + 3:.1f},{y:.1f} Z", grad(C["timber"], "cyl"), OUT, 1.5)
        for bx, by, r in ((-7, -20, 9), (7, -21, 9), (0, -28, 10)):
            s += f'<circle cx="{x + bx:.1f}" cy="{y + by:.1f}" r="{r + 1.5}" fill="{OUT}"/>'
        for bx, by, r in ((-7, -20, 9), (7, -21, 9), (0, -28, 10)):
            s += f'<circle cx="{x + bx:.1f}" cy="{y + by:.1f}" r="{r}" fill="{C["leaf"]}"/>'
        s += f'<circle cx="{x - 3:.1f}" cy="{y - 31:.1f}" r="3.5" fill="{C["grass_lt"]}"/>'
        for ax, ay in ((-8, -18), (5, -24), (9, -17), (-2, -27)):
            s += f'<circle cx="{x + ax:.1f}" cy="{y + ay:.1f}" r="2.6" fill="#E8463A" stroke="{OUT}" stroke-width="0.8"/>'
    # basket of apples
    x, y = P(gx + 1.7, gy + 1.75)
    s += path(f"M{x - 9:.1f},{y - 6:.1f} L{x + 9:.1f},{y - 6:.1f} L{x + 7:.1f},{y + 3:.1f} L{x - 7:.1f},{y + 3:.1f} Z", C["wood_lt"], OUT, 1.6)
    for ax in (-5, 0, 5):
        s += f'<circle cx="{x + ax:.1f}" cy="{y - 8:.1f}" r="3.2" fill="#E8463A" stroke="{OUT}" stroke-width="0.9"/>'
    return s


def bakery(gx=0, gy=0):
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.2, gy + 0.3, 1.45, 1.35, 24
    s += wall_box(bx, by, bw, bd, bh, "wood", "#8A5A3A", top=False, seed=131)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(L, 0.95, 0.32, 17)
    s += arched_window(L, 0.25, 7, 0.34, 11)
    s += arched_window(R, 0.45, 7, 0.34, 11)
    s += roof_gable(bx, by, bw, bd, bh, 22, C["turf"], "turf", seed=132)
    # big round brick oven on the side
    s += cylinder(gx + 1.72, gy + 1.0, 0.26, 16, C["rust"] if "rust" in C else "#C76B3C", mat="stone", seed=133)
    x, y = P(gx + 1.72, gy + 1.0, 16)
    s += f'<ellipse cx="{x:.1f}" cy="{y - 6:.1f}" rx="13" ry="10" fill="#C76B3C" stroke="{OUT}" stroke-width="1.8"/>'
    x2, y2 = P(gx + 1.95, gy + 1.0, 6)
    s += f'<path d="M{x2 - 6:.1f},{y2:.1f} q6,-10 12,0 z" fill="#3A1A0A" stroke="{OUT}" stroke-width="1.4"/><circle cx="{x2:.1f}" cy="{y2 - 2:.1f}" r="3" fill="#FFB347" class="flicker"/>'
    s += chimney(gx + 1.62, gy + 0.9, 26, 14)
    # hanging bread sign
    sx, sy = L.at(0.12, 22)
    s += line((sx, sy), (sx - 12, sy + 6), OUT, 2.6)
    s += (f'<g class="flag" style="transform-origin:{sx - 12:.1f}px {sy + 6:.1f}px"><line x1="{sx - 12:.1f}" y1="{sy + 6:.1f}" x2="{sx - 12:.1f}" y2="{sy + 10:.1f}" stroke="{OUT}" stroke-width="1.4"/>'
          f'<rect x="{sx - 22:.1f}" y="{sy + 10:.1f}" width="20" height="13" rx="3" fill="{C["wood_lt"]}" stroke="{OUT}" stroke-width="1.6"/>'
          f'<ellipse cx="{sx - 12:.1f}" cy="{sy + 16.5:.1f}" rx="6.5" ry="4" fill="#D9963F" stroke="{OUT}" stroke-width="1.2"/></g>')
    return s


def order_board(gx=0, gy=0):
    x, y = P(gx + 0.5, gy + 0.5)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="16" ry="6" fill="#1E3A12" opacity="0.22"/>'
    for dx in (-12, 12):
        s += line((x + dx, y), (x + dx, y - 34), OUT, 5) + line((x + dx, y), (x + dx, y - 34), C["wood"], 3)
    s += f'<rect x="{x - 17:.1f}" y="{y - 40:.1f}" width="34" height="24" rx="3" fill="{C["wood_lt"]}" stroke="{OUT}" stroke-width="2"/>'
    s += poly([(x - 21, y - 40), (x, y - 50), (x + 21, y - 40)], grad(C["shingle"], "roofl"), OUT, 1.8)
    s += dragon_horns((x, y - 50), 1.0, 0.7) + dragon_horns((x, y - 50), -1.0, 0.7)
    for px, py, rot in ((-12, -37, -6), (1, -37, 4)):
        s += f'<rect x="{x + px:.1f}" y="{y + py:.1f}" width="11" height="14" fill="#FFF8E6" stroke="{OUT}" stroke-width="1" transform="rotate({rot} {x + px + 5:.1f} {y + py + 7:.1f})"/>'
    s += f'<circle cx="{x - 6.5:.1f}" cy="{y - 26:.1f}" r="2.6" fill="{C["banner_r"]}"/><circle cx="{x + 6.5:.1f}" cy="{y - 26:.1f}" r="2.6" fill="{C["banner_r"]}"/>'
    s += f'<circle cx="{x + 18:.1f}" cy="{y - 40:.1f}" r="6" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="glowpulse"/>'
    s += f'<text x="{x + 18:.1f}" y="{y - 36.5:.1f}" text-anchor="middle" font-size="10" font-weight="900" fill="{OUT}">!</text>'
    return s


CATALOG.update({
    "manor":       (manor, 2, 2, 100),
    "veg_garden":  (veg_garden, 2, 2, 55),
    "orchard":     (orchard, 2, 2, 50),
    "bakery":      (bakery, 2, 2, 80),
    "order_board": (order_board, 1, 1, 60),
})


# ---------------------------------------------------------------- rune-tech props
def runestone(gx=0, gy=0, seed=4):
    x, y = P(gx + 0.5, gy + 0.5)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="13" ry="5" fill="#1E3A12" opacity="0.25"/>'
    d = f"M{x - 9:.1f},{y:.1f} L{x - 10:.1f},{y - 26:.1f} Q{x - 6:.1f},{y - 40:.1f} {x + 2:.1f},{y - 40:.1f} Q{x + 10:.1f},{y - 36:.1f} {x + 9:.1f},{y - 24:.1f} L{x + 8:.1f},{y:.1f} Z"
    s += path(d, grad(C["slate_st"], "left"), OUT, 1.8)
    s += path(f"M{x + 2:.1f},{y - 40:.1f} Q{x + 10:.1f},{y - 36:.1f} {x + 9:.1f},{y - 24:.1f} L{x + 8:.1f},{y:.1f} L{x + 3:.1f},{y:.1f} Z", "#000", None, 0, 'opacity=".18"')
    for k, yy in enumerate((-31, -21, -11)):
        s += rune_glyph(x - 1, y + yy, seed + k, 0.85)
    s += f'<path d="M{x - 7:.1f},{y - 33:.1f} Q{x - 3:.1f},{y - 38:.1f} {x + 1:.1f},{y - 38:.1f}" stroke="#fff" stroke-width="1.6" fill="none" opacity=".5"/>'
    return s


def pylon(gx=0, gy=0, color=None):
    """Aether pylon: carved stone plinth with a hovering crystal."""
    s = ground_shadow(gx + 0.25, gy + 0.25, 0.5, 0.5)
    s += wall_box(gx + 0.3, gy + 0.3, 0.4, 0.4, 14, "stone", C["slate_st"], seed=141)
    s += rune_strip(Face(gx + 0.3, gy + 0.3, 0.4, 0.4, 0, "L"), 8, 0.04, 0.36, 1, seed=6)
    x, y = P(gx + 0.5, gy + 0.5, 32)
    s += f'<g class="hover">{crystal(x, y, 0.75, color)}</g>'
    return s


def sky_ship(x, y, s_=1.0):
    """A Viking longship sailing the sky on an aether crystal keel (scene prop, screen coordinates)."""
    g = f'<g transform="translate({x:.1f},{y:.1f}) scale({s_})">'
    g += '<ellipse cx="0" cy="58" rx="70" ry="10" fill="#4FF3FF" opacity=".18" class="rglow"/>'
    # mast + sail
    g += f'<path d="M0,-6 V-98" stroke="{OUT}" stroke-width="6"/><path d="M0,-6 V-98" stroke="{C["dtimber"]}" stroke-width="3"/>'
    g += f'<path d="M-44,-88 H44 Q50,-50 40,-18 H-40 Q-50,-50 -44,-88 Z" fill="#E9E2D0" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M-26,-88 H-10 Q-12,-50 -14,-18 H-30 Q-32,-50 -26,-88 Z M10,-88 H26 Q30,-50 30,-18 H14 Q14,-50 10,-88 Z" fill="{C["banner_r"]}"/>'
    g += f'<path d="M-44,-88 H44 Q50,-50 40,-18 H-40 Q-50,-50 -44,-88 Z" fill="none" stroke="{OUT}" stroke-width="3"/>'
    g += f'<path transform="translate(0,-54) scale(1.4)" d="M0,-8 L2.4,-2.4 L8,0 L2.4,2.4 L0,8 L-2.4,2.4 L-8,0 L-2.4,-2.4 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.2"/>'
    g += f'<path d="M-50,-92 H50" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/><path d="M-50,-92 H50" stroke="{C["wood"]}" stroke-width="3" stroke-linecap="round"/>'
    # hull with dragon prow and tail
    hull = "M-96,-4 Q-60,36 0,38 Q60,36 96,-4 L90,-6 Q60,10 0,12 Q-60,10 -90,-6 Z"
    g += f'<path d="{hull}" fill="{grad(C["dtimber"], "left")}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M-90,6 Q-50,28 0,30 Q50,28 90,6" fill="none" stroke="{OUT}" stroke-width="1.4" opacity=".5"/>'
    g += f'<path d="M-80,10 Q-45,24 0,25 Q45,24 80,10" fill="none" stroke="#4FF3FF" stroke-width="2" class="rglow"/>'
    g += (f'<path d="M90,-6 Q104,-20 104,-44 Q104,-62 118,-64 Q130,-62 128,-52 L118,-50 Q112,-40 114,-24 Q112,-8 96,-4 Z" '
          f'fill="{grad(C["dtimber"], "left")}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>')
    g += f'<circle cx="120" cy="-58" r="2.6" fill="#4FF3FF" class="rglow"/><path d="M118,-64 L114,-74 L122,-66" fill="{C["bronze"]}" stroke="{OUT}" stroke-width="1.6"/>'
    g += (f'<path d="M-90,-6 Q-104,-16 -106,-36 Q-108,-50 -98,-56 Q-96,-44 -94,-34 Q-92,-18 -82,-8 Z" '
          f'fill="{grad(C["dtimber"], "left")}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>')
    for k in range(7):
        sx = -66 + k * 22
        g += round_shield(sx, 6, 8, [C["banner_r"], C["banner_b"], C["bronze"], "#E9E2D0"][k % 4])
    # aether keel crystal
    g += crystal(0, 50, 0.9)
    return g + "</g>"


CATALOG.update({
    "runestone": (runestone, 1, 1, 50),
    "pylon":     (pylon, 1, 1, 70),
})



def trading_stall(gx=0, gy=0):
    """Trading Stall: a timber market booth with a striped awning, crates of goods and a rune-lit coin sign."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd = gx + 0.25, gy + 0.35, 1.5, 1.1
    # back wall + counter
    s += wall_box(bx, by, bw, 0.25, 26, "wood", C["dtimber"], top=True, seed=151)
    s += wall_box(bx, by + 0.55, bw, 0.5, 11, "wood", "#8A5A3A", top=True, seed=152)
    L = Face(bx, by + 0.55, bw, 0.5, 0, "L")
    for k, u in enumerate((0.3, 0.75, 1.2)):
        x, y = L.at(u, 6)
        s += round_shield(x, y, 4, [C["banner_r"], C["banner_b"], C["bronze"]][k])
    # goods on the counter
    for (u, v, col) in ((0.3, 0.75, "#F2C14E"), (0.75, 0.8, "#E8463A"), (1.2, 0.75, "#7CC24A")):
        x, y = P(bx + u, by + v, 11)
        s += f'<ellipse cx="{x:.1f}" cy="{y - 3:.1f}" rx="8" ry="4.5" fill="{col}" stroke="{OUT}" stroke-width="1.4"/>'
        s += f'<ellipse cx="{x - 2:.1f}" cy="{y - 5:.1f}" rx="3" ry="1.5" fill="#fff" opacity=".5"/>'
    # posts
    for (u, v) in ((0, 1.05), (bw, 1.05), (bw, 0)):
        a, b2 = P(bx + u, by + v, 0), P(bx + u, by + v, 34)
        s += line(a, b2, OUT, 5) + line(a, b2, C["dtimber"], 3)
    # striped awning (slopes down toward the front)
    back_l, back_r = P(bx - 0.05, by - 0.05, 40), P(bx + bw + 0.05, by - 0.05, 40)
    front_r, front_l = P(bx + bw + 0.1, by + 1.25, 30), P(bx - 0.1, by + 1.25, 30)
    n = 6
    for k in range(n):
        t0, t1 = k / n, (k + 1) / n
        lerp = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        q = [lerp(back_l, back_r, t0), lerp(back_l, back_r, t1), lerp(front_l, front_r, t1), lerp(front_l, front_r, t0)]
        s += poly(q, "#E8463A" if k % 2 == 0 else "#F7F1E3", None, 0)
    s += poly([back_l, back_r, front_r, front_l], "none", OUT, 2.2)
    # scalloped front edge
    d = f"M{front_l[0]:.1f},{front_l[1]:.1f}"
    for k in range(1, 7):
        x = front_l[0] + (front_r[0] - front_l[0]) * k / 6
        y = front_l[1] + (front_r[1] - front_l[1]) * k / 6
        px, py = front_l[0] + (front_r[0] - front_l[0]) * (k - 0.5) / 6, front_l[1] + (front_r[1] - front_l[1]) * (k - 0.5) / 6
        d += f" Q{px:.1f},{py + 9:.1f} {x:.1f},{y:.1f}"
    s += path(d, "#E8463A", OUT, 2)
    # crates and a sack beside the booth
    for (cx, cy, cz) in ((gx + 1.75, gy + 1.5, 0), (gx + 1.75, gy + 1.5, 10)):
        s += wall_box(cx - 0.2, cy - 0.2, 0.38, 0.38, 10, "wood", C["wood_lt"], z=cz, seed=153)
    x, y = P(gx + 0.15, gy + 1.7, 0)
    s += path(f"M{x - 7:.1f},{y:.1f} Q{x - 9:.1f},{y - 14:.1f} {x:.1f},{y - 16:.1f} Q{x + 9:.1f},{y - 14:.1f} {x + 7:.1f},{y:.1f} Z", "#E2C590", OUT, 1.6)
    # hanging coin sign with a rune glow
    x, y = P(bx + bw, by + 1.05, 34)
    s += line((x, y), (x + 14, y - 6), OUT, 3) + line((x + 12, y - 5), (x + 12, y + 6), OUT, 1.4)
    s += f'<circle cx="{x + 12:.1f}" cy="{y + 13:.1f}" r="8" fill="{C["gold"]}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<circle cx="{x + 12:.1f}" cy="{y + 13:.1f}" r="4" fill="none" stroke="{C["rune"]}" stroke-width="1.6" class="rglow"/>'
    return s


CATALOG.update({"trading_stall": (trading_stall, 2, 2, 90)})


# ---------- Era 1 research buildings ----------
def nova_apiary(gx=0, gy=0):
    """Meadow Apiary: rune-lit hive towers on a flower meadow. Makes Meadow Honey."""
    s = poly([P(gx + 0.08, gy + 0.08), P(gx + 1.92, gy + 0.08), P(gx + 1.92, gy + 1.92), P(gx + 0.08, gy + 1.92)], shade(C["grass"], -0.05), OUT, 1.4)
    rnd = random.Random(171)
    for _ in range(22):
        x, y = P(gx + rnd.uniform(0.2, 1.8), gy + rnd.uniform(0.2, 1.8))
        col = rnd.choice(["#FF8AD8", "#FFE066", "#FFFFFF", "#9D7BFF"])
        s += f'<circle cx="{x:.1f}" cy="{y - 2:.1f}" r="2.6" fill="{col}" stroke="{OUT}" stroke-width="0.7"/>'
    for (u, v, h) in ((0.35, 0.35, 3), (1.15, 0.4, 2), (0.45, 1.15, 2), (1.2, 1.2, 3)):
        bx, by = gx + u, gy + v
        for k in range(h):
            col = ["#F2C14E", "#E8A93A", "#F7D774"][k % 3]
            s += wall_box(bx, by, 0.42, 0.42, 9, "plain", col, z=k * 9, seed=172 + k)
            Lf = Face(bx, by, 0.42, 0.42, k * 9, "L")
            x1, y1 = Lf.at(0.04, 4.5); x2, y2 = Lf.at(0.38, 4.5)
            s += line((x1, y1), (x2, y2), C["rune"], 1.6, 1, 'class="rglow"')
        x, y = P(bx + 0.21, by + 0.21, h * 9)
        s += poly([(x - 16, y), (x, y - 10), (x + 16, y), (x, y + 8)], grad(C["shingle"], "roofl"), OUT, 1.4)
        s += f'<circle cx="{x:.1f}" cy="{y - 3:.1f}" r="2.4" fill="{C["rune"]}" class="rglow"/>'
    for (u, v) in ((0.9, 0.8), (0.7, 1.5), (1.5, 0.9)):
        x, y = P(gx + u, gy + v, 34)
        s += (f'<g class="bob"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.4" ry="2.6" fill="#FFD23F" stroke="{OUT}" stroke-width="1"/>'
              f'<ellipse cx="{x - 1:.1f}" cy="{y - 3:.1f}" rx="2.4" ry="1.6" fill="#BFFBFF" opacity=".9"/></g>')
    return s


def volt_sheep_pen(gx=0, gy=0):
    """Fjord Sheep Pen: fluffy fjord sheep behind a rune-post fence. Makes Fjord Wool."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], shade(C["grass"], 0.04), OUT, 1.4)
    # small shelter at the back
    s += wall_box(gx + 0.2, gy + 0.2, 0.7, 0.55, 16, "wood", C["dtimber"], top=False, seed=181)
    s += roof_gable(gx + 0.2, gy + 0.2, 0.7, 0.55, 16, 12, C["turf"], "turf", seed=182)
    # trough
    x, y = P(gx + 1.45, gy + 0.45)
    s += f'<path d="M{x - 12:.1f},{y - 6:.1f} h24 l-3,6 h-18 z" fill="{C["wood"]}" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 10:.1f},{y - 5:.1f} h20" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>'
    for (u, v, f) in ((0.75, 1.15, 1), (1.35, 1.0, -1), (1.1, 1.55, 1)):
        x, y = P(gx + u, gy + v)
        s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="11" ry="4" fill="#1E3A12" opacity=".22"/>'
        for lx in (-5, -1, 3, 6):
            s += line((x + lx * f, y - 4), (x + lx * f, y + 1), OUT, 2.2)
        for bx, by, r in ((-5, -9, 6), (1, -11, 6.5), (6, -8, 5.5), (0, -6, 6)):
            s += f'<circle cx="{x + bx * f:.1f}" cy="{y + by:.1f}" r="{r + 1.3}" fill="{OUT}"/>'
        for bx, by, r in ((-5, -9, 6), (1, -11, 6.5), (6, -8, 5.5), (0, -6, 6)):
            s += f'<circle cx="{x + bx * f:.1f}" cy="{y + by:.1f}" r="{r}" fill="#F4F7FF"/>'
        hx = x + 11 * f
        s += f'<ellipse cx="{hx:.1f}" cy="{y - 9:.1f}" rx="4.2" ry="3.6" fill="#3A3346" stroke="{OUT}" stroke-width="1.2"/>'
        s += f'<path d="M{x - 3 * f:.1f},{y - 17:.1f} l3,-4 l1,3 l3,-4" fill="none" stroke="{C["rune"]}" stroke-width="1.6" class="rglow"/>'
    # rune-post fence along the two front edges
    pts = [(1.94, v) for v in (0.1, 0.55, 1.0, 1.45, 1.92)] + [(u, 1.94) for u in (1.45, 1.0, 0.55, 0.1)]
    prev = None
    for (u, v) in pts:
        x, y = P(gx + u, gy + v)
        if prev:
            s += line(prev, (x, y - 7), OUT, 3) + line(prev, (x, y - 7), C["wood_lt"], 1.6)
        s += line((x, y), (x, y - 11), OUT, 4) + line((x, y), (x, y - 11), C["wood"], 2.2)
        s += f'<circle cx="{x:.1f}" cy="{y - 12:.1f}" r="1.8" fill="{C["rune"]}" class="rglow"/>'
        prev = (x, y - 7)
    return s


def thread_loom(gx=0, gy=0):
    """Rune Loom: an open-front weaving hall with a big loom of glowing threads. Spins Static Wool into Wool Yarn (glowthread."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.25, gy + 0.25, 1.4, 1.3, 26
    s += wall_box(bx, by, bw, bd, bh, "wood", "#7A5236", top=False, seed=191)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += arched_window(L, 0.2, 8, 0.3, 11, rune=True)
    s += door(R, 0.9, 0.3, 17)
    s += rune_strip(R, 23, 0.05, 1.25, 4, seed=3)
    s += roof_gable(bx, by, bw, bd, bh, 22, C["shingle"], "shingle", seed=192)
    # the loom on the left side, in the open
    x0, y0 = L.at(0.62, 0)
    x0 -= 4; y0 += 2     # stands on its own tiles
    s += f'<rect x="{x0 - 18:.1f}" y="{y0 - 30:.1f}" width="36" height="30" fill="none" stroke="{OUT}" stroke-width="5"/>'
    s += f'<rect x="{x0 - 18:.1f}" y="{y0 - 30:.1f}" width="36" height="30" fill="none" stroke="{C["wood"]}" stroke-width="2.6"/>'
    for k in range(7):
        xx = x0 - 14 + k * 4.6
        col = [C["rune"], C["aether"], "#FF8AD8"][k % 3]
        s += f'<line x1="{xx:.1f}" y1="{y0 - 28:.1f}" x2="{xx:.1f}" y2="{y0 - 2:.1f}" stroke="{col}" stroke-width="1.6" class="rglow"/>'
    s += f'<rect x="{x0 - 16:.1f}" y="{y0 - 16:.1f}" width="32" height="5" rx="2" fill="{C["wood_lt"]}" stroke="{OUT}" stroke-width="1.2"/>'
    # yarn balls
    for dx, col in ((-6, C["rune"]), (0, C["aether"])):
        s += f'<circle cx="{x0 + dx:.1f}" cy="{y0 - 14:.1f}" r="5" fill="{col}" stroke="{OUT}" stroke-width="1.4"/><path d="M{x0 + dx - 3:.1f},{y0 - 16:.1f} q3,3 6,0" stroke="#fff" stroke-width="1" fill="none"/>'
    return s


CATALOG.update({"apiary": (nova_apiary, 2, 2, 60), "sheep_pen": (volt_sheep_pen, 2, 2, 50), "loom": (thread_loom, 2, 2, 85)})


# ---------- Era 2 (Turf Village) research buildings ----------
def glowcap_grove(gx=0, gy=0):
    """Glowcap Grove: a mossy patch of giant glowing mushrooms under a turf arch. Grows Glowcaps."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], "#4E7A3A", OUT, 1.4)
    rnd = random.Random(201)
    for _ in range(26):
        x, y = P(gx + rnd.uniform(0.15, 1.85), gy + rnd.uniform(0.15, 1.85))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(4, 9):.1f}" ry="{rnd.uniform(2, 4):.1f}" fill="{rnd.choice(["#3E6A2E", "#5E9A44", "#6FAE4E"])}"/>'
    # mossy log at the back
    x1, y1 = P(gx + 0.3, gy + 0.35); x2, y2 = P(gx + 1.5, gy + 0.3)
    s += line((x1, y1 - 6), (x2, y2 - 6), OUT, 15) + line((x1, y1 - 6), (x2, y2 - 6), "#7A5236", 11) + line((x1, y1 - 9), (x2, y2 - 9), "#6FAE4E", 4)
    s += f'<ellipse cx="{x2:.1f}" cy="{y2 - 6:.1f}" rx="5" ry="6" fill="#C9A06A" stroke="{OUT}" stroke-width="1.6"/>'
    shrooms = [(0.55, 0.9, 26, 15, "#4FF3FF"), (1.25, 0.85, 34, 19, "#9D7BFF"), (0.9, 1.4, 22, 13, "#4FF3FF"), (1.5, 1.45, 18, 11, "#FF8AD8"), (0.45, 1.55, 14, 9, "#9D7BFF")]
    for (u, v, h, r, col) in sorted(shrooms, key=lambda t: t[0] + t[1]):
        x, y = P(gx + u, gy + v)
        s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="{r * 0.6:.1f}" ry="{r * 0.25:.1f}" fill="#1E3A12" opacity=".3"/>'
        s += f'<path d="M{x - r * 0.18:.1f},{y:.1f} Q{x - r * 0.25:.1f},{y - h * 0.6:.1f} {x - r * 0.12:.1f},{y - h:.1f} H{x + r * 0.12:.1f} Q{x + r * 0.25:.1f},{y - h * 0.6:.1f} {x + r * 0.18:.1f},{y:.1f} Z" fill="#EFE6D2" stroke="{OUT}" stroke-width="1.6"/>'
        s += f'<path d="M{x - r:.1f},{y - h + 2:.1f} Q{x:.1f},{y - h - r * 1.25:.1f} {x + r:.1f},{y - h + 2:.1f} Q{x:.1f},{y - h + r * 0.35:.1f} {x - r:.1f},{y - h + 2:.1f} Z" fill="{col}" stroke="{OUT}" stroke-width="1.8" class="rglow"/>'
        for k in range(3):
            s += f'<circle cx="{x + (k - 1) * r * 0.45:.1f}" cy="{y - h - r * 0.35 + abs(k - 1) * 3:.1f}" r="{max(1.6, r * 0.12):.1f}" fill="#FFFFFF" opacity=".85"/>'
    return s


def rootbrew_still(gx=0, gy=0):
    """Rootbrew Still: a turf-roofed brewhouse with a copper still and glowing coils. Brews Rootbrew."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.15, gy + 0.2, 1.1, 1.4, 28
    s += wall_box(bx, by, bw, bd, bh, "stone", C["slate_st"], top=False, seed=211)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(R, 0.55, 0.32, 18)
    s += arched_window(L, 0.5, 9, 0.28, 10, rune=True)
    s += roof_gable(bx, by, bw, bd, bh, 20, C["turf"], "turf", seed=212)
    # copper still in the yard
    x, y = P(gx + 1.55, gy + 1.05)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="15" ry="6" fill="#1E3A12" opacity=".3"/>'
    s += f'<path d="M{x - 13:.1f},{y - 2:.1f} V{y - 22:.1f} Q{x - 13:.1f},{y - 36:.1f} {x:.1f},{y - 36:.1f} Q{x + 13:.1f},{y - 36:.1f} {x + 13:.1f},{y - 22:.1f} V{y - 2:.1f} Q{x:.1f},{y + 4:.1f} {x - 13:.1f},{y - 2:.1f} Z" fill="#D9834A" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 9:.1f},{y - 30:.1f} Q{x - 4:.1f},{y - 34:.1f} {x + 2:.1f},{y - 33:.1f}" stroke="#FFC79A" stroke-width="2.4" fill="none"/>'
    s += f'<path d="M{x - 13:.1f},{y - 14:.1f} H{x + 13:.1f}" stroke="{C["rune"]}" stroke-width="2.2" class="rglow"/>'
    s += f'<path d="M{x:.1f},{y - 36:.1f} V{y - 44:.1f} Q{x:.1f},{y - 50:.1f} {x - 8:.1f},{y - 50:.1f} H{x - 30:.1f} V{y - 30:.1f}" stroke="{OUT}" stroke-width="5" fill="none"/>'
    s += f'<path d="M{x:.1f},{y - 36:.1f} V{y - 44:.1f} Q{x:.1f},{y - 50:.1f} {x - 8:.1f},{y - 50:.1f} H{x - 30:.1f} V{y - 30:.1f}" stroke="#E8A06A" stroke-width="2.6" fill="none"/>'
    for k in range(3):
        s += f'<ellipse cx="{x - 30:.1f}" cy="{y - 26 + k * 6:.1f}" rx="6" ry="2.4" fill="none" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>'
    # barrels
    for (u, v) in ((1.25, 1.65), (1.55, 1.6)):
        bx2, by2 = P(gx + u, gy + v)
        s += f'<rect x="{bx2 - 6:.1f}" y="{by2 - 13:.1f}" width="12" height="13" rx="3" fill="#8A5A3A" stroke="{OUT}" stroke-width="1.4"/><ellipse cx="{bx2:.1f}" cy="{by2 - 13:.1f}" rx="6" ry="2.4" fill="#B97A45" stroke="{OUT}" stroke-width="1.2"/><path d="M{bx2 - 6:.1f},{by2 - 7:.1f} h12" stroke="{C["rune"]}" stroke-width="1.4"/>'
    return s


def weavers_hall(gx=0, gy=0):
    """Weaver's Hall: a long turf hall with aether-cloth banners drying on rune poles. Weaves Aether Cloth and Rune Cloaks."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.85, 1.85)
    bx, by, bw, bd, bh = gx + 0.2, gy + 0.15, 1.6, 1.05, 26
    s += wall_box(bx, by, bw, bd, bh, "wood", "#6E4A30", top=False, seed=221)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += arched_window(L, 0.25, 8, 0.2, 11, rune=True) + arched_window(L, 0.7, 8, 0.2, 11, rune=True)
    s += door(R, 0.5, 0.35, 18)
    s += rune_strip(L, 22, 0.05, 0.95, 6, seed=7)
    s += roof_gable(bx, by, bw, bd, bh, 22, C["turf"], "turf", seed=222)
    # drying line with aether cloth in front
    p1 = P(gx + 0.25, gy + 1.65); p2 = P(gx + 1.75, gy + 1.65)
    for (x, y) in (p1, p2):
        s += line((x, y), (x, y - 34), OUT, 5) + line((x, y), (x, y - 34), C["wood"], 2.6)
        s += f'<circle cx="{x:.1f}" cy="{y - 36:.1f}" r="3" fill="{C["rune"]}" class="rglow"/>'
    s += line((p1[0], p1[1] - 32), (p2[0], p2[1] - 32), OUT, 1.6)
    cols = ["#4FF3FF", "#9D7BFF", "#5C8CFF", "#FF8AD8"]
    for k in range(4):
        t = (k + 0.6) / 4.4
        x = p1[0] + (p2[0] - p1[0]) * t; y = p1[1] - 32 + (p2[1] - p1[1]) * t
        s += f'<path d="M{x - 9:.1f},{y + 1:.1f} h18 l-1,16 q-8,4 -16,0 Z" fill="{cols[k]}" stroke="{OUT}" stroke-width="1.5" opacity=".95"/><path d="M{x - 5:.1f},{y + 7:.1f} h10" stroke="#FFFFFF" stroke-width="1.2" opacity=".8"/>'
    return s


CATALOG.update({"glowcap_grove": (glowcap_grove, 2, 2, 50), "rootbrew_still": (rootbrew_still, 2, 2, 80), "weavers_hall": (weavers_hall, 2, 2, 80)})


# ---------- Era 3 (Longhouse Age) research buildings: metalwork ----------
def ore_drill(gx=0, gy=0):
    """Starore Drill: a rune-powered drill rig on a rocky outcrop, with an ore cart. Digs Starore."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], "#8E8A7E", OUT, 1.4)
    rnd = random.Random(301)
    for _ in range(18):
        x, y = P(gx + rnd.uniform(0.15, 1.85), gy + rnd.uniform(0.15, 1.85))
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(3, 8):.1f}" ry="{rnd.uniform(2, 3.5):.1f}" fill="{rnd.choice(["#7A766C", "#A39E90", "#6FAE4E"])}"/>'
    # rocky mound with crystals
    x, y = P(gx + 0.6, gy + 0.6)
    s += f'<path d="M{x - 34:.1f},{y + 6:.1f} Q{x - 30:.1f},{y - 18:.1f} {x - 8:.1f},{y - 22:.1f} Q{x + 14:.1f},{y - 26:.1f} {x + 30:.1f},{y - 6:.1f} Q{x + 34:.1f},{y + 6:.1f} {x + 20:.1f},{y + 10:.1f} H{x - 26:.1f} Z" fill="#9A958A" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x - 20:.1f},{y - 8:.1f} Q{x - 6:.1f},{y - 16:.1f} {x + 10:.1f},{y - 12:.1f}" stroke="#C4BFB2" stroke-width="3" fill="none"/>'
    for (dx, dy, h, col) in ((-14, -14, 14, "#4FF3FF"), (-6, -18, 18, "#9D7BFF"), (14, -10, 12, "#4FF3FF")):
        s += f'<path d="M{x + dx - 4:.1f},{y + dy:.1f} L{x + dx:.1f},{y + dy - h:.1f} L{x + dx + 4:.1f},{y + dy:.1f} Z" fill="{col}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    # drill tower (A-frame)
    bx, by = P(gx + 1.25, gy + 1.1)
    s += f'<path d="M{bx - 18:.1f},{by + 4:.1f} L{bx:.1f},{by - 62:.1f} L{bx + 18:.1f},{by + 4:.1f}" fill="none" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M{bx - 18:.1f},{by + 4:.1f} L{bx:.1f},{by - 62:.1f} L{bx + 18:.1f},{by + 4:.1f}" fill="none" stroke="{C["wood"]}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<path d="M{bx - 11:.1f},{by - 20:.1f} H{bx + 11:.1f} M{bx - 6:.1f},{by - 40:.1f} H{bx + 6:.1f}" stroke="{OUT}" stroke-width="3.4"/>'
    s += f'<rect x="{bx - 7:.1f}" y="{by - 56:.1f}" width="14" height="44" rx="3" fill="#7F8EA6" stroke="{OUT}" stroke-width="1.8"/>'
    for k in range(4):
        s += f'<path d="M{bx - 7:.1f},{by - 50 + k * 10:.1f} l14,5" stroke="{C["rune"]}" stroke-width="1.8" class="rglow"/>'
    s += f'<path d="M{bx - 5:.1f},{by - 12:.1f} L{bx:.1f},{by + 6:.1f} L{bx + 5:.1f},{by - 12:.1f} Z" fill="#C9D2E8" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<circle cx="{bx:.1f}" cy="{by - 62:.1f}" r="4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    # ore cart
    cx, cy = P(gx + 0.65, gy + 1.55)
    s += f'<path d="M{cx - 14:.1f},{cy - 16:.1f} H{cx + 14:.1f} L{cx + 10:.1f},{cy - 2:.1f} H{cx - 10:.1f} Z" fill="#6E4A30" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<circle cx="{cx - 7:.1f}" cy="{cy:.1f}" r="3.4" fill="#3A3346" stroke="{OUT}" stroke-width="1.2"/><circle cx="{cx + 7:.1f}" cy="{cy:.1f}" r="3.4" fill="#3A3346" stroke="{OUT}" stroke-width="1.2"/>'
    for (dx, col) in ((-7, "#9A958A"), (0, "#4FF3FF"), (7, "#9A958A")):
        s += f'<circle cx="{cx + dx:.1f}" cy="{cy - 17:.1f}" r="4.4" fill="{col}" stroke="{OUT}" stroke-width="1.2"/>'
    return s


def aether_smelter(gx=0, gy=0):
    """Aether Smelter: a stone bloomery with a tall chimney and a glowing molten channel. Smelts Rune Ingots."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.3, gy + 0.25, 1.2, 1.2, 30
    s += wall_box(bx, by, bw, bd, bh, "stone", "#7A7F8C", top=True, seed=311)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    # furnace mouth with molten glow
    x0, y0 = L.at(0.5, 0)
    s += f'<path d="M{x0 - 12:.1f},{y0 - 1:.1f} V{y0 - 14:.1f} Q{x0:.1f},{y0 - 26:.1f} {x0 + 12:.1f},{y0 - 14:.1f} V{y0 + 1:.1f} Z" fill="#2A1A14" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{x0 - 8:.1f},{y0 - 2:.1f} V{y0 - 12:.1f} Q{x0:.1f},{y0 - 20:.1f} {x0 + 8:.1f},{y0 - 12:.1f} V{y0:.1f} Z" fill="#FF8A3D" class="rglow"/>'
    s += f'<path d="M{x0 - 4:.1f},{y0 - 4:.1f} Q{x0:.1f},{y0 - 14:.1f} {x0 + 4:.1f},{y0 - 4:.1f}" fill="#FFE15A"/>'
    s += rune_strip(R, 24, 0.1, 0.9, 4, seed=11)
    # molten channel to an ingot mould
    x1, y1 = P(gx + 0.25, gy + 1.65); x2, y2 = P(gx + 0.9, gy + 1.6)
    s += line((x0, y0 + 2), (x1 + 10, y1 - 2), OUT, 7) + line((x0, y0 + 2), (x1 + 10, y1 - 2), "#FF8A3D", 3.4, 1, 'class="rglow"')
    s += f'<rect x="{x1 - 2:.1f}" y="{y1 - 8:.1f}" width="22" height="10" rx="2" fill="#5A5F6C" stroke="{OUT}" stroke-width="1.6"/><rect x="{x1 + 2:.1f}" y="{y1 - 6:.1f}" width="14" height="5" rx="1" fill="#4FF3FF" class="rglow"/>'
    # chimney
    cx, cy = P(bx + 0.85, by + 0.35, bh)
    s += f'<rect x="{cx - 8:.1f}" y="{cy - 42:.1f}" width="16" height="44" fill="#6A6F7C" stroke="{OUT}" stroke-width="2"/>'
    s += f'<rect x="{cx - 11:.1f}" y="{cy - 48:.1f}" width="22" height="8" rx="2" fill="#8A8F9C" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{cx - 8:.1f},{cy - 20:.1f} h16" stroke="{C["rune"]}" stroke-width="2" class="rglow"/>'
    s += f'<g class="smoke"><circle cx="{cx:.1f}" cy="{cy - 56:.1f}" r="6" fill="#CFD6E4" opacity=".8"/><circle cx="{cx + 6:.1f}" cy="{cy - 66:.1f}" r="8" fill="#CFD6E4" opacity=".6"/></g>'
    # ingot stack
    sx, sy = P(gx + 1.65, gy + 1.45)
    for k, (dx, dy) in enumerate(((-6, 0), (6, 0), (0, -6))):
        s += f'<path d="M{sx + dx - 7:.1f},{sy + dy:.1f} l3,-5 h8 l3,5 Z" fill="#9FE8F0" stroke="{OUT}" stroke-width="1.3"/>'
    return s


def runesmith(gx=0, gy=0):
    """Runesmith: an open smithy under a slate roof, with an anvil and a cyan rune-fire. Forges Rune Tools, Lanterns and Skyforged Blades."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.85, 1.85)
    bx, by, bw, bd, bh = gx + 0.2, gy + 0.2, 1.0, 1.5, 28
    s += wall_box(bx, by, bw, bd, bh, "timber", C["dtimber"], top=False, seed=321)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(R, 0.5, 0.4, 18)
    s += arched_window(L, 0.5, 9, 0.24, 10, rune=True)
    s += roof_gable(bx, by, bw, bd, bh, 18, C["shingle"], "shingle", seed=322)
    # lean-to roof on posts over the forge
    p = [P(gx + 1.2, gy + 0.35, 30), P(gx + 1.85, gy + 0.35, 20), P(gx + 1.85, gy + 1.5, 20), P(gx + 1.2, gy + 1.5, 30)]
    for (u, v) in ((1.82, 0.4), (1.82, 1.45)):
        x, y = P(gx + u, gy + v)
        s += line((x, y), (x, y - 20), OUT, 5) + line((x, y), (x, y - 20), C["wood"], 2.6)
    s += poly(p, grad(C["shingle"], "roofr"), OUT, 1.6)
    # forge with rune fire
    fx, fy = P(gx + 1.45, gy + 0.65)
    s += f'<path d="M{fx - 14:.1f},{fy:.1f} V{fy - 12:.1f} H{fx + 14:.1f} V{fy:.1f} Z" fill="#7A7F8C" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<path d="M{fx - 9:.1f},{fy - 12:.1f} Q{fx - 6:.1f},{fy - 26:.1f} {fx:.1f},{fy - 30:.1f} Q{fx + 2:.1f},{fy - 20:.1f} {fx + 8:.1f},{fy - 24:.1f} Q{fx + 10:.1f},{fy - 16:.1f} {fx + 9:.1f},{fy - 12:.1f} Z" fill="#4FF3FF" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    s += f'<path d="M{fx - 4:.1f},{fy - 12:.1f} Q{fx - 2:.1f},{fy - 20:.1f} {fx + 1:.1f},{fy - 22:.1f} Q{fx + 4:.1f},{fy - 16:.1f} {fx + 4:.1f},{fy - 12:.1f} Z" fill="#E6FDFF"/>'
    # anvil
    ax, ay = P(gx + 1.5, gy + 1.25)
    s += f'<path d="M{ax - 6:.1f},{ay:.1f} h12 l-2,-8 h-8 Z" fill="#3A3F4C" stroke="{OUT}" stroke-width="1.4"/>'
    s += f'<path d="M{ax - 14:.1f},{ay - 8:.1f} h22 q4,0 6,-4 h-30 Z" fill="#5A6070" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{ax + 4:.1f},{ay - 16:.1f} l10,-8" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/><path d="M{ax + 10:.1f},{ay - 26:.1f} h8 v6 h-8 Z" fill="#7F8EA6" stroke="{OUT}" stroke-width="1.4"/>'
    s += f'<circle cx="{ax - 4:.1f}" cy="{ay - 16:.1f}" r="1.6" fill="#FFE15A"/><circle cx="{ax + 1:.1f}" cy="{ay - 20:.1f}" r="1.2" fill="#4FF3FF"/>'
    return s


CATALOG.update({"ore_drill": (ore_drill, 2, 2, 85), "aether_smelter": (aether_smelter, 2, 2, 95), "runesmith": (runesmith, 2, 2, 70)})


# ---------- Era 4 (Rune Market) research buildings: dairy and preserving ----------
def skyox_pasture(gx=0, gy=0):
    """Skyox Pasture: two shaggy sky-oxen with glowing rune horns behind a stone wall. Gives Fjord Milk."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], shade(C["grass"], 0.08), OUT, 1.4)
    rnd = random.Random(401)
    for _ in range(16):
        x, y = P(gx + rnd.uniform(0.15, 1.85), gy + rnd.uniform(0.15, 1.85))
        s += f'<path d="M{x:.1f},{y:.1f} l-2,-5 M{x:.1f},{y:.1f} l2,-5 M{x:.1f},{y:.1f} v-6" stroke="#4E8A34" stroke-width="1.4"/>'
    # hay rack at the back
    hx, hy = P(gx + 0.45, gy + 0.35)
    s += f'<path d="M{hx - 16:.1f},{hy:.1f} V{hy - 14:.1f} H{hx + 16:.1f} V{hy:.1f}" fill="none" stroke="{OUT}" stroke-width="4"/><path d="M{hx - 16:.1f},{hy:.1f} V{hy - 14:.1f} H{hx + 16:.1f} V{hy:.1f}" fill="none" stroke="{C["wood"]}" stroke-width="2"/>'
    s += f'<path d="M{hx - 14:.1f},{hy - 12:.1f} Q{hx:.1f},{hy - 26:.1f} {hx + 14:.1f},{hy - 12:.1f} Z" fill="#E8C35A" stroke="{OUT}" stroke-width="1.4"/>'
    for (u, v, f) in ((0.75, 0.95, 1), (1.3, 1.4, -1)):
        x, y = P(gx + u, gy + v)
        s += f'<ellipse cx="{x:.1f}" cy="{y + 2:.1f}" rx="17" ry="5" fill="#1E3A12" opacity=".25"/>'
        for lx in (-9, -4, 5, 10):
            s += line((x + lx * f, y - 6), (x + lx * f, y + 1), OUT, 3.4)
        s += f'<ellipse cx="{x:.1f}" cy="{y - 13:.1f}" rx="16" ry="10" fill="{OUT}"/><ellipse cx="{x:.1f}" cy="{y - 13:.1f}" rx="14.5" ry="8.6" fill="#8A5A3A"/>'
        s += f'<path d="M{x - 12:.1f},{y - 18:.1f} q4,-4 8,0 q4,-4 8,0 q4,-4 8,0" stroke="#B97A45" stroke-width="2" fill="none"/>'
        s += f'<path d="M{x - 10:.1f},{y - 10:.1f} h20" stroke="{C["rune"]}" stroke-width="1.6" class="rglow"/>'
        hx2 = x + 15 * f
        s += f'<ellipse cx="{hx2:.1f}" cy="{y - 15:.1f}" rx="7" ry="6" fill="#6E4A30" stroke="{OUT}" stroke-width="1.6"/><ellipse cx="{hx2 + 3 * f:.1f}" cy="{y - 12:.1f}" rx="3.4" ry="2.4" fill="#D9A07A"/>'
        s += f'<path d="M{hx2 - 5:.1f},{y - 20:.1f} q-5,-3 -4,-9 M{hx2 + 5:.1f},{y - 20:.1f} q5,-3 4,-9" stroke="{OUT}" stroke-width="3.6" fill="none"/>'
        s += f'<path d="M{hx2 - 5:.1f},{y - 20:.1f} q-5,-3 -4,-9 M{hx2 + 5:.1f},{y - 20:.1f} q5,-3 4,-9" stroke="{C["rune"]}" stroke-width="1.8" fill="none" class="rglow"/>'
    # dry-stone wall along the front edges
    for (a, b) in (((1.94, 0.1), (1.94, 1.94)), ((1.94, 1.94), (0.1, 1.94))):
        x1, y1 = P(gx + a[0], gy + a[1]); x2, y2 = P(gx + b[0], gy + b[1])
        s += line((x1, y1 - 3), (x2, y2 - 3), OUT, 9) + line((x1, y1 - 3), (x2, y2 - 3), "#A3ACBA", 6)
        for k in range(1, 6):
            t = k / 6; s += f'<circle cx="{x1 + (x2 - x1) * t:.1f}" cy="{y1 + (y2 - y1) * t - 4:.1f}" r="1.6" fill="#7A8290"/>'
    return s


def creamery(gx=0, gy=0):
    """Rune Creamery: a whitewashed timber dairy with a butter churn and milk cans. Makes Rune Butter and Star Cheese."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.2, gy + 0.2, 1.3, 1.2, 28
    s += wall_box(bx, by, bw, bd, bh, "plain", "#EFE8DA", top=False, seed=411)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    for t in (0.0, 0.5, 1.0):
        x1, y1 = L.at(t, 0); s += line((x1, y1), (x1, y1 - bh), "#6E4A30", 3)
    s += arched_window(L, 0.25, 9, 0.22, 10, rune=True) + arched_window(L, 0.75, 9, 0.22, 10, rune=True)
    s += door(R, 0.5, 0.36, 19)
    s += roof_gable(bx, by, bw, bd, bh, 20, "#5C8CFF", "shingle", seed=412)
    # churn and milk cans
    cx, cy = P(gx + 1.65, gy + 0.9)
    s += f'<path d="M{cx - 8:.1f},{cy:.1f} L{cx - 6:.1f},{cy - 22:.1f} H{cx + 6:.1f} L{cx + 8:.1f},{cy:.1f} Z" fill="#B97A45" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{cx - 7:.1f},{cy - 6:.1f} h14 M{cx - 6:.1f},{cy - 16:.1f} h12" stroke="{C["rune"]}" stroke-width="1.6" class="rglow"/><path d="M{cx:.1f},{cy - 22:.1f} V{cy - 34:.1f}" stroke="{OUT}" stroke-width="3"/>'
    for (u, v) in ((1.55, 1.5), (1.8, 1.35)):
        x, y = P(gx + u, gy + v)
        s += f'<path d="M{x - 5:.1f},{y:.1f} V{y - 12:.1f} Q{x:.1f},{y - 16:.1f} {x + 5:.1f},{y - 12:.1f} V{y:.1f} Z" fill="#C9D2E8" stroke="{OUT}" stroke-width="1.4"/><rect x="{x - 3:.1f}" y="{y - 18:.1f}" width="6" height="3" fill="#7F8EA6" stroke="{OUT}" stroke-width="1"/>'
    # cheese wheels
    wx, wy = P(gx + 0.55, gy + 1.65)
    for k in range(3):
        s += f'<ellipse cx="{wx + k * 2:.1f}" cy="{wy - k * 5:.1f}" rx="9" ry="3.6" fill="#F2C14E" stroke="{OUT}" stroke-width="1.4"/>'
    return s


def smokehouse(gx=0, gy=0):
    """Rune Smokehouse: a squat stone hut with a big smoking chimney and a rack of preserves. Smokes and preserves goods for the market."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.3, gy + 0.25, 1.2, 1.2, 24
    s += wall_box(bx, by, bw, bd, bh, "stone", "#8F8678", top=False, seed=421)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(R, 0.5, 0.36, 17)
    s += rune_strip(L, 18, 0.1, 0.9, 4, seed=13)
    s += roof_gable(bx, by, bw, bd, bh, 16, C["turf"], "turf", seed=422)
    cx, cy = P(bx + 0.3, by + 0.6, bh + 8)
    s += f'<path d="M{cx - 10:.1f},{cy:.1f} V{cy - 30:.1f} H{cx + 10:.1f} V{cy:.1f} Z" fill="#7A7268" stroke="{OUT}" stroke-width="2"/><path d="M{cx - 12:.1f},{cy - 30:.1f} h24 v-6 h-24 Z" fill="#9A9288" stroke="{OUT}" stroke-width="2"/>'
    s += f'<g class="smoke"><circle cx="{cx:.1f}" cy="{cy - 44:.1f}" r="8" fill="#CFD6E4" opacity=".85"/><circle cx="{cx + 8:.1f}" cy="{cy - 56:.1f}" r="10" fill="#CFD6E4" opacity=".7"/><circle cx="{cx - 2:.1f}" cy="{cy - 70:.1f}" r="12" fill="#CFD6E4" opacity=".5"/></g>'
    # drying rack with hanging goods
    p1 = P(gx + 0.25, gy + 1.7); p2 = P(gx + 1.05, gy + 1.7)
    for (x, y) in (p1, p2):
        s += line((x, y), (x, y - 26), OUT, 4.4) + line((x, y), (x, y - 26), C["wood"], 2.2)
    s += line((p1[0], p1[1] - 24), (p2[0], p2[1] - 24), OUT, 3) + line((p1[0], p1[1] - 24), (p2[0], p2[1] - 24), C["wood_lt"], 1.6)
    for k, col in enumerate(("#F2C14E", "#C9782F", "#E8463A", "#F2C14E")):
        t = (k + 0.7) / 4.4; x = p1[0] + (p2[0] - p1[0]) * t; y = p1[1] - 24 + (p2[1] - p1[1]) * t
        s += f'<path d="M{x:.1f},{y:.1f} v4" stroke="{OUT}" stroke-width="1"/><ellipse cx="{x:.1f}" cy="{y + 9:.1f}" rx="4.4" ry="5.4" fill="{col}" stroke="{OUT}" stroke-width="1.3"/>'
    # jars
    jx, jy = P(gx + 1.7, gy + 1.3)
    for k, col in enumerate(("#E8463A", "#9D7BFF", "#F2C14E")):
        x = jx + (k - 1) * 9
        s += f'<rect x="{x - 4:.1f}" y="{jy - 12:.1f}" width="8" height="12" rx="2" fill="{col}" stroke="{OUT}" stroke-width="1.3"/><rect x="{x - 4.5:.1f}" y="{jy - 14:.1f}" width="9" height="3" fill="#C9D2E8" stroke="{OUT}" stroke-width="1"/>'
    return s


CATALOG.update({"skyox_pasture": (skyox_pasture, 2, 2, 50), "creamery": (creamery, 2, 2, 75), "smokehouse": (smokehouse, 2, 2, 90)})


# ---------- Era 5 (Shieldwall) research buildings: timber, shields and skyships ----------
def _round_shield(x, y, r, col, boss="#C9D2E8"):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" stroke="{OUT}" stroke-width="1.6"/>'
            f'<path d="M{x - r:.1f},{y:.1f} H{x + r:.1f} M{x:.1f},{y - r:.1f} V{y + r:.1f}" stroke="#F4E3B5" stroke-width="{max(1.2, r * 0.18):.1f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.3:.1f}" fill="{boss}" stroke="{OUT}" stroke-width="1.2"/>')


def skywood_lumberyard(gx=0, gy=0):
    """Skywood Lumberyard: a blue-leaved sky tree, a log pile and a rune saw. Cuts Skytimber."""
    s = poly([P(gx + 0.06, gy + 0.06), P(gx + 1.94, gy + 0.06), P(gx + 1.94, gy + 1.94), P(gx + 0.06, gy + 1.94)], "#B89A6E", OUT, 1.4)
    rnd = random.Random(501)
    for _ in range(20):
        x, y = P(gx + rnd.uniform(0.15, 1.85), gy + rnd.uniform(0.15, 1.85))
        s += f'<path d="M{x:.1f},{y:.1f} l{rnd.uniform(-5, 5):.1f},-2" stroke="#E2C99A" stroke-width="1.6"/>'
    # sky tree at the back
    tx, ty = P(gx + 0.45, gy + 0.4)
    s += f'<path d="M{tx - 5:.1f},{ty:.1f} L{tx - 3:.1f},{ty - 34:.1f} H{tx + 3:.1f} L{tx + 5:.1f},{ty:.1f} Z" fill="#7A5236" stroke="{OUT}" stroke-width="1.6"/>'
    for (dx, dy, r, col) in ((-12, -40, 13, "#3F86C9"), (10, -44, 14, "#4FA0E0"), (0, -58, 15, "#6FC0F2")):
        s += f'<circle cx="{tx + dx:.1f}" cy="{ty + dy:.1f}" r="{r}" fill="{col}" stroke="{OUT}" stroke-width="1.8"/>'
    for (dx, dy) in ((-6, -50), (8, -40), (2, -64)):
        s += f'<circle cx="{tx + dx:.1f}" cy="{ty + dy:.1f}" r="2.2" fill="#BFFBFF" class="rglow"/>'
    # log pile
    lx, ly = P(gx + 1.35, gy + 0.55)
    for row, n in ((0, 3), (1, 2), (2, 1)):
        for k in range(n):
            x = lx - (n - 1) * 7 + k * 14; y = ly - row * 11
            s += f'<ellipse cx="{x:.1f}" cy="{y - 6:.1f}" rx="7" ry="6.4" fill="#C9A06A" stroke="{OUT}" stroke-width="1.6"/><circle cx="{x:.1f}" cy="{y - 6:.1f}" r="2.6" fill="none" stroke="#9A6A3E" stroke-width="1.2"/>'
    # sawhorse with glowing rune blade
    sx, sy = P(gx + 1.05, gy + 1.45)
    s += f'<path d="M{sx - 22:.1f},{sy - 14:.1f} H{sx + 22:.1f}" stroke="{OUT}" stroke-width="10" stroke-linecap="round"/><path d="M{sx - 22:.1f},{sy - 14:.1f} H{sx + 22:.1f}" stroke="#B97A45" stroke-width="6.4" stroke-linecap="round"/>'
    for dx in (-16, 16):
        s += f'<path d="M{sx + dx - 5:.1f},{sy:.1f} L{sx + dx:.1f},{sy - 12:.1f} L{sx + dx + 5:.1f},{sy:.1f}" stroke="{OUT}" stroke-width="3" fill="none"/>'
    s += f'<circle cx="{sx + 2:.1f}" cy="{sy - 22:.1f}" r="11" fill="#C9D2E8" stroke="{OUT}" stroke-width="1.8"/><circle cx="{sx + 2:.1f}" cy="{sy - 22:.1f}" r="8" fill="none" stroke="{C["rune"]}" stroke-width="2" stroke-dasharray="3 3" class="rglow"/><circle cx="{sx + 2:.1f}" cy="{sy - 22:.1f}" r="2.4" fill="{OUT}"/>'
    return s


def shieldwright(gx=0, gy=0):
    """Shieldwright: a timber workshop with painted round shields hung on its wall. Makes Rune Planks and Rune Shields."""
    s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
    bx, by, bw, bd, bh = gx + 0.25, gy + 0.2, 1.5, 1.1, 28
    s += wall_box(bx, by, bw, bd, bh, "timber", "#7A5236", top=False, seed=511)
    L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
    s += door(R, 0.5, 0.36, 19)
    s += roof_gable(bx, by, bw, bd, bh, 22, C["shingle"], "shingle", seed=512)
    for t, col in ((0.18, "#D8342F"), (0.5, "#2F63D6"), (0.82, "#F2C14E")):
        x, y = L.at(t, 14)
        s += _round_shield(x, y, 9, col)
    # shield stand in the yard
    x, y = P(gx + 1.0, gy + 1.65)
    s += line((x - 16, y), (x + 16, y - 2), OUT, 4) + line((x - 16, y), (x + 16, y - 2), C["wood"], 2)
    for dx, col in ((-10, "#7B45E0"), (8, "#14A3A3")):
        s += _round_shield(x + dx, y - 10, 10, col, "#4FF3FF")
    return s


def skyship_dock(gx=0, gy=0):
    """Skyship Dock: a timber pier with a small hovering longship held by rune moorings. Rigs skyships and ships Export Cargo."""
    s = ""
    # pier platform
    s += wall_box(gx + 0.1, gy + 0.9, 1.8, 0.9, 6, "wood", "#9A6A3E", top=True, seed=521)
    # mooring posts
    for (u, v) in ((0.2, 0.95), (1.8, 0.95)):
        x, y = P(gx + u, gy + v, 6)
        s += line((x, y), (x, y - 16), OUT, 5) + line((x, y), (x, y - 16), C["wood"], 2.6) + f'<circle cx="{x:.1f}" cy="{y - 18:.1f}" r="3" fill="{C["rune"]}" class="rglow"/>'
    # hovering longship
    cx, cy = P(gx + 1.0, gy + 0.45, 30)
    s += f'<ellipse cx="{cx:.1f}" cy="{cy + 30:.1f}" rx="30" ry="6" fill="#4FF3FF" fill-opacity=".25"/>'
    s += f'<g class="bob"><path d="M{cx - 38:.1f},{cy - 6:.1f} Q{cx - 30:.1f},{cy + 14:.1f} {cx:.1f},{cy + 14:.1f} Q{cx + 30:.1f},{cy + 14:.1f} {cx + 38:.1f},{cy - 6:.1f} Z" fill="#8A5A3A" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{cx - 38:.1f},{cy - 6:.1f} q-6,-10 2,-16 M{cx + 38:.1f},{cy - 6:.1f} q6,-10 -2,-16" stroke="{OUT}" stroke-width="4" fill="none"/><path d="M{cx - 38:.1f},{cy - 6:.1f} q-6,-10 2,-16 M{cx + 38:.1f},{cy - 6:.1f} q6,-10 -2,-16" stroke="#B97A45" stroke-width="2" fill="none"/>'
    s += f'<path d="M{cx - 30:.1f},{cy + 4:.1f} Q{cx:.1f},{cy + 10:.1f} {cx + 30:.1f},{cy + 4:.1f}" stroke="{C["rune"]}" stroke-width="2" fill="none" class="rglow"/>'
    for k in range(5):
        s += f'<circle cx="{cx - 24 + k * 12:.1f}" cy="{cy - 3:.1f}" r="4.4" fill="{["#D8342F", "#F2C14E", "#2F63D6"][k % 3]}" stroke="{OUT}" stroke-width="1.2"/>'
    s += f'<path d="M{cx:.1f},{cy - 6:.1f} V{cy - 52:.1f}" stroke="{OUT}" stroke-width="4"/>'
    s += f'<path d="M{cx - 18:.1f},{cy - 48:.1f} H{cx + 18:.1f} V{cy - 18:.1f} H{cx - 18:.1f} Z" fill="#F4EAD2" stroke="{OUT}" stroke-width="2"/>'
    s += f'<path d="M{cx - 18:.1f},{cy - 40:.1f} H{cx + 18:.1f} M{cx - 18:.1f},{cy - 28:.1f} H{cx + 18:.1f}" stroke="#D8342F" stroke-width="4"/>'
    s += f'<path d="M{cx:.1f},{cy - 42:.1f} l5,9 -5,9 -5,-9 Z" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2"/></g>'
    # rune mooring lines
    for (u, v) in ((0.2, 0.95), (1.8, 0.95)):
        x, y = P(gx + u, gy + v, 22)
        s += f'<path d="M{x:.1f},{y:.1f} Q{(x + cx) / 2:.1f},{y + 6:.1f} {cx + (-30 if u < 1 else 30):.1f},{cy:.1f}" stroke="{C["rune"]}" stroke-width="1.4" fill="none" stroke-dasharray="3 3" class="rglow"/>'
    # cargo crates on the pier
    for (u, v) in ((0.45, 1.45), (0.7, 1.55)):
        x, y = P(gx + u, gy + v, 6)
        s += f'<rect x="{x - 7:.1f}" y="{y - 12:.1f}" width="14" height="12" fill="#B97A45" stroke="{OUT}" stroke-width="1.4"/><path d="M{x - 7:.1f},{y - 12:.1f} l14,12 M{x + 7:.1f},{y - 12:.1f} l-14,12" stroke="#7A4A22" stroke-width="1.2"/>'
    return s


CATALOG.update({"skywood_lumberyard": (skywood_lumberyard, 2, 2, 85), "shieldwright": (shieldwright, 2, 2, 75), "skyship_dock": (skyship_dock, 2, 2, 110)})
