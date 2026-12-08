"""Concept art: how the clan isle looks in each of the 5 ages. Writes art/era-concepts.html.

Run:  python3 tools/era_concepts.py
"""
import math
import os
import random

import iso
from iso import P, PAL, OUT, poly, path, line, grad, shade, crystal, rune_glyph, cylinder, ellipse_r
import buildings as B
import build_art as A
import buildings_ages as BA

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ------------------------------------------------------------------ extra props for later ages
def rune_road(gx, gy):
    s = B.road(gx, gy)
    a, b = P(gx + 0.5, gy, 1), P(gx + 0.5, gy + 1, 1)
    return s + line(a, b, PAL["rune"], 2, 0.9, 'class="rglow"')


def storm_tower(gx, gy):
    cx, cy = gx + 0.5, gy + 0.5
    s = B.ground_shadow(gx + 0.1, gy + 0.1, 0.8, 0.8)
    s += cylinder(cx, cy, 0.36, 92, PAL["steel"], cap=False)
    rx, ry = ellipse_r(0.36)
    for zz in (20, 44, 68, 92):
        x, y = P(cx, cy, zz)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 4:.1f}" ry="{ry + 2:.1f}" fill="none" stroke="{OUT}" stroke-width="4"/>'
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 4:.1f}" ry="{ry + 2:.1f}" fill="none" stroke="{PAL["bronze"]}" stroke-width="2"/>'
    x, y = P(cx, cy, 92)
    s += f'<circle cx="{x:.1f}" cy="{y - 14:.1f}" r="12" fill="{PAL["aether"]}" stroke="{OUT}" stroke-width="2"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 14:.1f}" r="26" fill="{PAL["aether"]}" fill-opacity=".25" class="glowpulse"/>'
    s += path(f"M{x + 6:.1f},{y - 22:.1f} l16,-14 -6,0 12,-16", "none", "#E6FFFF", 2.6, 'class="spark"')
    s += path(f"M{x - 6:.1f},{y - 20:.1f} l-14,-10 6,-2 -12,-14", "none", "#E6FFFF", 2.2, 'class="spark"')
    return s


def crystal_spire(gx, gy, s_=1.0, col=None):
    x, y = P(gx + 0.5, gy + 0.5)
    c = col or PAL["rune"]
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{16 * s_:.1f}" ry="{6 * s_:.1f}" fill="#1E3A12" opacity=".25"/>'
    for dx, h, w in ((-9, 40, 7), (8, 30, 6), (0, 62, 9)):
        dx, h, w = dx * s_, h * s_, w * s_
        s += poly([(x + dx - w, y), (x + dx - w * 0.7, y - h * 0.8), (x + dx, y - h), (x + dx + w * 0.7, y - h * 0.8), (x + dx + w, y)], c, OUT, 1.8)
        s += poly([(x + dx, y - h), (x + dx + w * 0.7, y - h * 0.8), (x + dx + w, y), (x + dx, y)], "#000", None, 0, 'opacity=".18"')
        s += line((x + dx - w * 0.4, y - h * 0.2), (x + dx - w * 0.2, y - h * 0.8), "#fff", 1.6, 0.7)
    s += f'<circle cx="{x:.1f}" cy="{y - 30 * s_:.1f}" r="{34 * s_:.1f}" fill="{c}" fill-opacity=".18" class="glowpulse"/>'
    return s


def dragon(x, y, s_=1.0, col="#3FA87A", flip=False):
    sx = -s_ if flip else s_
    g = f'<g transform="translate({x:.1f},{y:.1f}) scale({sx},{s_})"><g class="hover">'
    g += f'<path d="M-60,8 Q-30,-6 0,0 Q30,6 46,-6 Q58,-14 66,-8 Q60,-2 52,0 Q40,14 10,16 Q-30,20 -60,8 Z" fill="{col}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M-60,8 Q-78,6 -92,-8 Q-80,0 -70,0" fill="none" stroke="{OUT}" stroke-width="5" stroke-linecap="round"/><path d="M-60,8 Q-78,6 -92,-8" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round"/>'
    g += f'<path d="M-10,2 Q-30,-50 -4,-70 Q2,-44 14,-40 Q16,-24 26,-20 Q14,-4 -10,2 Z" fill="{shade(col, 0.2)}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round" class="wing"/>'
    g += f'<path d="M-4,-70 L-2,-4 M14,-40 L2,-2" stroke="{OUT}" stroke-width="1.4" opacity=".5"/>'
    g += f'<path d="M60,-10 L70,-22 L66,-8 Z" fill="{PAL["bronze"]}" stroke="{OUT}" stroke-width="1.6"/><circle cx="58" cy="-6" r="2.2" fill="{PAL["rune"]}"/>'
    g += f'<path d="M-40,12 Q-20,20 10,14" fill="none" stroke="#fff" stroke-width="2" opacity=".35"/>'
    return g + "</g></g>"


