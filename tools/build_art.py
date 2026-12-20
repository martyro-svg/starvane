"""Builds Starvane art: one SVG per building + an animated preview scene (art/preview.html).

Run:  python3 tools/build_art.py
"""
import base64
import json
import math
import os
import random

import iso
from iso import P, PAL, OUT, shade, svg_doc, TW, TH, uid, poly, path, line, grad, fmt
import buildings as B
import age2_buildings  # noqa: F401  (registers Age II art in B.CATALOG)
import age3_buildings  # noqa: F401  (registers Age III art in B.CATALOG)
import age4_buildings  # noqa: F401  (registers Age IV art in B.CATALOG)
import callings_art
from callings_data import CALLINGS, RAW_PRICE, RAW_CYCLE, BUILD_COST, recipes as calling_recipes
B.CATALOG.update(callings_art.ART)
from decor import DECOR, EVENT_DECOR
for _k, _v in list(DECOR.items()) + list(EVENT_DECOR.items()):
    B.CATALOG[_k] = (_v[0], _v[1], _v[1], 40)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "art")
FONTS = os.path.join(ROOT, "tools", "fonts")
os.makedirs(os.path.join(ART, "buildings"), exist_ok=True)


# ------------------------------------------------------------ single assets
def export_assets():
    for name, (fn, w, d, hmax) in B.CATALOG.items():
        iso.reset_defs()
        body = fn(0, 0)
        minx, maxx = -d * TW / 2 - 16, w * TW / 2 + 30
        miny, maxy = -hmax, (w + d) * TH / 2 + 12
        with open(os.path.join(ART, "buildings", f"{name}.svg"), "w") as f:
            f.write(svg_doc(body, maxx - minx, maxy - miny, minx, miny, f"Starvane – {name}"))


# ------------------------------------------------------------ island
def island(n=12, seed=7, waterfall=True, detail=True):
    rnd = random.Random(seed)
    o = 0
    L, T, R, Bm = P(o, n + o), P(o, o), P(n + o, o), P(n + o, n + o)
    lip = 16
    s = ""
    # ---- cliff bands (stepped, chunky rock)
    K = 7
    band_h = 34 * n / 12
    cx = Bm[0]

    def edge_pts(depth, shrink, jag):
        pts = []
        for i in range(17):
            t = i / 16
            if t <= 0.5:
                ex, ey = L[0] + (Bm[0] - L[0]) * t * 2, L[1] + (Bm[1] - L[1]) * t * 2
            else:
                ex, ey = Bm[0] + (R[0] - Bm[0]) * (t - 0.5) * 2, Bm[1] + (R[1] - Bm[1]) * (t - 0.5) * 2
            x = cx + (ex - cx) * shrink + rnd.uniform(-jag, jag)
            y = ey + depth + rnd.uniform(-jag, jag) * 0.6
            y = max(y, Bm[1] - (Bm[1] - ey) * shrink + depth * 0.2) if shrink < 0.9 else y
            pts.append((x, y))
        return pts

    tops = []
    for k in range(K + 1):
        f = k / K
        shrink = 1 - 0.93 * (f ** 1.15)
        tops.append(edge_pts(lip + k * band_h * (0.7 + 0.5 * f), shrink, 6 if k else 0))
    cliff_cols = [PAL["cliff"], shade(PAL["cliff"], -0.08), PAL["cliff_dk"], shade(PAL["cliff_dk"], -0.1),
                  PAL["cliff_dkr"], shade(PAL["cliff_dkr"], -0.1), shade(PAL["cliff_dkr"], -0.2)]
    tip = (cx + rnd.uniform(-8, 8), tops[-1][8][1] + 60 * n / 12)
    for k in range(K):
        top, bot = tops[k], tops[k + 1]
        pts = top + ([tip] if k == K - 1 else bot[::-1])
        s += poly(pts, cliff_cols[k], OUT, 2)
        # highlight on band top + boulder cracks
        s += path("M" + " L".join("%.1f,%.1f" % (x, y + 3) for x, y in top[1:-1]), "none", "#FFFFFF", 1.6,
                  'opacity="0.22"')
        if detail:
            for _ in range(5):
                i = rnd.randint(1, 15)
                x, y = top[i]
                y2 = y + band_h * rnd.uniform(0.35, 0.7)
                s += line((x, y + 4), (x + rnd.uniform(-4, 4), y2), OUT, 1.2, 0.35)
    # glowing rune circuits carved into the rock (rune-tech touch)
    if detail:
        for k, (i0, i1) in ((1, (2, 6)), (2, (9, 13)), (3, (4, 8)), (1, (10, 14))):
            pts = [tops[k][i] for i in range(i0, i1 + 1)]
            d = "M" + " L".join("%.1f,%.1f" % (x, y + band_h * 0.45) for x, y in pts)
            s += path(d, "none", OUT, 4.4, 'opacity=".55"')
            s += path(d, "none", PAL["rune"], 2, 'class="rglow"')
            for x, y in pts[1:-1:2]:
                s += f'<circle cx="{x:.1f}" cy="{y + band_h * 0.45:.1f}" r="3.4" fill="{PAL["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    # glowing aether crystals in the rock
    if detail:
        for (t, k, sc) in ((5, 2, 1.0), (11, 3, 0.85), (7, 4, 0.75)):
            x, y = tops[k][t]
            y += band_h * 0.5
            s += (f'<g class="crystal" transform="translate({x:.1f},{y:.1f}) scale({sc})">'
                  f'<circle r="22" fill="#4FF3FF" opacity="0.35"/>'
                  f'<path d="M0,-18 L7,-2 L0,12 L-7,-2 Z" fill="#7FF7FF" stroke="{OUT}" stroke-width="1.6"/>'
                  f'<path d="M10,-8 L14,1 L10,9 L6,1 Z" fill="#B49BFF" stroke="{OUT}" stroke-width="1.4"/>'
                  f'<path d="M0,-18 L2,-2 L0,12" stroke="#FFFFFF" stroke-width="1.4" fill="none" opacity=".8"/></g>')
    # hanging roots / vines from the grass lip
    if detail:
        for t in (0.1, 0.22, 0.37, 0.58, 0.7, 0.86):
            i = int(t * 16)
            x, y = tops[0][i]
            ln = rnd.uniform(30, 70)
            s += path(f"M{x:.1f},{y:.1f} q{rnd.uniform(-8, 8):.1f},{ln * 0.5:.1f} {rnd.uniform(-6, 6):.1f},{ln:.1f}", "none",
                      PAL["leaf_dk"], 3, 'opacity="0.9"')
            s += f'<circle cx="{x + rnd.uniform(-3, 3):.1f}" cy="{y + ln * 0.6:.1f}" r="3" fill="{PAL["leaf"]}"/>'
    # ---- waterfall pouring out of a cave in the cliff
    if waterfall:
        x, y = tops[1][4]
        y -= 6
        s += path(f"M{x - 16:.1f},{y + 14:.1f} Q{x - 16:.1f},{y - 6:.1f} {x:.1f},{y - 8:.1f} Q{x + 16:.1f},{y - 6:.1f} {x + 16:.1f},{y + 14:.1f} Z",
                  "#2B1E16", OUT, 2)
        fall_h = 520
        s += (f'<path d="M{x - 11:.1f},{y + 4:.1f} L{x + 11:.1f},{y + 4:.1f} L{x + 19:.1f},{y + fall_h:.1f} L{x - 19:.1f},{y + fall_h:.1f} Z" '
              f'fill="{PAL["water"]}" stroke="{OUT}" stroke-width="2"/>')
        for k, dx in enumerate((-6, 0, 6)):
            s += (f'<line class="fall" x1="{x + dx:.1f}" y1="{y + 6:.1f}" x2="{x + dx * 1.7:.1f}" y2="{y + fall_h:.1f}" '
                  f'stroke="{PAL["water_lt"]}" stroke-width="{3 - k * 0.4:.1f}" stroke-dasharray="18 14" '
                  f'style="animation-delay:-{k * 0.3:.1f}s" stroke-linecap="round"/>')
        s += f'<ellipse cx="{x:.1f}" cy="{y + 8:.1f}" rx="14" ry="5" fill="#FFFFFF" opacity="0.8"/>'
    # ---- dirt lip under the grass
    s += poly([L, Bm, (Bm[0], Bm[1] + lip), (L[0], L[1] + lip)], grad(PAL["dirt"], "left"), OUT, 2)
    s += poly([Bm, R, (R[0], R[1] + lip), (Bm[0], Bm[1] + lip)], grad(PAL["dirt"], "right"), OUT, 2)
    # ---- grass top with soft overhang
    gid = uid("clip")
    top_pts = [T, R, Bm, L]
    s += f'<defs><clipPath id="{gid}"><polygon points="{fmt(top_pts)}"/></clipPath></defs>'
    s += poly(top_pts, grad(PAL["grass"], "top"), OUT, 2.2)
    s += f'<g clip-path="url(#{gid})">'
    if detail:
        for _ in range(int(n * n * 0.55)):
            gx, gy = rnd.uniform(0, n), rnd.uniform(0, n)
            x, y = P(gx, gy)
            col = rnd.choice([PAL["grass_dk"], PAL["grass_lt"], shade(PAL["grass"], -0.08)])
            s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rnd.uniform(14, 34):.1f}" ry="{rnd.uniform(6, 14):.1f}" fill="{col}" opacity="{rnd.uniform(0.25, 0.45):.2f}"/>'
    s += "</g>"
    # grassy overhang scallops along the front edges
    for a, b in ((L, Bm), (Bm, R)):
        d = f"M{a[0]:.1f},{a[1]:.1f}"
        steps = 14
        for i in range(1, steps + 1):
            t = i / steps
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            px, py = a[0] + (b[0] - a[0]) * (t - 0.5 / steps), a[1] + (b[1] - a[1]) * (t - 0.5 / steps)
            d += f" Q{px:.1f},{py + 9:.1f} {x:.1f},{y:.1f}"
        s += path(d + " Z", grad(PAL["grass_dk"], "left"), OUT, 1.8)
    # tufts & flowers
    if detail:
        for _ in range(int(n * n * 0.5)):
            gx, gy = rnd.uniform(0, n - 1), rnd.uniform(0, n - 1)
            x, y = P(gx, gy)
            s += path(f"M{x - 3:.1f},{y:.1f} L{x - 1:.1f},{y - 5:.1f} M{x:.1f},{y:.1f} L{x + 1:.1f},{y - 6:.1f} M{x + 3:.1f},{y:.1f} L{x + 3.5:.1f},{y - 4:.1f}",
                      "none", PAL["grass_dk"], 1.2)
        for _ in range(int(n * n * 0.18)):
            gx, gy = rnd.uniform(0, n - 1), rnd.uniform(0, n - 1)
            x, y = P(gx, gy)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{rnd.choice(["#FFFFFF", "#FFE15A", "#FF7AA2", "#B98CFF"])}"/>'
    return s, (L, T, R, Bm)


