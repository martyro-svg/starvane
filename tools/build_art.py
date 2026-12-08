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
    o = -0.5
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
            gx, gy = rnd.uniform(-0.5, n - 0.5), rnd.uniform(-0.5, n - 0.5)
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
BUBBLE_H = {"cottage": 62, "cottage_red": 62, "workshop": 58, "windmill": 112, "scholar_tower": 128, "storehouse": 60,
            "manor": 82, "veg_garden": 30, "orchard": 52}
PRODUCES = {"cottage": ("gold", 120, 20), "cottage_red": ("gold", 180, 25), "workshop": ("supplies", 90, 20),
            "windmill": ("flour", 3, 20), "scholar_tower": ("knowledge", 1, 40), "manor": ("gold", 1200, 60),
            "veg_garden": ("vegetables", 4, 20), "orchard": ("fruit", 3, 25)}
CLICKABLE = {"town_hall", "cottage", "cottage_red", "workshop", "windmill", "farm_field", "storehouse", "scholar_tower",
             "well", "bonfire", "watchtower", "manor", "veg_garden", "orchard", "bakery", "order_board"}
LEVELS = {"town_hall": 2, "cottage": 2, "cottage_red": 3, "workshop": 2, "windmill": 1, "farm_field": 2, "storehouse": 1,
          "scholar_tower": 1, "well": 2, "bonfire": 1, "watchtower": 1, "manor": 1, "veg_garden": 1, "orchard": 1,
          "bakery": 1, "order_board": 1}
BUBBLE_ICON = {"gold": "coin", "supplies": "crate", "flour": "sack", "knowledge": "book", "vegetables": "veg", "fruit": "apple"}


def bubble(x, y, res, amt, respawn=20, bid=""):
    ic = BUBBLE_ICON[res]
    return (f'<g class="bubble" data-res="{res}" data-amt="{amt}" data-base="{amt}" data-bid="{bid}" data-respawn="{respawn}" transform="translate({x:.1f},{y:.1f})"><g class="b-in">'
            f'<path d="M0,10 L-7,-2 H7 Z" fill="#FFFFFF" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cy="-24" r="25" fill="#FFFFFF" stroke="{OUT}" stroke-width="3.4"/>'
            f'<circle cy="-24" r="19" fill="#E8F6FF"/>'
            f'<use href="#i-{ic}" x="-17" y="-41" width="34" height="34"/>'
            f'<path d="M-15,-38 Q-8,-46 2,-46" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/></g></g>')


def scene():
    body, _ = island(14)
    roads = [(5, 9), (5, 10), (5, 11), (6, 9), (7, 9), (8, 9), (8, 8), (8, 7), (8, 6), (8, 5), (8, 4), (8, 3),
             (4, 9), (3, 9), (3, 8), (3, 7), (3, 6), (3, 5), (3, 4), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3),
             (9, 7), (10, 7), (2, 6), (1, 6), (5, 12), (11, 7), (11, 6), (4, 12), (3, 12)]
    objs = [
        ("town_hall", 4, 4, 4, 4),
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
    for gx, gy in roads:
        body += B.road(gx, gy)
    objs.sort(key=lambda o: (o[1] + o[3] + o[2] + o[4], o[1]))
    bubbles = ""
    for i, (name, gx, gy, w, d) in enumerate(objs):
        art = B.CATALOG[name][0](gx, gy)
        if name in CLICKABLE:
            key = "cottage" if name == "cottage_red" else name
            body += f'<g class="bld" data-b="{key}" data-id="b{i}" data-lvl="{LEVELS[name]}">{art}</g>'
        else:
            body += art
        if name in PRODUCES:
            x, y = P(gx + w / 2, gy + d / 2, BUBBLE_H[name])
            res, amt, rsp = PRODUCES[name]
            bubbles += bubble(x, y, res, amt, rsp, f"b{i}")
    return body, bubbles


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
    "scholar_tower": {"res": "knowledge", "amt": 1, "cycle": "12 h", "cost": 1200},
    "well":          {"res": "happiness", "amt": 70, "cost": 300},
    "bonfire":       {"res": "happiness", "amt": 40, "cost": 150},
    "watchtower":    {"res": "happiness", "amt": 50, "cost": 450},
    "bakery":        {"res": None, "amt": 0, "cost": 900},
    "order_board":   {"res": None, "amt": 0, "cost": 0},
}


def build_preview():
    import ui
    iso.reset_defs()
    locales = {}
    for lang in ("en", "de", "es"):
        with open(os.path.join(ROOT, "locales", f"{lang}.json")) as f:
            locales[lang] = json.load(f)
    colony, bubbles = scene()
    nb = neighbour(-640, 60, 0.42)
    clouds_back = "".join(cloud(x, y, s, "cloud slow", op) for x, y, s, op in
                          ((-680, -320, 1.1, 0.95), (420, -400, 0.8, 0.9), (760, -160, 1.2, 0.95), (-420, -470, 0.6, 0.85), (60, -520, 0.7, 0.8)))
    cloud_sea = "".join(cloud(x, y, s, "cloud", 1.0) for x, y, s in
                        ((-760, 520, 2.2), (-430, 580, 2.6), (-80, 620, 2.4), (270, 570, 2.7), (620, 540, 2.2),
                         (920, 600, 2.4), (-1020, 600, 2.4), (-1300, 560, 2.4), (1250, 560, 2.4)))
    random.seed(11)
    stars = "".join(f'<circle cx="{random.uniform(-1400, 1400):.0f}" cy="{random.uniform(-900, 150):.0f}" '
                    f'r="{random.uniform(0.8, 2.3):.1f}" fill="#FFFFFF" class="twinkle" '
                    f'style="animation-delay:{random.uniform(0, 4):.1f}s"/>' for _ in range(220))
    fonts = (font_face("Lilita One", "lilita-one-latin-400-normal.woff2", 400)
             + font_face("Lilita One", "lilita-one-latin-ext-400-normal.woff2", 400)
             + font_face("Cinzel", "cinzel-latin-900-normal.woff2", 900))
    html = ui.HTML
    reps = {"%DEFS%": iso.defs(), "%COLONY%": colony, "%BUBBLES%": bubbles, "%NEIGHBOUR%": nb,
            "%CLOUDS_BACK%": clouds_back, "%CLOUD_SEA%": cloud_sea, "%STARS%": stars, "%FAR%": far_islands(),
            "%BIRDS%": birds() + ships(), "%AURORA%": aurora(), "%FONTS%": fonts, "%SPRITE%": ui.sprite(), "%PIP%": ui.PIP,
            "%LEVELSHIELD%": ui.LEVEL_SHIELD, "%LOCALES%": json.dumps(locales, ensure_ascii=False),
            "%BLDATA%": json.dumps(BLDATA)}
    for k, v in reps.items():
        html = html.replace(k, v)
    for name in ("coin", "crate", "gem", "hammer", "book", "ship", "people", "scroll", "pumpkin", "gift", "gear",
                 "shield", "market", "close", "globe", "moon", "sun", "sound", "barn", "bolt", "hinge", "vlock", "lock"):
        html = html.replace(f"%I_{name.upper()}%", ui.use(name))
    assert "%" + "I_" not in html
    with open(os.path.join(ART, "preview.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    export_assets()
    build_preview()
    print("ok")