def star_gate(gx, gy, s_=1.0):
    x, y = P(gx + 0.5, gy + 0.5)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{44 * s_:.1f}" ry="{16 * s_:.1f}" fill="#000" opacity=".25"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 56 * s_:.1f}" rx="{36 * s_:.1f}" ry="{52 * s_:.1f}" fill="url(#portal)" opacity=".95"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 56 * s_:.1f}" rx="{36 * s_:.1f}" ry="{52 * s_:.1f}" fill="none" stroke="{OUT}" stroke-width="{12 * s_:.1f}"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 56 * s_:.1f}" rx="{36 * s_:.1f}" ry="{52 * s_:.1f}" fill="none" stroke="#C9D6EA" stroke-width="{8 * s_:.1f}"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 56 * s_:.1f}" rx="{36 * s_:.1f}" ry="{52 * s_:.1f}" fill="none" stroke="{PAL["rune"]}" stroke-width="2" stroke-dasharray="6 10" class="ring"/>'
    for k in range(8):
        a = -math.pi / 2 + k * math.pi / 4
        s += rune_glyph(x + 36 * s_ * math.cos(a), y - 56 * s_ + 52 * s_ * math.sin(a), k, 0.8)
    s += f'<path d="M{x - 30 * s_:.1f},{y:.1f} L{x + 30 * s_:.1f},{y:.1f} L{x + 22 * s_:.1f},{y - 8 * s_:.1f} L{x - 22 * s_:.1f},{y - 8 * s_:.1f} Z" fill="{grad("#C9D6EA", "top")}" stroke="{OUT}" stroke-width="2"/>'
    return s


def bifrost(x0, y0, x1, y1, h):
    cols = ["#FF6B6B", "#FFB347", "#FFE15A", "#7CFFB2", "#4FF3FF", "#9D7BFF"]
    s = f'<g opacity=".85" class="rglow">'
    for i, c in enumerate(cols):
        o = (i - 2.5) * 5
        s += f'<path d="M{x0 + o:.1f},{y0:.1f} Q{(x0 + x1) / 2 + o:.1f},{min(y0, y1) - h:.1f} {x1 + o:.1f},{y1:.1f}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
    return s + "</g>"


class palette:
    """Temporarily recolour materials for one age."""
    def __init__(self, **kw):
        self.kw = kw
    def __enter__(self):
        self.saved = dict(PAL); PAL.update(self.kw)
    def __exit__(self, *a):
        PAL.clear(); PAL.update(self.saved)


def wall(gx, gy, w, along="x"):
    from iso import wall_box
    s = ""
    if along == "x":
        s += wall_box(gx, gy, w, 0.3, 12, "stone", PAL["slate_st"], seed=int(gx * 7 + gy))
        for k in range(int(w / 0.5)):
            s += wall_box(gx + k * 0.5, gy, 0.25, 0.3, 5, "stone", PAL["slate_st"], z=12, seed=k)
    else:
        s += wall_box(gx, gy, 0.3, w, 12, "stone", PAL["slate_st"], seed=int(gx * 7 + gy))
        for k in range(int(w / 0.5)):
            s += wall_box(gx, gy + k * 0.5, 0.3, 0.25, 5, "stone", PAL["slate_st"], z=12, seed=k)
    return s