# ------------------------------------------------------------ scene
BUBBLE_H = {"coin_hoard": 78, "steel_depot": 62, "cottage": 62, "cottage_red": 62, "workshop": 58, "windmill": 112, "scholar_tower": 128, "storehouse": 60,
            "manor": 82, "veg_garden": 30, "orchard": 52, "apiary": 50, "sheep_pen": 34, "loom": 70, "glowcap_grove": 58, "rootbrew_still": 70, "weavers_hall": 70, "ore_drill": 82, "aether_smelter": 92, "runesmith": 70, "skyox_pasture": 46, "creamery": 72, "smokehouse": 86, "skywood_lumberyard": 82, "shieldwright": 72, "skyship_dock": 104, "crystal_mine": 66, "jewelers_hall": 118, "royal_meadhall": 76, "ember_pit": 66, "guild_foundry": 112, "clockwright": 132, "cloud_harvester": 136, "sailmakers_loft": 86, "skyship_yard": 104, "starbloom_garden": 46, "alchemist_tower": 168, "scriptorium": 120, "marble_quarry": 86, "royal_mason": 76, "court_workshop": 116, "aether_well": 70, "aether_refinery": 120, "transmuter": 110, "quicksilver_spring": 70, "runecircuit_lab": 110, "golem_foundry": 130, "storm_catcher": 190, "capacitor_hall": 115, "thunder_forge": 120, "prism_dunes": 70, "rune_glassworks": 115, "orrery_workshop": 140, "golden_hives": 120, "golden_meadery": 110, "rune_mint": 110, "pearl_nets": 70, "raider_hangar": 110, "corsair_arsenal": 95, "obsidian_quarry": 120, "citadel_works": 130, "dragonglass_lapidary": 100, "wyvern_aerie": 190, "saddlery": 95, "rider_barracks": 100, "dragon_nest": 70, "dragon_hatchery": 110, "dragonforge": 105, "crystal_garden": 90, "crystal_resonator": 130, "crystal_sanctum": 170}
PRODUCES = {"cottage": ("gold", 120, 20), "cottage_red": ("gold", 180, 25), "workshop": ("supplies", 90, 20),
            "windmill": ("flour", 3, 20), "scholar_tower": ("knowledge", 1, 40), "manor": ("gold", 1200, 60),
            "veg_garden": ("vegetables", 4, 20), "orchard": ("fruit", 3, 25), "apiary": ("honey", 2, 35), "sheep_pen": ("wool", 3, 35), "glowcap_grove": ("glowcaps", 3, 35), "ore_drill": ("starore", 3, 40), "skyox_pasture": ("volt_milk", 3, 45), "skywood_lumberyard": ("skytimber", 3, 45), "crystal_mine": ("aether_shard", 3, 50), "ember_pit": ("emberstone", 3, 50), "cloud_harvester": ("cloud_silk", 3, 55), "starbloom_garden": ("starbloom", 3, 55), "marble_quarry": ("skymarble", 3, 60), "aether_well": ("liquid_aether", 3, 60), "quicksilver_spring": ("quicksilver", 3, 60), "storm_catcher": ("storm_charge", 3, 65), "prism_dunes": ("prism_sand", 3, 65), "golden_hives": ("golden_honey", 3, 70), "pearl_nets": ("cloud_pearl", 3, 70), "obsidian_quarry": ("obsidian", 3, 75), "wyvern_aerie": ("wyvern_scale", 3, 80), "dragon_nest": ("dragonfire", 3, 85), "crystal_garden": ("star_crystal", 3, 90)}
# buildings that need a research topic first
REQ = {"apiary": "r_bees", "sheep_pen": "r_sheep", "loom": "r_spin",
       "glowcap_grove": "e2_glowcap", "rootbrew_still": "e2_brew", "weavers_hall": "e2_weave",
       "ore_drill": "e3_drill", "aether_smelter": "e3_smelt", "runesmith": "e3_smith",
       "skyox_pasture": "e4_pasture", "creamery": "e4_cream", "smokehouse": "e4_smoke",
       "skywood_lumberyard": "e5_lumber", "shieldwright": "e5_wright", "skyship_dock": "e5_dock",
       "crystal_mine": "e6_mine", "jewelers_hall": "e6_jewel", "royal_meadhall": "e6_mead", "ember_pit": "e7_pit", "guild_foundry": "e7_foundry", "clockwright": "e7_clock", "cloud_harvester": "e8_harvest", "sailmakers_loft": "e8_sails", "skyship_yard": "e8_yard", "starbloom_garden": "e9_bloom", "alchemist_tower": "e9_alchemy", "scriptorium": "e9_scribe", "marble_quarry": "e10_quarry", "royal_mason": "e10_mason", "court_workshop": "e10_court",
       "aether_well": "e11_well", "aether_refinery": "e11_refine", "transmuter": "e11_transmuter", "quicksilver_spring": "e12_spring", "runecircuit_lab": "e12_lab", "golem_foundry": "e12_golemworks", "storm_catcher": "e13_catcher", "capacitor_hall": "e13_capacitor", "thunder_forge": "e13_forge", "prism_dunes": "e14_sands", "rune_glassworks": "e14_glassworks", "orrery_workshop": "e14_orrery_ws", "golden_hives": "e15_hives", "golden_meadery": "e15_meadery", "rune_mint": "e15_mint",
       "pearl_nets": "e16_nets", "raider_hangar": "e16_hangar", "corsair_arsenal": "e16_arsenal", "obsidian_quarry": "e17_quarry", "citadel_works": "e17_works", "dragonglass_lapidary": "e17_lapidary", "wyvern_aerie": "e18_aerie", "saddlery": "e18_saddlery", "rider_barracks": "e18_barracks", "dragon_nest": "e19_nest", "dragon_hatchery": "e19_hatchery", "dragonforge": "e19_dforge", "crystal_garden": "e20_garden", "crystal_resonator": "e20_resonator", "crystal_sanctum": "e20_sanctum"}
