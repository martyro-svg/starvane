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


def town_hall(gx=0, gy=0):
    """The Great Hall: a carved longhouse on a rune-lit plinth, with the Starvane spire behind it."""
    s = ground_shadow(gx, gy, 4, 4)
    s += wall_box(gx, gy, 4, 4, 12, "stone", C["slate_st"], seed=11)
    s += rune_strip(Face(gx, gy, 4, 4, 0, "L"), 6, 0.2, 3.8, 9, seed=0)
    s += rune_strip(Face(gx, gy, 4, 4, 0, "R"), 6, 0.2, 3.8, 9, seed=3)
    # Starvane spire (behind the hall)
    tx, ty = gx + 1.0, gy + 1.0
    s += cylinder(tx, ty, 0.62, 96, C["stone_bl"], z=12, mat="stone", cap=False, seed=12)
    for zz in (40, 70, 100):
        x, y = P(tx, ty, zz)
        rx, ry = ellipse_r(0.62)
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2.2, 'class="rglow"')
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
    # spire top: steel cone, floating crystal in a spinning ring, Starvane on top
    zt = 12 + 96
    x, y = P(tx, ty, zt - 20)
    s += f'<rect x="{x - 4:.1f}" y="{y - 6:.1f}" width="8" height="12" rx="4" fill="{C["rune"]}" stroke="{OUT}" stroke-width="2" class="win rwin"/>'
    s += cone_roof(tx, ty, 0.62, zt, 46, C["steel"])
    cx, cy = P(tx, ty, zt + 66)
    s += (f'<g transform="translate({cx:.1f},{cy:.1f})"><ellipse rx="22" ry="7" fill="none" stroke="{OUT}" stroke-width="4"/>'
          f'<ellipse rx="22" ry="7" fill="none" stroke="{C["bronze"]}" stroke-width="2" class="ring"/></g>')
    s += crystal(cx, cy, 0.9)
    s += weathervane(cx, cy - 14, 20)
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
    s += roof_gable(gx + 0.05, gy + 0.05, 0.9, 0.9, 64, 18, C["shingle"], "shingle", over=0.1, seed=102)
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