def hall_crown(s_=1.0, col=None):
    """A big rune crystal hovering over the Great Hall (later ages)."""
    def f(gx, gy):
        x, y = P(gx, gy, 235)
        c = col or PAL["rune"]
        return (f'<g class="hover"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{40 * s_:.1f}" ry="{12 * s_:.1f}" fill="none" stroke="{OUT}" stroke-width="5"/>'
                f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{40 * s_:.1f}" ry="{12 * s_:.1f}" fill="none" stroke="{PAL["bronze"]}" stroke-width="2.6" stroke-dasharray="14 8" class="ring"/>'
                + crystal(x, y, 1.6 * s_, c) + "</g>")
    return f


VARIANT = {"town_hall": BA.great_hall, "cottage": BA.home, "cottage_red": BA.home, "manor": BA.home,
           "workshop": BA.forge, "windmill": BA.mill, "storehouse": BA.vault}


def mini_island(n, seed, objs, roads=(), road_fn=B.road, age=1):
    body, _ = A.island(n, seed=seed)
    for gx, gy in roads:
        body += road_fn(gx, gy)
    objs = sorted(objs, key=lambda o: (o[1] + o[3] + o[2] + o[4], o[1]))
    for o in objs:
        if callable(o[0]):
            body += o[0](o[1], o[2])
        elif o[0] in VARIANT:
            body += VARIANT[o[0]](o[1], o[2], age)
        else:
            body += B.CATALOG[o[0]][0](o[1], o[2])
    return body


# ------------------------------------------------------------------ the five ages
def age1():
    objs = [("town_hall", 2.5, 2.5, 4, 4), ("cottage", 0.2, 0.3, 2, 2), ("cottage", 0.2, 3.2, 2, 2), ("windmill", 5.8, 0.2, 2, 2),
            ("farm_field", 6.0, 2.4, 2, 2), ("bonfire", 1.0, 6.0, 1, 1), ("runestone", 6.6, 5.6, 1, 1), ("pine", 0.1, 6.8, 1, 1),
            ("pine", 7.0, 7.0, 1, 1), ("oak", 2.6, 7.0, 1, 1), ("pine", 3.0, 0.2, 1, 1), ("pine", 4.0, 0.6, 1, 1), ("rock", 5.0, 7.2, 1, 1)]
    with palette(shingle="#7A5A3E"):
        body = mini_island(8, 5, objs, [(4, 6.5), (4, 7.5)], age=1)
    return body, B.sky_ship(330, -100, 0.4)


def age2():
    objs = [("town_hall", 3, 3, 4, 4), ("manor", 0.3, 0.3, 2, 2), ("manor", 0.3, 3.3, 2, 2), ("storehouse", 7.5, 0.3, 2, 2),
            ("workshop", 7.6, 2.8, 2, 2), ("manor", 3.4, 0.1, 2, 2), ("watchtower", 9.0, 9.0, 1, 1), ("watchtower", 0.1, 9.0, 1, 1),
            ("scholar_tower", 2.2, 7.6, 2, 2), ("well", 7.8, 6.2, 1, 1), ("pylon", 8.8, 5.2, 1, 1), ("farm_field", 5.6, 7.8, 2, 2),
            ("windmill", 5.6, 0.0, 2, 2), ("pine", 9.0, 7.4, 1, 1), ("cottage_red", 0.3, 5.6, 2, 2),
            (lambda gx, gy: wall(gx, gy, 3.6), 1.6, 9.6, 3.6, 0.3), (lambda gx, gy: wall(gx, gy, 3.0, "y"), 9.6, 3.6, 0.3, 3.0)]
    body = mini_island(10, 9, objs, [(5, 7.2), (5, 8.2), (5, 9.2)], age=2)
    return body, B.sky_ship(330, -150, 0.75) + B.sky_ship(-360, -60, 0.5)