CLICKABLE = {"town_hall", "cottage", "cottage_red", "workshop", "windmill", "farm_field", "storehouse", "coin_hoard", "steel_depot", "scholar_tower",
             "well", "bonfire", "watchtower", "manor", "veg_garden", "orchard", "bakery", "order_board", "trading_stall", "apiary", "sheep_pen", "loom", "glowcap_grove", "rootbrew_still", "weavers_hall", "ore_drill", "aether_smelter", "runesmith", "skyox_pasture", "creamery", "smokehouse", "skywood_lumberyard", "shieldwright", "skyship_dock", "crystal_mine", "jewelers_hall", "royal_meadhall", "ember_pit", "guild_foundry", "clockwright", "cloud_harvester", "sailmakers_loft", "skyship_yard", "starbloom_garden", "alchemist_tower", "scriptorium", "marble_quarry", "royal_mason", "court_workshop", "aether_well", "aether_refinery", "transmuter", "quicksilver_spring", "runecircuit_lab", "golem_foundry", "storm_catcher", "capacitor_hall", "thunder_forge", "prism_dunes", "rune_glassworks", "orrery_workshop", "golden_hives", "golden_meadery", "rune_mint", "pearl_nets", "raider_hangar", "corsair_arsenal", "obsidian_quarry", "citadel_works", "dragonglass_lapidary", "wyvern_aerie", "saddlery", "rider_barracks", "dragon_nest", "dragon_hatchery", "dragonforge", "crystal_garden", "crystal_resonator", "crystal_sanctum"}
LEVELS = {"town_hall": 2, "cottage": 2, "cottage_red": 3, "workshop": 2, "windmill": 1, "farm_field": 2, "storehouse": 1,
          "scholar_tower": 1, "well": 2, "bonfire": 1, "watchtower": 1, "manor": 1, "veg_garden": 1, "orchard": 1,
          "bakery": 1, "order_board": 1, "trading_stall": 1}
BUBBLE_ICON = {"gold": "coin", "supplies": "crate", "flour": "sack", "knowledge": "book", "vegetables": "veg", "fruit": "apple", "honey": "honey", "wool": "wool", "glowcaps": "shroom", "starore": "ore", "volt_milk": "milk", "skytimber": "timber", "aether_shard": "shard", "emberstone": "ember", "cloud_silk": "silk", "starbloom": "bloom", "skymarble": "marble", "liquid_aether": "laether", "quicksilver": "qsilver", "storm_charge": "charge", "prism_sand": "psand", "golden_honey": "ghoney", "cloud_pearl": "cpearl", "obsidian": "obsid", "wyvern_scale": "wscale", "dragonfire": "dfire", "star_crystal": "scrystal"}


def bubble(x, y, res, amt, respawn=20, bid=""):
    ic = BUBBLE_ICON[res]
    return (f'<g class="bubble" data-res="{res}" data-amt="{amt}" data-base="{amt}" data-bid="{bid}" data-respawn="{respawn}" transform="translate({x:.1f},{y:.1f})"><g class="b-in">'
            f'<path d="M0,10 L-7,-2 H7 Z" fill="#FFFFFF" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cy="-24" r="25" fill="#FFFFFF" stroke="{OUT}" stroke-width="3.4"/>'
            f'<circle cy="-24" r="19" fill="#E8F6FF"/>'
            f'<use href="#i-{ic}" x="-17" y="-41" width="34" height="34"/>'
            f'<path d="M-15,-38 Q-8,-46 2,-46" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')


LEGACY = {}
CHARM = {"runestone": 1, "pylon": 1, "well": 2, "bonfire": 1, "watchtower": 2}   # Village Charm of older decorations
# The Great Hall's art leaves its first tile row empty (the foundation starts one row in), so the hall only
# claims the 4x3 tiles under its foundation and its art is drawn one row back.
HALL_DY = 1
NATURAL = {"pine", "oak", "rock", "bush"}     # obstacles that can be cleared
ISLAND_N, OFF = 18, 2      # island size in tiles; the village sits 2 tiles in, leaving free land around it