def age3():
    objs = [("town_hall", 3.5, 3.5, 4, 4), (storm_tower, 0.6, 0.6, 1, 1), ("scholar_tower", 0.3, 2.6, 2, 2),
            ("manor", 8.4, 0.3, 2, 2), (storm_tower, 4.4, 0.4, 1, 1), ("storehouse", 8.6, 2.8, 2, 2), ("pylon", 2.3, 0.6, 1, 1),
            ("pylon", 9.0, 6.0, 1, 1), ("pylon", 1.4, 6.6, 1, 1), (lambda gx, gy: crystal_spire(gx, gy, 1.0), 9.6, 9.4, 1, 1),
            ("runestone", 0.3, 9.6, 1, 1), ("scholar_tower", 2.4, 8.4, 2, 2), (lambda gx, gy: crystal_spire(gx, gy, 0.8, PAL["aether"]), 7.0, 9.6, 1, 1),
            ("manor", 6.2, 0.2, 2, 2), ("workshop", 9.0, 7.0, 2, 2), ("runestone", 5.0, 9.8, 1, 1)]
    with palette(shingle="#5E6F8C", dtimber="#4B3B3A"):
        body = mini_island(11, 13, objs, [(5.5, 8), (5.5, 9), (5.5, 10), (4.5, 8), (6.5, 8), (7.5, 8)], rune_road, age=3)
    return body, B.sky_ship(360, -180, 0.7)


def age4():
    objs = [("town_hall", 4, 4, 4, 4), ("manor", 0.3, 0.3, 2, 2), (storm_tower, 9.8, 0.6, 1, 1),
            ("storehouse", 9.4, 2.6, 2, 2), (lambda gx, gy: crystal_spire(gx, gy, 1.3), 0.6, 4.2, 1, 1),
            (lambda gx, gy: crystal_spire(gx, gy, 1.0, PAL["aether"]), 10.4, 8.6, 1, 1), ("pylon", 1.4, 7.4, 1, 1), ("scholar_tower", 2.4, 9.2, 2, 2),
            (storm_tower, 4.8, 0.4, 1, 1), ("manor", 6.4, 0.2, 2, 2), ("manor", 0.3, 2.2, 2, 2), ("workshop", 9.6, 5.6, 2, 2),
            (lambda gx, gy: crystal_spire(gx, gy, 0.9), 7.6, 10.4, 1, 1), ("pylon", 5.0, 10.6, 1, 1)]
    with palette(shingle="#7E8C9E", dtimber="#3F4A63", turf="#5FC9A0"):
        body = mini_island(12, 17, objs, [(6, 8.5), (6, 9.5), (6, 10.5), (5, 8.5), (7, 8.5)], rune_road, age=4)
    up, _ = A.island(4, seed=21, waterfall=False, detail=True)
    up += BA.home(0.2, 0.2, 4) + B.pylon(2.4, 0.6) + crystal_spire(2.6, 2.4, 0.8)
    stair = "".join(f'<rect x="{230 + k * 7:.0f}" y="{-120 - k * 13:.0f}" width="22" height="6" rx="2" fill="#C9D6EA" stroke="{OUT}" stroke-width="1.6"/>' for k in range(9))
    extra = (f'<g transform="translate(360,-260) scale(.7)"><g class="hover">{up}</g></g>' + stair +
             dragon(-360, -230, 0.8) + dragon(420, 10, 0.55, "#C0503A", True) + B.sky_ship(-420, -20, 0.5))
    return body, extra


def age5():
    objs = [("town_hall", 4.5, 4.5, 4, 4), (lambda gx, gy: star_gate(gx, gy, 1.3), 0.4, 7.0, 2, 2),
            ("manor", 9.4, 0.3, 2, 2), (storm_tower, 4.8, 0.4, 1, 1), (lambda gx, gy: crystal_spire(gx, gy, 1.2, "#FFE7A0"), 0.4, 5.0, 1, 1),
            ("storehouse", 9.6, 2.8, 2, 2), ("pylon", 10.6, 6.4, 1, 1), ("scholar_tower", 2.4, 9.8, 2, 2), ("manor", 6.8, 0.2, 2, 2),
            (lambda gx, gy: crystal_spire(gx, gy, 0.9, PAL["aether"]), 10.8, 10.6, 1, 1), ("pylon", 2.0, 0.6, 1, 1),
            ("scholar_tower", 9.6, 8.4, 2, 2), (lambda gx, gy: crystal_spire(gx, gy, 0.8, PAL["rune"]), 6.6, 11.6, 1, 1)]
    with palette(shingle="#5B6E9C", dtimber="#4A4F78", slate_st="#B9C3DA", steel="#C9D6EA", turf="#7FD6B0", grass="#6FCF9A",
                 grass_dk="#3E9C7A", grass_lt="#B5F0D2", cliff="#7D7FA8", cliff_dk="#585A86", cliff_dkr="#383A63", stone_bl="#C9D0EE"):
        body = mini_island(13, 29, objs, [(6.5, 9), (6.5, 10), (6.5, 11), (6.5, 12), (5.5, 9), (7.5, 9), (3.5, 9), (4.5, 9)], rune_road, age=5)
    gx, gy = P(1.4, 8.0, 120)
    with BA.age_palette(5):
        ships = B.sky_ship(400, -250, 0.5) + B.sky_ship(-380, 60, 0.38)
    extra = bifrost(gx - 8, gy - 30, -640, -560, 120) + ships + dragon(-420, -60, 0.55, "#8E7BFF")
    return body, extra