def scene():
    body, _ = island(ISLAND_N)
    body = '<g id="plotsBack"></g>' + body + '<g id="plotsFront"></g>'
    roads = [(5, 9), (5, 10), (5, 11), (6, 9), (7, 9), (8, 9), (8, 8), (8, 7), (8, 6), (8, 5), (8, 4), (8, 3),
             (4, 9), (3, 9), (3, 8), (3, 7), (3, 6), (3, 5), (3, 4), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3),
             (9, 7), (10, 7), (2, 6), (1, 6), (5, 12), (11, 7), (11, 6), (4, 12), (3, 12)]
    objs = [
        ("town_hall", 4, 4, 4, 3),   # 4 wide, 3 deep: the ground under its foundation (art drawn one row back, see HALL_DY)
        ("cottage", 0.6, 3.2, 2, 2), ("scholar_tower", 0.6, 7.0, 2, 2), ("cottage", 4.2, 0.4, 2, 2),
        ("cottage_red", 9.0, 4.4, 2, 2),
        ("workshop", 9.1, 8.0, 2, 2), ("windmill", 9.4, 0.6, 2, 2), ("farm_field", 6.6, 0.4, 2, 2),
        ("storehouse", 6.0, 10.0, 2, 2), ("cottage_red", 0.6, 0.2, 2, 2),
        ("well", 6.0, 8.0, 1, 1), ("bonfire", 1.6, 9.8, 1, 1), ("watchtower", 10.8, 10.6, 1, 1),
        ("manor", 0.2, 11.5, 2, 2), ("bakery", 2.2, 10.6, 2, 2), ("order_board", 6.1, 12.3, 1, 1),
        ("veg_garden", 11.7, 3.4, 2, 2), ("orchard", 11.6, 8.4, 2, 2),
        ("pine", 2.4, 0.9, 1, 1), ("runestone", 0.2, 5.5, 1, 1), ("pylon", 7.0, 6.0, 1, 1), ("runestone", 10.0, 6.0, 1, 1),
        ("pylon", 2.2, 5.0, 1, 1), ("pine", 12.4, 0.6, 1, 1), ("pine", 12.6, 1.8, 1, 1),
        ("pine", 12.6, 12.4, 1, 1), ("pine", 8.6, 11.1, 1, 1), ("oak", 11.9, 5.7, 1, 1), ("oak", 7.2, 12.6, 1, 1),
        ("rock", 3.4, 12.8, 1, 1), ("rock", 12.8, 10.7, 1, 1), ("bush", 2.0, 2.5, 1, 1), ("bush", 7.6, 7.9, 1, 1),
        ("bush", 4.4, 2.6, 1, 1), ("rock", 6.3, 2.4, 1, 1), ("bush", 11.0, 9.4, 1, 1), ("pine", 9.6, 12.4, 1, 1),
    ]
    # free land around the village, with a few trees and rocks to clear later
    objs += [("trading_stall", -2.2, 5.6, 2, 2), ("pine", -1.4, 3.0, 1, 1), ("pine", -1.6, 13.0, 1, 1), ("oak", 4.0, -1.6, 1, 1), ("rock", 14.4, 2.0, 1, 1),
             ("pine", 14.6, 9.0, 1, 1), ("bush", 9.0, 14.5, 1, 1), ("pine", 13.0, 14.6, 1, 1), ("rock", -1.5, 8.0, 1, 1)]
    # Every object sits on whole tiles, like everything the player places, so buildings can stand flush side by side
    # and rows line up. A few spots are picked by hand so nothing lands on the road or on a neighbour.
    FIX = {("town_hall", 4, 4): (4, 5), ("cottage_red", 0.6, 0.2): (0, 0), ("bakery", 2.2, 10.6): (2, 10), ("bonfire", 1.6, 9.8): (1, 10),
           ("bush", 7.6, 7.9): (7, 8), ("bush", 4.4, 2.6): (4, 2), ("bush", 2.0, 2.5): (2, 2)}
    snapped = {}
    for n, gx, gy, w, d in objs:
        sx, sy = FIX.get((n, gx, gy), (int(gx + 0.5) if gx >= 0 else -int(-gx + 0.5), int(gy + 0.5) if gy >= 0 else -int(-gy + 0.5)))
        snapped[(n, gx + OFF, gy + OFF)] = (sx + OFF, sy + OFF)
    objs = [(n, gx + OFF, gy + OFF, w, d) for n, gx, gy, w, d in objs]
    roads = [(x + OFF, y + OFF) for x, y in roads]
    # roads are no longer baked into the island: they are the player's own paths (drawn and edited in the game)
    objs.sort(key=lambda o: (o[1] + o[3] + o[2] + (4 if o[0] == "town_hall" else o[4]), o[1]))   # the hall keeps its old place in this order (old "b<index>" saves)
    bubbles = ""
    # Stable ids (name + starting tile) so saves keep working when new objects are added to the island.
    sid = lambda name, gx, gy: f"s-{name}-{gx:g}-{gy:g}"
    # Saves made before stable ids used "b<index>" of the island without the Trading Stall: map them over.
    LEGACY.clear()
    for i, o in enumerate([o for o in objs if o[0] != "trading_stall"]):
        LEGACY[f"b{i}"] = sid(o[0], o[1], o[2])
    for i, (name, gx, gy, w, d) in enumerate(objs):
        oid = sid(name, gx, gy)              # the id keeps the original spot, so old saves still match
        gx, gy = snapped[(name, gx, gy)]
        gx, gy = max(gx, 0), max(gy, 0)      # the land starts at tile 0: nothing hangs over the edge
        art = B.CATALOG[name][0](gx, gy - HALL_DY, vane=False) if name == "town_hall" else B.CATALOG[name][0](gx, gy)
        pos = f'data-n="{name}" data-gx="{gx}" data-gy="{gy}" data-ax="{gx}" data-ay="{gy}" data-w="{w}" data-d="{d}"'
        if name in CLICKABLE:
            key = "cottage" if name == "cottage_red" else name
            body += f'<g class="obj bld" {pos} data-b="{key}" data-id="{oid}" data-lvl="{LEVELS[name]}" data-bh="{BUBBLE_H.get(name, 0)}">{art}</g>'
        else:
            nat = ' data-nat="1"' if name in NATURAL else ''
            body += f'<g class="obj" {pos} data-id="{oid}"{nat}>{art}</g>'
        if name in PRODUCES:
            x, y = P(gx + w / 2, gy + d / 2, BUBBLE_H[name])
            res, amt, rsp = PRODUCES[name]
            bubbles += bubble(x, y, res, amt, rsp, oid)
    return body, bubbles, roads


def neighbour(x, y, s):
    body2, _ = island(5, seed=3, waterfall=False, detail=False)
    body2 += B.road(2, 3) + B.road(2, 4) + B.cottage(0.4, 0.4) + B.pine(3.2, 0.6) + B.windmill(2.6, 2.4) + B.pine(0.3, 3.6)
    return (f'<g class="neighbour"><g transform="translate({x:.1f},{y:.1f}) scale({s})" opacity="0.92">{body2}'
            f'<g transform="translate(-10,-200)"><rect x="-130" y="-38" width="260" height="60" rx="30" fill="#1B2A4A" opacity="0.85" stroke="#FFFFFF" stroke-opacity=".5" stroke-width="3"/>'
            f'<text x="0" y="6" text-anchor="middle" font-size="34" fill="#FFFFFF" class="lbl" data-i18n="social.neighbour">Neighbour</text></g></g></g>')


def cloud(x, y, s=1.0, cls="cloud", op=1.0, night=False):
    blobs = [(-50, 8, 24), (-22, -8, 32), (16, -14, 36), (50, 0, 28), (0, 12, 30), (30, 12, 24)]
    g = f'<g class="{cls}" transform="translate({x:.1f},{y:.1f}) scale({s})" opacity="{op}">'
    for bx, by, r in blobs:
        g += f'<circle cx="{bx}" cy="{by + 6}" r="{r}" fill="#B9D7F2"/>'
    for bx, by, r in blobs:
        g += f'<circle cx="{bx - 2}" cy="{by}" r="{r}" fill="#FFFFFF"/>'
    g += f'<ellipse cx="-10" cy="-26" rx="16" ry="6" fill="#FFFFFF" opacity=".9"/>'
    return g + "</g>"


def far_islands():
    s = ""
    for x, y, sc, op in ((-760, 60, 0.9, 0.45), (820, -40, 0.7, 0.4), (-260, -260, 0.45, 0.35)):
        s += (f'<g transform="translate({x},{y}) scale({sc})" opacity="{op}">'
              f'<path d="M-120,0 L120,0 L80,40 L30,150 L-10,110 L-60,50 Z" fill="#7F93C9"/>'
              f'<path d="M-40,40 L-20,60 L10,50 L40,80" stroke="#4FF3FF" stroke-width="5" fill="none" opacity=".8"/>'
              f'<path d="M-120,0 Q0,-40 120,0 Q0,30 -120,0 Z" fill="#8DC2A0"/>'
              f'<path d="M-40,-12 L-30,-50 L-20,-12 Z M10,-14 L24,-62 L38,-14 Z" fill="#5F86B0"/>'
              f'<path d="M60,-6 L64,-40 L68,-6 Z" fill="#4FF3FF" opacity=".8"/></g>')
    return s


def aurora():
    s = ""
    for i, (y, col, op, amp) in enumerate(((-560, "#4FF3FF", 0.55, 60), (-500, "#7CFFB2", 0.45, 80), (-620, "#9D7BFF", 0.4, 50))):
        d = f"M-1600,{y}"
        for k in range(1, 9):
            x = -1600 + k * 400
            d += f" Q{x - 200},{y + (amp if k % 2 else -amp)} {x},{y}"
        s += (f'<path class="aur" style="animation-delay:-{i * 3}s" d="{d}" fill="none" stroke="{col}" stroke-width="{90 - i * 20}" '
              f'stroke-linecap="round" opacity="{op}" filter="url(#aurBlur)"/>')
    return f'<g class="aurora">{s}</g>'


def ships():
    return (f'<g class="ship1"><g class="hover">{B.sky_ship(-560, -250, 0.85)}</g></g>'
            f'<g class="ship2" opacity=".75"><g class="hover">{B.sky_ship(430, -330, 0.4)}</g></g>')


def birds():
    s = ""
    for i, (x, y) in enumerate(((-300, -330), (-270, -315), (-320, -305))):
        s += (f'<path class="bird" style="animation-delay:-{i * 0.2:.1f}s" d="M{x - 9},{y} Q{x - 4},{y - 6} {x},{y} Q{x + 4},{y - 6} {x + 9},{y}" '
              f'fill="none" stroke="#33405E" stroke-width="2.4" stroke-linecap="round"/>')
    return f'<g class="flock">{s}</g>'


def font_face(family, file, weight):
    p = os.path.join(FONTS, file)
    if not os.path.exists(p):
        return ""
    b64 = base64.b64encode(open(p, "rb").read()).decode()
    return (f"@font-face{{font-family:'{family}';font-weight:{weight};font-display:swap;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")


def icon(kind):
    o = OUT
    if kind == "build":
        return (f'<svg viewBox="0 0 40 40"><rect x="17" y="12" width="6" height="24" rx="2" fill="#C98B4E" stroke="{o}" stroke-width="2.4" transform="rotate(35 20 22)"/>'
                f'<rect x="6" y="6" width="22" height="11" rx="3" fill="#B7C1CF" stroke="{o}" stroke-width="2.4" transform="rotate(35 17 11)"/></svg>')
    if kind == "research":
        return (f'<svg viewBox="0 0 40 40"><path d="M6,10 Q14,6 20,10 Q26,6 34,10 L34,32 Q26,28 20,32 Q14,28 6,32 Z" fill="#F3E6C8" stroke="{o}" stroke-width="2.4"/>'
                f'<path d="M20,10 L20,32" stroke="{o}" stroke-width="2"/><path d="M27,4 l2,4 4,1 -4,2 -2,4 -2,-4 -4,-2 4,-1 z" fill="#FFC93C" stroke="{o}" stroke-width="1.4"/></svg>')
    if kind == "ship":
        return (f'<svg viewBox="0 0 40 40"><path d="M5,24 L35,24 L29,33 L11,33 Z" fill="#B97A45" stroke="{o}" stroke-width="2.4"/>'
                f'<path d="M20,5 L20,24" stroke="{o}" stroke-width="2.4"/><path d="M21,7 L32,20 L21,20 Z" fill="#FFFFFF" stroke="{o}" stroke-width="2"/>'
                f'<path d="M19,9 L10,20 L19,20 Z" fill="#2F63D6" stroke="{o}" stroke-width="2"/></svg>')
    if kind == "people":
        return (f'<svg viewBox="0 0 40 40"><circle cx="14" cy="13" r="6" fill="#F2C9A0" stroke="{o}" stroke-width="2.2"/>'
                f'<circle cx="27" cy="14" r="5.5" fill="#E3B48A" stroke="{o}" stroke-width="2.2"/>'
                f'<path d="M4,34 Q4,21 14,21 Q24,21 24,34 Z" fill="#2F63D6" stroke="{o}" stroke-width="2.2"/>'
                f'<path d="M20,34 Q20,22 27,22 Q36,22 36,34 Z" fill="#D8342F" stroke="{o}" stroke-width="2.2"/></svg>')
    if kind == "gem":
        return (f'<svg viewBox="0 0 40 40"><path d="M8,15 L14,7 L26,7 L32,15 L20,34 Z" fill="#B48CFF" stroke="{o}" stroke-width="2.4"/>'
                f'<path d="M8,15 L32,15 M14,7 L20,15 L26,7 M20,15 L20,34" stroke="{o}" stroke-width="1.4" opacity=".6"/>'
                f'<path d="M13,13 L16,9" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/></svg>')
    if kind == "gold":
        return (f'<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="15" fill="#FFC93C" stroke="{o}" stroke-width="2.6"/>'
                f'<circle cx="20" cy="20" r="10" fill="none" stroke="#D18A12" stroke-width="2"/>'
                f'<path d="M20,13 l2,5 5,.5 -4,3.5 1.3,5 -4.3,-2.7 -4.3,2.7 1.3,-5 -4,-3.5 5,-.5 z" fill="#FFF0A8"/></svg>')
    if kind == "supplies":
        return (f'<svg viewBox="0 0 40 40"><rect x="7" y="10" width="26" height="22" rx="3" fill="#C98B4E" stroke="{o}" stroke-width="2.6"/>'
                f'<path d="M7,17 L33,17 M7,25 L33,25" stroke="{o}" stroke-width="1.6" opacity=".6"/><path d="M10,12 L30,30 M30,12 L10,30" stroke="#8A5A2E" stroke-width="2.4"/></svg>')
    return ""