AGES = [
    ("Age I", "The Clan Hearth", "Eras 1–5", "Turf huts, timber longhouses and the first runestones. Only a few runes glow; small longships come and go.",
     "day", age1),
    ("Age II", "The Age of Jarls", "Eras 6–10", "Stone-and-timber halls with starsteel roofs, watch beacons, a seer's spire and bigger sky ships at the harbour.",
     "dusk", age2),
    ("Age III", "The Rune Awakening", "Eras 11–15", "Glowing rune roads, storm towers crackling with aether, crystal spires and pylons everywhere.",
     "violet", age3),
    ("Age IV", "The Sky Realms", "Eras 16–20", "Sky citadels of glass and steel with needle towers, buildings hovering on anti-gravity, a floating district above the island, dragons and sky fleets.",
     "storm", age4),
    ("Age V", "The Heavens", "Eras 21–25", "Moon-silver star-tech: glass domes, a palace under an energy shield with a light beam to the sky, hovering homes, a star-gate and the Bifröst.",
     "cosmic", age5),
]
SKIES = {
    "day": ("#1B3F8C", "#3B86D6", "#BDE7FF"), "dusk": ("#2B2F7A", "#C0607A", "#FFC98A"), "violet": ("#1A1348", "#4B3A9C", "#9C7BE0"),
    "storm": ("#0E1E3E", "#2F5C8A", "#7FB2C9"), "cosmic": ("#030616", "#1A0F45", "#3B2273"),
}


ISL = [(1.12, -20), (1.0, 10), (0.92, 20), (0.84, 26), (0.78, 30)]   # (scale, lift) so growing islands still fit


def scene_svg(i, sky, body, extra):
    a, b, c = SKIES[sky]
    random.seed(i)
    stars = "" if sky == "day" else "".join(
        f'<circle cx="{random.uniform(-700, 700):.0f}" cy="{random.uniform(-560, 150):.0f}" r="{random.uniform(.8, 2.2):.1f}" fill="#fff" opacity="{random.uniform(.4, 1):.2f}" class="twinkle" style="animation-delay:{random.uniform(0, 3):.1f}s"/>'
        for _ in range(140 if sky == "cosmic" else 60))
    nebula = ""
    if sky == "cosmic":
        nebula = ('<ellipse cx="-260" cy="-380" rx="380" ry="140" fill="#9D7BFF" opacity=".25" filter="url(#blur30)"/>'
                  '<ellipse cx="360" cy="-280" rx="300" ry="120" fill="#4FF3FF" opacity=".18" filter="url(#blur30)"/>'
                  '<circle cx="470" cy="-430" r="70" fill="#E9ECFF" opacity=".9"/><circle cx="450" cy="-445" r="14" fill="#C9D0F5"/>')
    if sky in ("violet", "storm"):
        nebula = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="420" ry="46" transform="rotate({r} {x} {y})" fill="{col}" opacity=".45" filter="url(#blur30)"/>'
                         for x, y, r, col in ((-300, -440, -6, "#4FF3FF"), (250, -400, 5, "#7CFFB2"), (0, -480, -2, "#9D7BFF")))
    if sky == "dusk":
        nebula = '<circle cx="-420" cy="-160" r="90" fill="#FFE2A8" opacity=".85"/><circle cx="-420" cy="-160" r="180" fill="#FFB47A" opacity=".25"/>'
    clouds = "".join(A.cloud(x, y, s, "cloud", .9) for x, y, s in ((-560, 380, 1.8), (-180, 430, 2.2), (240, 410, 2.0), (600, 380, 1.8)))
    if sky in ("cosmic", "violet", "storm"):
        clouds = f'<g style="filter:brightness(.55) saturate(.8)">{clouds}</g>'
    return (f'<svg viewBox="-700 -560 1400 1000" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
            f'<rect x="-700" y="-560" width="1400" height="1000" fill="url(#sky{i})"/>{nebula}{stars}'
            f'<g transform="translate(0,-150)">{extra}<g transform="translate(-8,{-ISL[i][1]}) scale({ISL[i][0]})">{body}</g></g>{clouds}</svg>')