BLDATA = {
    "town_hall":     {"res": None, "amt": 0, "cost": 2500, "note": "notes.town_hall"},
    "cottage":       {"res": "gold", "amt": 120, "cycle": "1 h", "cost": 400, "note": "notes.fast"},
    "manor":         {"res": "gold", "amt": 1200, "cycle": "8 h", "cost": 3000, "note": "notes.slow_rich"},
    "workshop":      {"res": "supplies", "amt": 90, "cycle": "1 h", "cost": 500},
    "windmill":      {"res": "flour", "amt": 3, "cycle": "1 h", "cost": 800, "note": "notes.to_storage"},
    "veg_garden":    {"res": "vegetables", "amt": 4, "cycle": "2 h", "cost": 350, "note": "notes.to_storage"},
    "orchard":       {"res": "fruit", "amt": 3, "cycle": "3 h", "cost": 450, "note": "notes.to_storage"},
    "farm_field":    {"res": "flour", "amt": 2, "cycle": "1 h", "cost": 300, "note": "notes.feeds_windmill"},
    "storehouse":    {"res": None, "amt": 0, "cost": 600, "note": "notes.storehouse"},
    "coin_hoard":    {"res": None, "amt": 0, "cost": 800, "note": "notes.coin_hoard"},
    "steel_depot":   {"res": None, "amt": 0, "cost": 800, "note": "notes.steel_depot"},
    "apiary":        {"res": "honey", "amt": 2, "cycle": "2 h", "cost": 900, "note": "notes.to_storage"},
    "sheep_pen":     {"res": "wool", "amt": 3, "cycle": "2 h", "cost": 1100, "note": "notes.to_storage"},
    "loom":          {"res": None, "amt": 0, "cost": 1600, "note": "notes.loom"},
    "glowcap_grove": {"res": "glowcaps", "amt": 3, "cycle": "2 h", "cost": 2200, "note": "notes.to_storage"},
    "rootbrew_still": {"res": None, "amt": 0, "cost": 3200, "note": "notes.loom"},
    "weavers_hall":  {"res": None, "amt": 0, "cost": 3600, "note": "notes.loom"},
    "ore_drill":     {"res": "starore", "amt": 3, "cycle": "2 h", "cost": 6500, "note": "notes.to_storage"},
    "aether_smelter": {"res": None, "amt": 0, "cost": 8000, "note": "notes.loom"},
    "runesmith":     {"res": None, "amt": 0, "cost": 9500, "note": "notes.loom"},
    "skyox_pasture": {"res": "volt_milk", "amt": 3, "cycle": "2 h", "cost": 15000, "note": "notes.to_storage"},
    "creamery":      {"res": None, "amt": 0, "cost": 18000, "note": "notes.loom"},
    "smokehouse":    {"res": None, "amt": 0, "cost": 21000, "note": "notes.loom"},
    "skywood_lumberyard": {"res": "skytimber", "amt": 3, "cycle": "2 h", "cost": 32000, "note": "notes.to_storage"},
    "shieldwright":  {"res": None, "amt": 0, "cost": 38000, "note": "notes.loom"},
    "skyship_dock":  {"res": None, "amt": 0, "cost": 45000, "note": "notes.loom"},
    "crystal_mine": {"res": "aether_shard", "amt": 3, "cycle": "2 h", "cost": 60000, "note": "notes.to_storage"},
    "jewelers_hall": {"res": None, "amt": 0, "cost": 70000, "note": "notes.loom"},
    "royal_meadhall": {"res": None, "amt": 0, "cost": 75000, "note": "notes.loom"},
    "ember_pit": {"res": "emberstone", "amt": 3, "cycle": "2 h", "cost": 95000, "note": "notes.to_storage"},
    "guild_foundry": {"res": None, "amt": 0, "cost": 110000, "note": "notes.loom"},
    "clockwright": {"res": None, "amt": 0, "cost": 120000, "note": "notes.loom"},
    "cloud_harvester": {"res": "cloud_silk", "amt": 3, "cycle": "2 h", "cost": 140000, "note": "notes.to_storage"},
    "sailmakers_loft": {"res": None, "amt": 0, "cost": 155000, "note": "notes.loom"},
    "skyship_yard": {"res": None, "amt": 0, "cost": 175000, "note": "notes.loom"},
    "starbloom_garden": {"res": "starbloom", "amt": 3, "cycle": "2 h", "cost": 200000, "note": "notes.to_storage"},
    "alchemist_tower": {"res": None, "amt": 0, "cost": 220000, "note": "notes.loom"},
    "scriptorium": {"res": None, "amt": 0, "cost": 240000, "note": "notes.loom"},
    "marble_quarry": {"res": "skymarble", "amt": 3, "cycle": "2 h", "cost": 280000, "note": "notes.to_storage"},
    "royal_mason": {"res": None, "amt": 0, "cost": 300000, "note": "notes.loom"},
    "court_workshop": {"res": None, "amt": 0, "cost": 330000, "note": "notes.loom"},
    "aether_well": {"res": "liquid_aether", "amt": 3, "cycle": "2 h", "cost": 450000, "note": "notes.to_storage"},
    "aether_refinery": {"res": None, "amt": 0, "cost": 500000, "note": "notes.loom"},
    "transmuter": {"res": None, "amt": 0, "cost": 550000, "note": "notes.loom"},
    "quicksilver_spring": {"res": "quicksilver", "amt": 3, "cycle": "2 h", "cost": 600000, "note": "notes.to_storage"},
    "runecircuit_lab": {"res": None, "amt": 0, "cost": 680000, "note": "notes.loom"},
    "golem_foundry": {"res": None, "amt": 0, "cost": 750000, "note": "notes.loom"},
    "storm_catcher": {"res": "storm_charge", "amt": 3, "cycle": "2 h", "cost": 850000, "note": "notes.to_storage"},
    "capacitor_hall": {"res": None, "amt": 0, "cost": 950000, "note": "notes.loom"},
    "thunder_forge": {"res": None, "amt": 0, "cost": 1050000, "note": "notes.loom"},
    "prism_dunes": {"res": "prism_sand", "amt": 3, "cycle": "2 h", "cost": 1200000, "note": "notes.to_storage"},
    "rune_glassworks": {"res": None, "amt": 0, "cost": 1320000, "note": "notes.loom"},
    "orrery_workshop": {"res": None, "amt": 0, "cost": 1450000, "note": "notes.loom"},
    "golden_hives": {"res": "golden_honey", "amt": 3, "cycle": "2 h", "cost": 1600000, "note": "notes.to_storage"},
    "golden_meadery": {"res": None, "amt": 0, "cost": 1800000, "note": "notes.loom"},
    "rune_mint": {"res": None, "amt": 0, "cost": 2000000, "note": "notes.loom"},
    "pearl_nets": {"res": "cloud_pearl", "amt": 3, "cycle": "2 h", "cost": 2300000, "note": "notes.to_storage"},
    "raider_hangar": {"res": None, "amt": 0, "cost": 2500000, "note": "notes.loom"},
    "corsair_arsenal": {"res": None, "amt": 0, "cost": 2700000, "note": "notes.loom"},
    "obsidian_quarry": {"res": "obsidian", "amt": 3, "cycle": "2 h", "cost": 3000000, "note": "notes.to_storage"},
    "citadel_works": {"res": None, "amt": 0, "cost": 3200000, "note": "notes.loom"},
    "dragonglass_lapidary": {"res": None, "amt": 0, "cost": 3400000, "note": "notes.loom"},
    "wyvern_aerie": {"res": "wyvern_scale", "amt": 3, "cycle": "2 h", "cost": 3700000, "note": "notes.to_storage"},
    "saddlery": {"res": None, "amt": 0, "cost": 3900000, "note": "notes.loom"},
    "rider_barracks": {"res": None, "amt": 0, "cost": 4100000, "note": "notes.loom"},
    "dragon_nest": {"res": "dragonfire", "amt": 3, "cycle": "2 h", "cost": 4500000, "note": "notes.to_storage"},
    "dragon_hatchery": {"res": None, "amt": 0, "cost": 4750000, "note": "notes.loom"},
    "dragonforge": {"res": None, "amt": 0, "cost": 5000000, "note": "notes.loom"},
    "crystal_garden": {"res": "star_crystal", "amt": 3, "cycle": "2 h", "cost": 5400000, "note": "notes.to_storage"},
    "crystal_resonator": {"res": None, "amt": 0, "cost": 5700000, "note": "notes.loom"},
    "crystal_sanctum": {"res": None, "amt": 0, "cost": 6000000, "note": "notes.loom"},
    "scholar_tower": {"res": "knowledge", "amt": 1, "cycle": "12 h", "cost": 1200},
    "well":          {"res": "happiness", "amt": 70, "cost": 300},
    "bonfire":       {"res": "happiness", "amt": 40, "cost": 150},
    "watchtower":    {"res": "happiness", "amt": 50, "cost": 450},
    "bakery":        {"res": None, "amt": 0, "cost": 900},
    "order_board":   {"res": None, "amt": 0, "cost": 0},
    "trading_stall": {"res": None, "amt": 0, "cost": 1500, "note": "notes.stall"},
}


# Build menu: key, art, tab, size, Runecoin, Starsteel, build seconds (demo), max owned per Great Hall step 1/2/3, produces
BUILD = [
    ("cottage", "cottage", "homes", 2, 400, 0, 10, [4, 5, 6]),
    ("manor", "manor", "homes", 2, 3000, 200, 40, [1, 2, 2]),
    ("workshop", "workshop", "producers", 2, 500, 0, 20, [1, 2, 2]),
    ("farm_field", "farm_field", "producers", 2, 300, 0, 10, [1, 2, 3]),
    ("windmill", "windmill", "producers", 2, 800, 100, 30, [1, 1, 2]),
    ("veg_garden", "veg_garden", "producers", 2, 350, 0, 15, [1, 2, 2]),
    ("orchard", "orchard", "producers", 2, 450, 0, 20, [1, 1, 2]),
    ("apiary", "apiary", "producers", 2, 900, 120, 40, [1, 2, 2]),
    ("sheep_pen", "sheep_pen", "producers", 2, 1100, 150, 45, [1, 2, 2]),
    ("loom", "loom", "producers", 2, 1600, 250, 60, [1, 1, 1]),
    ("glowcap_grove", "glowcap_grove", "producers", 2, 2200, 300, 60, [1, 1, 1]),
    ("rootbrew_still", "rootbrew_still", "producers", 2, 3200, 450, 90, [1, 1, 1]),
    ("weavers_hall", "weavers_hall", "producers", 2, 3600, 500, 90, [1, 1, 1]),
    ("ore_drill", "ore_drill", "producers", 2, 6500, 800, 120, [1, 1, 1]),
    ("aether_smelter", "aether_smelter", "producers", 2, 8000, 1000, 150, [1, 1, 1]),
    ("runesmith", "runesmith", "producers", 2, 9500, 1200, 180, [1, 1, 1]),
    ("skyox_pasture", "skyox_pasture", "producers", 2, 15000, 1800, 200, [1, 1, 1]),
    ("creamery", "creamery", "producers", 2, 18000, 2200, 240, [1, 1, 1]),
    ("smokehouse", "smokehouse", "producers", 2, 21000, 2600, 270, [1, 1, 1]),
    ("skywood_lumberyard", "skywood_lumberyard", "producers", 2, 32000, 4000, 300, [1, 1, 1]),
    ("shieldwright", "shieldwright", "producers", 2, 38000, 4800, 340, [1, 1, 1]),
    ("skyship_dock", "skyship_dock", "producers", 2, 45000, 5600, 380, [1, 1, 1]),
    ("crystal_mine", "crystal_mine", "producers", 2, 60000, 7000, 420, [1, 1, 1]),
    ("jewelers_hall", "jewelers_hall", "producers", 2, 70000, 8000, 480, [1, 1, 1]),
    ("royal_meadhall", "royal_meadhall", "producers", 2, 75000, 8500, 500, [1, 1, 1]),
    ("ember_pit", "ember_pit", "producers", 2, 95000, 11000, 540, [1, 1, 1]),
    ("guild_foundry", "guild_foundry", "producers", 2, 110000, 12500, 600, [1, 1, 1]),
    ("clockwright", "clockwright", "producers", 2, 120000, 14000, 640, [1, 1, 1]),
    ("cloud_harvester", "cloud_harvester", "producers", 2, 140000, 16000, 660, [1, 1, 1]),
    ("sailmakers_loft", "sailmakers_loft", "producers", 2, 155000, 18000, 700, [1, 1, 1]),
    ("skyship_yard", "skyship_yard", "producers", 2, 175000, 20000, 760, [1, 1, 1]),
    ("starbloom_garden", "starbloom_garden", "producers", 2, 200000, 23000, 780, [1, 1, 1]),
    ("alchemist_tower", "alchemist_tower", "producers", 2, 220000, 25000, 820, [1, 1, 1]),
    ("scriptorium", "scriptorium", "producers", 2, 240000, 27000, 860, [1, 1, 1]),
    ("marble_quarry", "marble_quarry", "producers", 2, 280000, 31000, 880, [1, 1, 1]),
    ("royal_mason", "royal_mason", "producers", 2, 300000, 34000, 920, [1, 1, 1]),
    ("court_workshop", "court_workshop", "producers", 2, 330000, 37000, 960, [1, 1, 1]),
    ("aether_well", "aether_well", "producers", 2, 450000, 48000, 1000, [1, 1, 1]),
    ("aether_refinery", "aether_refinery", "producers", 2, 500000, 53000, 1040, [1, 1, 1]),
    ("transmuter", "transmuter", "producers", 2, 550000, 58000, 1080, [1, 1, 1]),
    ("quicksilver_spring", "quicksilver_spring", "producers", 2, 600000, 64000, 1100, [1, 1, 1]),
    ("runecircuit_lab", "runecircuit_lab", "producers", 2, 680000, 72000, 1140, [1, 1, 1]),
    ("golem_foundry", "golem_foundry", "producers", 2, 750000, 80000, 1180, [1, 1, 1]),
    ("storm_catcher", "storm_catcher", "producers", 2, 850000, 90000, 1200, [1, 1, 1]),
    ("capacitor_hall", "capacitor_hall", "producers", 2, 950000, 100000, 1240, [1, 1, 1]),
    ("thunder_forge", "thunder_forge", "producers", 2, 1050000, 110000, 1280, [1, 1, 1]),
    ("prism_dunes", "prism_dunes", "producers", 2, 1200000, 125000, 1300, [1, 1, 1]),
    ("rune_glassworks", "rune_glassworks", "producers", 2, 1320000, 138000, 1340, [1, 1, 1]),
    ("orrery_workshop", "orrery_workshop", "producers", 2, 1450000, 150000, 1380, [1, 1, 1]),
    ("golden_hives", "golden_hives", "producers", 2, 1600000, 165000, 1400, [1, 1, 1]),
    ("golden_meadery", "golden_meadery", "producers", 2, 1800000, 185000, 1440, [1, 1, 1]),
    ("rune_mint", "rune_mint", "producers", 2, 2000000, 205000, 1480, [1, 1, 1]),
    ("pearl_nets", "pearl_nets", "producers", 2, 2300000, 230000, 1500, [1, 1, 1]),
    ("raider_hangar", "raider_hangar", "producers", 2, 2500000, 250000, 1540, [1, 1, 1]),
    ("corsair_arsenal", "corsair_arsenal", "producers", 2, 2700000, 270000, 1580, [1, 1, 1]),
    ("obsidian_quarry", "obsidian_quarry", "producers", 2, 3000000, 300000, 1600, [1, 1, 1]),
    ("citadel_works", "citadel_works", "producers", 2, 3200000, 320000, 1640, [1, 1, 1]),
    ("dragonglass_lapidary", "dragonglass_lapidary", "producers", 2, 3400000, 340000, 1680, [1, 1, 1]),
    ("wyvern_aerie", "wyvern_aerie", "producers", 2, 3700000, 370000, 1700, [1, 1, 1]),
    ("saddlery", "saddlery", "producers", 2, 3900000, 390000, 1740, [1, 1, 1]),
    ("rider_barracks", "rider_barracks", "producers", 2, 4100000, 410000, 1780, [1, 1, 1]),
    ("dragon_nest", "dragon_nest", "producers", 2, 4500000, 450000, 1800, [1, 1, 1]),
    ("dragon_hatchery", "dragon_hatchery", "producers", 2, 4750000, 475000, 1840, [1, 1, 1]),
    ("dragonforge", "dragonforge", "producers", 2, 5000000, 500000, 1880, [1, 1, 1]),
    ("crystal_garden", "crystal_garden", "producers", 2, 5400000, 540000, 1900, [1, 1, 1]),
    ("crystal_resonator", "crystal_resonator", "producers", 2, 5700000, 570000, 1940, [1, 1, 1]),
    ("crystal_sanctum", "crystal_sanctum", "producers", 2, 6000000, 600000, 1980, [1, 1, 1]),
    ("well", "well", "happiness", 1, 300, 0, 10, [1, 2, 2]),
    ("bonfire", "bonfire", "happiness", 1, 150, 0, 8, [1, 2, 3]),
    ("watchtower", "watchtower", "happiness", 1, 450, 50, 15, [1, 1, 2]),
    ("storehouse", "storehouse", "storage", 2, 600, 100, 30, [1, 1, 2]),
    ("coin_hoard", "coin_hoard", "storage", 2, 800, 150, 40, [1, 1, 1]),
    ("steel_depot", "steel_depot", "storage", 2, 800, 150, 40, [1, 1, 1]),
    ("runestone", "runestone", "decor", 1, 200, 0, 5, [2, 4, 6]),
    ("pylon", "pylon", "decor", 1, 350, 50, 8, [2, 3, 4]),
    ("pine", "pine", "decor", 1, 50, 0, 3, [6, 8, 10]),
    ("oak", "oak", "decor", 1, 60, 0, 3, [6, 8, 10]),
] + [(k, k, "decor", v[1], v[2], v[3], v[4], v[5]) for k, v in DECOR.items()] + [(k, k, "decor", v[1], 0, 0, 1, [99, 99, 99]) for k, v in EVENT_DECOR.items()] + [
]


def terrain():
    """Fills and obstacle art the game needs to draw land plots and new obstacles."""
    fills = {"grass": grad(PAL["grass"], "top"), "grass_c": PAL["grass"], "grass_dk": grad(PAL["grass_dk"], "left"),
             "dirtL": grad(PAL["dirt"], "left"), "dirtR": grad(PAL["dirt"], "right"),
             "cliff": grad(PAL["cliff"], "left"), "cliffR": grad(PAL["cliff_dk"], "right"), "cliffD": PAL["cliff_dkr"],
             "tuft": PAL["grass_dk"], "out": OUT}
    obst = {k: B.CATALOG[k][0](0, 0) for k in ("pine", "oak", "rock", "bush")}
    return fills, obst


def _add_callings():
    """The Calling buildings: per class and Age a producer ("farm") and a workshop ("lab")."""
    for ck, Cl in CALLINGS.items():
        for a, A in enumerate(Cl["ages"]):
            first = a * 5 + 1
            for kind, (gold, sup, secs) in zip(("farm", "lab"), BUILD_COST[a]):
                k = callings_art.key(ck, a, kind)
                BUILD.append((k, k, "calling", 2, gold, sup, secs, [1, 1, 1]))
                REQ[k] = f"e{first}_calling"
                CLICKABLE.add(k)
                BUBBLE_H[k] = 85 if kind == "farm" else 105
                if kind == "farm":
                    PRODUCES[k] = (A["raw"][0], 3, RAW_CYCLE[a])
                    BUBBLE_ICON[A["raw"][0]] = "c_" + A["raw"][0]
                    BLDATA[k] = {"res": A["raw"][0], "amt": 3, "cycle": "2 h", "cost": gold, "note": "notes.to_storage"}
                else:
                    BLDATA[k] = {"res": None, "amt": 0, "cost": gold, "note": "notes.loom"}