HTML = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Starvane – Era Concepts</title>
<meta name="claude:search" content="Concept art for Starvane: how the rune-tech Viking sky island looks in each of the five ages, from the Clan Hearth to the Heavens.">
<style>%FONTS%
:root{--ink:#1E1A26;--rune:#4FF3FF;--bronze:#D99A3D}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 50% 0,#1F4A96,#0B1630 55%,#050A1C);color:#fff;font-family:"Lilita One",system-ui,sans-serif}
header{text-align:center;padding:40px 16px 8px}
h1{margin:0;font-family:Cinzel,Georgia,serif;font-weight:900;font-size:clamp(36px,6vw,64px);letter-spacing:.06em;background:linear-gradient(#FFF4B8,#FFC93C 50%,#E08A14);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 0 #1E1A26) drop-shadow(0 0 18px rgba(79,243,255,.5))}
header p{margin:8px auto 0;max-width:640px;font-family:system-ui,sans-serif;color:#C9D9EE;line-height:1.5}
main{max-width:1180px;margin:0 auto;padding:20px 16px 60px;display:grid;gap:28px}
.card{border-radius:24px;overflow:hidden;background:linear-gradient(#3A4762,#171E2E);border:3px solid var(--ink);box-shadow:inset 0 0 0 3px var(--bronze),0 0 30px rgba(79,243,255,.18),0 8px 0 rgba(0,0,0,.35)}
.card svg{display:block;width:100%;aspect-ratio:14/8;height:auto}
.cap{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap;padding:14px 20px 18px}
.cap .age{font-size:15px;padding:3px 10px;border-radius:9px;background:#0FA3C4;border:2px solid var(--ink)}
.cap h2{margin:0;font-weight:400;font-size:28px;paint-order:stroke fill;-webkit-text-stroke:4px var(--ink)}
.cap .eras{color:var(--rune);font-size:17px}
.cap p{flex-basis:100%;margin:2px 0 0;font-family:system-ui,sans-serif;color:#DCE8F5;line-height:1.45}
.twinkle,.glowpulse,.crystal,.rglow{animation:pulse 2.6s ease-in-out infinite alternate}@keyframes pulse{from{opacity:.55}to{opacity:1}}
.hover{animation:hover 3.6s ease-in-out infinite}@keyframes hover{50%{transform:translateY(-6px)}}
.sails{animation:spin 7s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.flag{animation:wave 1.6s ease-in-out infinite alternate}@keyframes wave{to{transform:skewY(5deg)}}
.flicker,.spark{animation:flicker .3s ease-in-out infinite alternate}@keyframes flicker{to{opacity:.6}}
.ring{animation:orbit 3s linear infinite}@keyframes orbit{to{stroke-dashoffset:-44}}
.fall{animation:fall .7s linear infinite}@keyframes fall{to{stroke-dashoffset:-32}}
.wing{transform-box:fill-box;transform-origin:50% 100%;animation:flap 1.2s ease-in-out infinite alternate}@keyframes flap{to{transform:scaleY(.6)}}
.sect{margin:24px 0 0;text-align:center;font-weight:400;font-size:34px;paint-order:stroke fill;-webkit-text-stroke:5px var(--ink)}
.sub{margin:-12px auto 0;max-width:680px;text-align:center;font-family:system-ui,sans-serif;color:#C9D9EE;line-height:1.5}
.evo{border-radius:20px;padding:14px 16px 10px;background:linear-gradient(#2E3B57,#171E2E);border:3px solid var(--ink);box-shadow:inset 0 0 0 2px var(--bronze),0 6px 0 rgba(0,0,0,.3)}
.evo h3{margin:0 0 6px;font-weight:400;font-size:22px;color:var(--rune)}
.cells{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.cells figure{margin:0;border-radius:14px;background:radial-gradient(circle at 50% 40%,#5C86C9,#1E2A46 75%);border:2px solid #5C7396;padding:6px}
.cells svg{display:block;width:100%;aspect-ratio:1;height:auto}
.cells figcaption{text-align:center;font-size:15px;color:#DCE8F5;padding:2px 0 4px}
@media (max-width:700px){.cells{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>%DEFS%
<filter id="blur30" filterUnits="userSpaceOnUse" x="-1200" y="-1000" width="2400" height="2000"><feGaussianBlur stdDeviation="30"/></filter>
<linearGradient id="beamG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFF4C8" stop-opacity=".85"/><stop offset="1" stop-color="#FFF4C8" stop-opacity="0"/></linearGradient>
<radialGradient id="shieldG" cx=".5" cy=".9" r=".8"><stop offset=".55" stop-color="#7DF9FF" stop-opacity="0"/><stop offset="1" stop-color="#7DF9FF" stop-opacity=".35"/></radialGradient>
<radialGradient id="starCore" cx=".4" cy=".35"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#FFE7A0"/><stop offset="1" stop-color="#F29A1E"/></radialGradient>
<radialGradient id="portal"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".35" stop-color="#9DF6FF"/><stop offset=".7" stop-color="#7B5CFF"/><stop offset="1" stop-color="#2A1A6E"/></radialGradient>
</defs></svg>
<header><h1>STARVANE</h1><p>How the clan isle could look in each age. Within an age, each era adds a little more: the five eras of an age step from the first picture of that age toward the next one.</p></header>
<main>%CARDS%
<h2 class="sect">Building evolution</h2><p class="sub">Each building gets a new look in every age and grows steadily more futuristic: timber and turf, then stone and starsteel, rune-tech, hovering glass-and-steel sky citadels, and finally moon-silver star-tech with domes, light beams and energy shields. Dragon-horn fins, round shields and runes keep the Viking soul.</p>
%EVO%</main>
<script>document.querySelectorAll('.cells svg').forEach(sv => { const nb = sv.querySelectorAll('.nobb'); nb.forEach(e => e.style.display = 'none'); const b = sv.getBBox(); nb.forEach(e => e.style.display = ''); const p = 10, m = Math.max(b.width, b.height) + p * 2;
  sv.setAttribute('viewBox', `${b.x + b.width / 2 - m / 2} ${b.y + b.height / 2 - m / 2} ${m} ${m}`); });</script></body></html>"""


def evolution():
    rows = ""
    for name, fn, n, h in BA.EVOLUTION:
        cells = ""
        for age in range(1, 6):
            body = fn(0, 0, age)
            minx, maxx = -n * 32 - 24, n * 32 + 40
            miny, maxy = -h - age * (18 if n == 4 else 8), n * 32 + 14
            cells += (f'<figure><svg viewBox="{minx} {miny} {maxx - minx} {maxy - miny}">{body}</svg>'
                      f'<figcaption>Age {["I", "II", "III", "IV", "V"][age - 1]}</figcaption></figure>')
        rows += f'<section class="evo"><h3>{name}</h3><div class="cells">{cells}</div></section>'
    return rows


def build():
    iso.reset_defs()
    cards = ""
    for i, (age, name, eras, desc, sky, fn) in enumerate(AGES):
        body, extra = fn()
        cards += (f'<section class="card">{scene_svg(i, sky, body, extra)}'
                  f'<div class="cap"><span class="age">{age}</span><h2>{name}</h2><span class="eras">{eras}</span><p>{desc}</p></div></section>')
    fonts = (A.font_face("Lilita One", "lilita-one-latin-400-normal.woff2", 400) + A.font_face("Cinzel", "cinzel-latin-900-normal.woff2", 900))
    evo = evolution()
    defs = iso.defs()[len("<defs>"):-len("</defs>")]
    html = HTML.replace("%EVO%", evo).replace("%FONTS%", fonts).replace("%DEFS%", defs).replace("%CARDS%", cards)
    with open(os.path.join(ROOT, "art", "era-concepts.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    build()
    print("ok")