def calling_data():
    """Everything the game needs to know about the Callings, as JSON (names live in the locale files)."""
    out = {"classes": {}, "recipes": [], "goods": {}}
    for ck, Cl in CALLINGS.items():
        ages = []
        for a, A in enumerate(Cl["ages"]):
            raw = A["raw"][0]
            out["goods"][raw] = {"cls": ck, "era": a * 5 + 1, "raw": 1, "price": RAW_PRICE[a]}
            for k, g in enumerate(A["goods"]):
                out["goods"][g[0]] = {"cls": ck, "era": a * 5 + k + 1, "raw": 0}
            ages.append({"raw": raw, "farm": callings_art.key(ck, a, "farm"), "lab": callings_art.key(ck, a, "lab"), "st": f"cl_{ck}_{a + 1}",
                         "goods": [g[0] for g in A["goods"]]})
        out["classes"][ck] = {"col": Cl["col"], "dark": Cl["dark"], "verb": Cl["verb"], "ages": ages}
    for ck, a, era, g, need, t in calling_recipes():
        out["recipes"].append({"out": g, "need": need, "t": t, "st": f"cl_{ck}_{a + 1}", "req": f"e{era}_calling"})
    return out


def build_catalog():
    if not any(b[0].startswith("cl_") for b in BUILD):
        _add_callings()
    out = []
    for key, art, tab, size, gold, sup, secs, lim in BUILD:
        prod = PRODUCES.get(key)
        out.append({"key": key, "art": B.CATALOG[art][0](0, 0), "tab": tab, "w": size, "d": size, "gold": gold, "sup": sup,
                    "t": secs, "lim": lim, "req": REQ.get(key), "click": key in CLICKABLE, "bh": BUBBLE_H.get(key, 0),
                    "prod": {"res": prod[0], "amt": prod[1], "rsp": prod[2]} if prod else None,
                    "charm": DECOR[key][6] if key in DECOR else EVENT_DECOR[key][2] if key in EVENT_DECOR else CHARM.get(key, 0), "era": DECOR[key][7] if key in DECOR else None, "ev": key in EVENT_DECOR,
                    "cls": key.split("_")[1] if key.startswith("cl_") else None})
    tpl = {res: bubble(0, 0, res, 0, 20, "") for res in BUBBLE_ICON}
    return out, tpl


def story_scenes(pip, a2, a3, a4):
    import sys
    import story
    return "".join(story.scenes(sys.modules[__name__], pip, a2, a3, a4))


def story_keyart(pip):
    import sys
    import story
    art = story.keyart(sys.modules[__name__], pip)
    assert not story.PROBLEMS, "story buildings misplaced:\n" + "\n".join(story.PROBLEMS)   # every building must stand on its island
    return art


def build_preview():
    import ui
    iso.reset_defs()
    locales = {}
    for lang in ("en", "de", "es"):
        with open(os.path.join(ROOT, "locales", f"{lang}.json")) as f:
            locales[lang] = json.load(f)
    colony, bubbles, roads = scene()
    cat, tpl = build_catalog()
    import age2
    import age3
    import age4
    hy = lambda k: -HALL_DY if k == "town_hall" else 0
    ageart = {2: {k: {"art": fn(0, hy(k), vane=False) if k == "town_hall" else fn(0, 0), "bh": bh} for k, (fn, bh) in age2.AGE2.items()},
              3: {k: {"art": fn(0, hy(k)), "bh": bh} for k, (fn, bh) in age3.AGE3.items()},
              4: {k: {"art": fn(0, hy(k)), "bh": bh} for k, (fn, bh) in age4.AGE4.items()}}
    tfill, obst = terrain()
    nb = neighbour(-640, 60, 0.42)
    clouds_back = "".join(cloud(x, y, s, "cloud slow", op) for x, y, s, op in
                          ((-680, -320, 1.1, 0.95), (420, -400, 0.8, 0.9), (760, -160, 1.2, 0.95), (-420, -470, 0.6, 0.85), (60, -520, 0.7, 0.8)))
    cloud_sea = "".join(cloud(x, y, s, "cloud", 1.0) for x, y, s in
                        ((-760, 520, 2.2), (-430, 580, 2.6), (-80, 620, 2.4), (270, 570, 2.7), (620, 540, 2.2),
                         (920, 600, 2.4), (-1020, 600, 2.4), (-1300, 560, 2.4), (1250, 560, 2.4)))
    random.seed(11)
    # stars twinkle in 3 groups (one animation each) instead of 220 separate animations
    groups = ["", "", ""]
    for k in range(220):
        groups[k % 3] += (f'<circle cx="{random.uniform(-1400, 1400):.0f}" cy="{random.uniform(-900, 150):.0f}" '
                          f'r="{random.uniform(0.8, 2.3):.1f}" fill="#FFFFFF"/>')
    stars = "".join(f'<g class="twinkle" style="animation-delay:{k * 0.8:.1f}s">{g}</g>' for k, g in enumerate(groups))
    fonts = (font_face("Lilita One", "lilita-one-latin-400-normal.woff2", 400)
             + font_face("Lilita One", "lilita-one-latin-ext-400-normal.woff2", 400)
             + font_face("Cinzel", "cinzel-latin-900-normal.woff2", 900)
             + font_face("Nunito", "nunito-latin-800-normal.woff2", 800)
             + font_face("Nunito", "nunito-latin-900-normal.woff2", 900))
    html = ui.HTML
    sp_body, _ = island(6, seed=3, waterfall=True, detail=True)
    splash = sp_body + B.CATALOG["town_hall"][0](1, 1) + B.CATALOG["pine"][0](0.1, 4.6) + B.CATALOG["pine"][0](4.8, 0.2) + B.CATALOG["oak"][0](5, 4.6)
    trailer = story_scenes(ui.PIP, age2.AGE2, age3.AGE3, age4.AGE4)   # before iso.defs(): the scenes add gradients
    keyart = story_keyart(ui.PIP)
    reps = {"%SPLASHART%": splash, "%DEFS%": iso.defs(), "%COLONY%": colony, "%BUBBLES%": bubbles, "%NEIGHBOUR%": nb,
            "%CLOUDS_BACK%": clouds_back, "%CLOUD_SEA%": cloud_sea, "%STARS%": stars, "%FAR%": far_islands(),
            "%BIRDS%": birds() + ships(), "%AURORA%": aurora(), "%FONTS%": fonts, "%SPRITE%": ui.sprite(), "%PIP%": ui.PIP,
            "%LEVELSHIELD%": ui.LEVEL_SHIELD, "%LOCALES%": json.dumps(locales, ensure_ascii=False),
            "%BLDATA%": json.dumps(BLDATA), "%BUILD%": json.dumps(cat), "%CALLINGS%": json.dumps(calling_data()), "%BUBTPL%": json.dumps(tpl), "%ROADS%": json.dumps(roads), "%LEGACY%": json.dumps(LEGACY), "%TERRAIN%": json.dumps(tfill), "%OBST%": json.dumps(obst), "%ISLAND_N%": str(ISLAND_N), "%AGEART%": json.dumps(ageart), "%TRAILER_SCENES%": trailer, "%KEYART%": keyart}
    for k, v in reps.items():
        html = html.replace(k, v)
    for name in ("coin", "crate", "gem", "hammer", "book", "ship", "people", "scroll", "pumpkin", "gift", "gear",
                 "shield", "market", "close", "expand", "globe", "moon", "sun", "sound", "barn", "bolt", "hinge", "vlock", "lock", "star"):
        html = html.replace(f"%I_{name.upper()}%", ui.use(name))
    assert "%" + "I_" not in html
    with open(os.path.join(ART, "preview.html"), "w") as f:
        f.write(html)
    # the game also lives at the site root, so starvane.<domain>/ opens it directly
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    export_assets()
    build_preview()
    print("ok")
