"""Decorations: small pieces players place for looks and Village Charm (a little extra Runecoin).
Each Age adds its own set: wood and runestone (Age I), marble and gold (Age II), starsteel and crystal (Age III)."""
from iso import PAL, OUT, P, poly, line, path, grad, shade, wall_box, cylinder, ellipse_r, ground_shadow, crystal, rune_glyph, Face, rune_strip

C = PAL


def _shadow(x, y, rx=14, ry=5.5):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="#1E3A12" opacity=".25"/>'


def flower_bed(gx=0, gy=0):
    """Round bed of skybloom flowers in a stone ring."""
    x, y = P(gx + 0.5, gy + 0.5)
    s = _shadow(x, y + 2, 22, 9)
    s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="21" ry="10" fill="{C["stone_dk"]}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 2:.1f}" rx="21" ry="10" fill="{C["stone"]}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y - 3:.1f}" rx="16" ry="7" fill="#6B4A2E"/>'
    cols = ["#FF6B8A", "#FFD23F", "#9D7BFF", "#4FF3FF", "#FF8A2A", "#FF6B8A", "#FFFFFF"]
    pts = [(-10, -4), (-4, -7), (3, -6), (10, -4), (-7, 0), (1, -1), (7, 0)]
    for (dx, dy), c in zip(pts, cols):
        fx, fy = x + dx, y + dy - 6
        s += line((fx, fy + 6), (fx, fy), C["leaf_dk"], 1.6)
        s += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="3.4" fill="{c}" stroke="{OUT}" stroke-width="1.1"/><circle cx="{fx:.1f}" cy="{fy:.1f}" r="1.1" fill="#FFF6C8"/>'
    return s


def rune_lantern(gx=0, gy=0):
    """Iron lamppost holding a rune crystal that lights up at night."""
    x, y = P(gx + 0.5, gy + 0.5)
    s = _shadow(x, y, 9, 3.5)
    s += f'<rect x="{x - 5:.1f}" y="{y - 6:.1f}" width="10" height="6" rx="1.5" fill="{C["slate_st"]}" stroke="{OUT}" stroke-width="1.5"/>'
    s += line((x, y - 6), (x, y - 50), OUT, 5) + line((x, y - 6), (x, y - 50), C["steel_dk"], 2.6)
    s += path(f"M{x:.1f},{y - 44:.1f} q8,-2 10,-8", "none", OUT, 2.4)
    s += f'<path d="M{x - 7:.1f},{y - 50:.1f} h14 l-3,-14 h-8 Z" fill="{C["steel"]}" stroke="{OUT}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 57:.1f}" r="14" fill="{C["rune"]}" opacity=".25" class="rwin"/>'
    s += f'<path d="M{x:.1f},{y - 63:.1f} l4,6 -4,6 -4,-6 Z" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.2" class="rglow"/>'
    s += f'<path d="M{x - 8:.1f},{y - 64:.1f} h16 l-8,-7 Z" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="1.6" stroke-linejoin="round"/>'
    return s


def viking_statue(gx=0, gy=0):
    """Stone statue of a clan hero leaning on a rune axe."""
    s = ground_shadow(gx + 0.12, gy + 0.12, 0.76, 0.76)
    s += wall_box(gx + 0.2, gy + 0.2, 0.6, 0.6, 12, "stone", C["slate_st"], seed=77)
    x, y = P(gx + 0.5, gy + 0.5, 12)
    st, dk = "#C3C8D0", "#8C929C"
    s += f'<path d="M{x - 6:.1f},{y:.1f} l1,-14 h10 l1,14 Z" fill="{dk}" stroke="{OUT}" stroke-width="1.6"/>'           # legs
    s += f'<path d="M{x - 10:.1f},{y - 12:.1f} q0,-18 10,-20 q10,2 10,20 Z" fill="{st}" stroke="{OUT}" stroke-width="1.8"/>'  # cloak/body
    s += f'<path d="M{x + 4:.1f},{y - 30:.1f} q6,6 6,18 l-4,0 q0,-10 -4,-14 Z" fill="#000" opacity=".15"/>'
    s += f'<circle cx="{x:.1f}" cy="{y - 37:.1f}" r="6.5" fill="{st}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<path d="M{x - 4:.1f},{y - 34:.1f} q4,10 8,0 Z" fill="{dk}" stroke="{OUT}" stroke-width="1.2"/>'                # beard
    s += f'<path d="M{x - 7:.1f},{y - 38:.1f} a7,7 0 0 1 14,0 Z" fill="{dk}" stroke="{OUT}" stroke-width="1.6"/>'           # helmet
    s += path(f"M{x - 6:.1f},{y - 41:.1f} q-6,-2 -6,-9 M{x + 6:.1f},{y - 41:.1f} q6,-2 6,-9", "none", "#F3E7C9", 2.4)
    s += line((x + 12, y + 1), (x + 12, y - 30), OUT, 4.4) + line((x + 12, y + 1), (x + 12, y - 30), "#9C7A5A", 2.2)  # axe haft
    s += f'<path d="M{x + 12:.1f},{y - 30:.1f} q10,-2 12,8 q-6,-2 -12,2 Z" fill="{st}" stroke="{OUT}" stroke-width="1.6"/>'
    s += rune_glyph(x + 17, y - 26, 2, 0.5)
    return s


def dragon_prow(gx=0, gy=0):
    """A longship's carved dragon head, raised on a timber stand."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    x, y = P(gx + 0.5, gy + 0.5)
    s += f'<path d="M{x - 14:.1f},{y:.1f} l6,-10 h16 l6,10 Z" fill="{C["timber"]}" stroke="{OUT}" stroke-width="1.6"/>'
    neck = f"M{x - 6:.1f},{y - 10:.1f} C{x - 12:.1f},{y - 30:.1f} {x + 10:.1f},{y - 36:.1f} {x + 2:.1f},{y - 56:.1f} L{x + 10:.1f},{y - 58:.1f} C{x + 20:.1f},{y - 36:.1f} {x:.1f},{y - 28:.1f} {x + 8:.1f},{y - 10:.1f} Z"
    s += path(neck, grad(C["wood"], "left"), OUT, 1.8)
    s += f'<path d="M{x + 1:.1f},{y - 58:.1f} l-10,-6 q4,-6 14,-4 l12,6 -6,4 Z" fill="{C["wood"]}" stroke="{OUT}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<path d="M{x + 2:.1f},{y - 66:.1f} l-4,-8 6,5 2,-8 3,9 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.2"/>'
    s += f'<circle cx="{x + 7:.1f}" cy="{y - 63:.1f}" r="1.8" fill="{C["rune"]}" class="rglow"/>'
    for k in range(3):
        yy = y - 18 - k * 12
        s += f'<path d="M{x - 2 + k * 2:.1f},{yy:.1f} l-5,-3 1,6 Z" fill="{C["banner_r"]}" stroke="{OUT}" stroke-width="1"/>'
    return s


def _fountain(gx, gy, rim, rim_dk, water, top):
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    cx, cy = gx + 1, gy + 1
    s += cylinder(cx, cy, 0.85, 10, rim, mat="stone", cap=False, seed=12)
    x, y = P(cx, cy, 10)
    rx, ry = ellipse_r(0.85)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{rim_dk}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<ellipse cx="{x:.1f}" cy="{y + 1:.1f}" rx="{rx * 0.84:.1f}" ry="{ry * 0.8:.1f}" fill="{water}"/>'
    s += f'<ellipse cx="{x - 10:.1f}" cy="{y - 1:.1f}" rx="{rx * 0.3:.1f}" ry="{ry * 0.18:.1f}" fill="#fff" opacity=".45"/>'
    s += cylinder(cx, cy, 0.16, 30, rim, mat="stone", cap=True, z=8, seed=13)
    px, py = P(cx, cy, 38)
    s += f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="16" ry="6" fill="{rim}" stroke="{OUT}" stroke-width="1.6"/><ellipse cx="{px:.1f}" cy="{py:.1f}" rx="12" ry="4" fill="{water}"/>'
    s += (f'<g class="spray"><path d="M{px:.1f},{py - 2:.1f} q-10,-12 -20,10 M{px:.1f},{py - 2:.1f} q10,-12 20,10 M{px:.1f},{py - 2:.1f} q-4,-14 -10,14 M{px:.1f},{py - 2:.1f} q4,-14 10,14" '
          f'stroke="{water}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".9"/></g>')
    s += top(px, py)
    return s


def rune_fountain(gx=0, gy=0):
    return _fountain(gx, gy, C["slate_st"], "#6E7886", C["rune"], lambda x, y: crystal(x, y - 22, 0.7))


def gold_obelisk(gx=0, gy=0):
    """White marble obelisk with gold bands and a sapphire tip."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    s += wall_box(gx + 0.18, gy + 0.18, 0.64, 0.64, 8, "plain", "#EDE6D6", seed=3)
    s += wall_box(gx + 0.3, gy + 0.3, 0.4, 0.4, 56, "plain", "#F7F3EA", z=8, seed=4)
    for z in (20, 46):
        a, b, c = P(gx + 0.3, gy + 0.7, 8 + z), P(gx + 0.7, gy + 0.7, 8 + z), P(gx + 0.7, gy + 0.3, 8 + z)
        s += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" stroke="{OUT}" stroke-width="5" fill="none"/><path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" stroke="{C["gold"]}" stroke-width="3" fill="none"/>'
    t = P(gx + 0.5, gy + 0.5, 64)
    base = [P(gx + 0.3, gy + 0.7, 64), P(gx + 0.7, gy + 0.7, 64), P(gx + 0.7, gy + 0.3, 64)]
    s += poly([base[0], base[1], (t[0], t[1] - 16)], C["gold"]) + poly([base[1], base[2], (t[0], t[1] - 16)], C["gold_dk"])
    s += f'<path d="M{t[0]:.1f},{t[1] - 26:.1f} l5,8 -5,8 -5,-8 Z" fill="#4C8DFF" stroke="{OUT}" stroke-width="1.4"/>'
    mx, my = P(gx + 0.7, gy + 0.5, 34)
    s += f'<path d="M{mx - 4:.1f},{my:.1f} l3,-6 3,6 -3,6 Z" fill="#4C8DFF" stroke="{OUT}" stroke-width="1"/>'
    return s


def topiary(gx=0, gy=0):
    """Clipped hedge spheres in a gold-trimmed marble planter."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    s += wall_box(gx + 0.25, gy + 0.25, 0.5, 0.5, 14, "plain", "#EDE6D6", seed=5)
    a, b, c = P(gx + 0.25, gy + 0.75, 12), P(gx + 0.75, gy + 0.75, 12), P(gx + 0.75, gy + 0.25, 12)
    s += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f}" stroke="{C["gold"]}" stroke-width="2.4" fill="none"/>'
    x, y = P(gx + 0.5, gy + 0.5, 14)
    s += line((x, y), (x, y - 40), OUT, 4) + line((x, y), (x, y - 40), C["timber"], 2)
    for r, yy in ((12, -12), (9, -32), (6, -46)):
        s += f'<circle cx="{x:.1f}" cy="{y + yy:.1f}" r="{r}" fill="{C["leaf"]}" stroke="{OUT}" stroke-width="1.8"/><circle cx="{x - r * 0.35:.1f}" cy="{y + yy - r * 0.35:.1f}" r="{r * 0.35:.1f}" fill="#7FD45E"/>'
    s += f'<circle cx="{x + 4:.1f}" cy="{y - 14:.1f}" r="1.8" fill="#FF6B8A"/><circle cx="{x - 3:.1f}" cy="{y - 34:.1f}" r="1.6" fill="#FFD23F"/>'
    return s


def royal_fountain(gx=0, gy=0):
    def top(x, y):
        return (f'<path d="M{x - 7:.1f},{y - 2:.1f} l2,-12 5,6 5,-6 2,12 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.4"/>'
                f'<circle cx="{x:.1f}" cy="{y - 10:.1f}" r="2.2" fill="#D8342F"/>')
    return _fountain(gx, gy, "#F2EDE2", "#CFC6B2", "#6FC8FF", top)


def crystal_tree(gx=0, gy=0):
    """A tree grown from starsteel with glowing crystal leaves."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    x, y = P(gx + 0.5, gy + 0.5)
    s += f'<path d="M{x - 5:.1f},{y:.1f} q2,-20 -6,-34 M{x + 4:.1f},{y:.1f} q-2,-22 8,-36 M{x:.1f},{y:.1f} v-44" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M{x - 5:.1f},{y:.1f} q2,-20 -6,-34 M{x + 4:.1f},{y:.1f} q-2,-22 8,-36 M{x:.1f},{y:.1f} v-44" stroke="{C["steel_lt"]}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    for dx, dy, sc, c in ((-12, -38, 0.6, "#9FF7FF"), (12, -40, 0.62, "#B79CFF"), (0, -52, 0.75, "#4FF3FF"), (-6, -26, 0.45, "#B79CFF"), (8, -24, 0.42, "#9FF7FF")):
        s += f'<g class="crystal">{crystal(x + dx, y + dy, sc, c, "")}</g>'
    return s


def star_fountain(gx=0, gy=0):
    def top(x, y):
        return (f'<g class="hover"><circle cx="{x:.1f}" cy="{y - 26:.1f}" r="12" fill="#4FF3FF" opacity=".25"/>'
                f'<path d="M{x:.1f},{y - 40:.1f} l4,10 10,4 -10,4 -4,10 -4,-10 -10,-4 10,-4 Z" fill="#E6FDFF" stroke="{OUT}" stroke-width="1.4"/></g>'
                f'<ellipse cx="{x:.1f}" cy="{y - 8:.1f}" rx="20" ry="6" fill="none" stroke="{C["rune"]}" stroke-width="2" stroke-dasharray="5 4" class="rglow"/>')
    return _fountain(gx, gy, "#8C97AA", "#4A5566", "#4FF3FF", top)


# key: (art, size, gold, sup, build secs, limits, charm, era it unlocks)
DECOR = {
    "flower_bed":    (flower_bed, 1, 120, 0, 3, [4, 6, 8], 1, 1),
    "rune_lantern":  (rune_lantern, 1, 220, 20, 4, [4, 6, 8], 1, 1),
    "viking_statue": (viking_statue, 1, 2500, 300, 30, [1, 2, 3], 3, 3),
    "rune_fountain": (rune_fountain, 2, 6000, 800, 60, [1, 1, 2], 5, 4),
    "dragon_prow":   (dragon_prow, 1, 9000, 1200, 60, [1, 2, 2], 4, 5),
    "gold_obelisk":  (gold_obelisk, 1, 40000, 5000, 120, [1, 2, 3], 4, 6),
    "topiary":       (topiary, 1, 30000, 3000, 60, [2, 3, 4], 3, 7),
    "royal_fountain": (royal_fountain, 2, 120000, 15000, 300, [1, 1, 2], 8, 9),
    "crystal_tree":  (crystal_tree, 1, 600000, 60000, 600, [1, 2, 3], 6, 11),
    "star_fountain": (star_fountain, 2, 2500000, 250000, 1200, [1, 1, 2], 12, 14),
}


# ---------- event-only decorations (bought with event tokens) ----------
def yule_tree(gx=0, gy=0):
    """A snowy pine dressed for the Yule festival: rune lights, red baubles and a gold star."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 0.8, 0.8)
    x, y = P(gx + 0.5, gy + 0.5)
    s += f'<rect x="{x - 4:.1f}" y="{y - 10:.1f}" width="8" height="10" fill="{C["timber"]}" stroke="{OUT}" stroke-width="1.6"/>'
    for i, (w, h, yy) in enumerate(((26, 22, -8), (21, 20, -24), (15, 18, -38))):
        s += f'<path d="M{x - w:.1f},{y + yy:.1f} L{x:.1f},{y + yy - h - 6:.1f} L{x + w:.1f},{y + yy:.1f} Q{x:.1f},{y + yy + 5:.1f} {x - w:.1f},{y + yy:.1f} Z" fill="{C["leaf_dk"]}" stroke="{OUT}" stroke-width="1.8" stroke-linejoin="round"/>'
        s += f'<path d="M{x - w + 3:.1f},{y + yy - 1:.1f} Q{x:.1f},{y + yy + 3:.1f} {x + w - 3:.1f},{y + yy - 1:.1f} L{x + w - 7:.1f},{y + yy - 5:.1f} Q{x:.1f},{y + yy - 1:.1f} {x - w + 7:.1f},{y + yy - 5:.1f} Z" fill="#FFFFFF" opacity=".9"/>'
    for dx, dy, c in ((-14, -14, "#D8342F"), (10, -18, "#4FF3FF"), (-6, -30, "#FFD23F"), (8, -34, "#D8342F"), (-2, -46, "#4FF3FF"), (16, -10, "#FFD23F")):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="2.8" fill="{c}" stroke="{OUT}" stroke-width="1" class="{"rglow" if c == "#4FF3FF" else ""}"/>'
    s += f'<path d="M{x:.1f},{y - 72:.1f} l3,7 7,1 -5,5 1,7 -6,-3 -6,3 1,-7 -5,-5 7,-1 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    s += f'<rect x="{x + 10:.1f}" y="{y - 8:.1f}" width="10" height="8" fill="#2F63D6" stroke="{OUT}" stroke-width="1.4"/><path d="M{x + 15:.1f},{y - 8:.1f} v8 M{x + 10:.1f},{y - 4:.1f} h10" stroke="{C["gold"]}" stroke-width="1.6"/>'
    return s


def rune_arch(gx=0, gy=0):
    """Two standing stones joined by a floating lintel, runes glowing between them."""
    s = ground_shadow(gx + 0.05, gy + 0.05, 0.9, 0.9)
    s += wall_box(gx + 0.08, gy + 0.35, 0.28, 0.3, 46, "stone", C["slate_st"], seed=21)
    s += wall_box(gx + 0.64, gy + 0.35, 0.28, 0.3, 46, "stone", C["slate_st"], seed=22)
    a, b = P(gx + 0.22, gy + 0.5, 52), P(gx + 0.78, gy + 0.5, 52)
    s += f'<path d="M{a[0] - 10:.1f},{a[1] - 2:.1f} L{b[0] + 10:.1f},{b[1] - 2:.1f} L{b[0] + 8:.1f},{b[1] - 12:.1f} L{a[0] - 8:.1f},{a[1] - 12:.1f} Z" fill="{C["stone"]}" stroke="{OUT}" stroke-width="1.8" stroke-linejoin="round"/>'
    m = P(gx + 0.5, gy + 0.5, 26)
    s += f'<ellipse cx="{m[0]:.1f}" cy="{m[1]:.1f}" rx="12" ry="18" fill="{C["rune"]}" opacity=".28" class="rwin"/>'
    s += rune_glyph(m[0], m[1] - 2, 5, 0.9) + rune_glyph(a[0], a[1] - 7, 3, 0.6) + rune_glyph(b[0], b[1] - 7, 1, 0.6)
    return s


def regatta_trophy(gx=0, gy=0):
    """The golden Sky Regatta cup on a plinth, with a little sail on top."""
    s = ground_shadow(gx + 0.15, gy + 0.15, 0.7, 0.7)
    s += wall_box(gx + 0.22, gy + 0.22, 0.56, 0.56, 16, "plain", "#2F63D6", seed=7)
    x, y = P(gx + 0.5, gy + 0.5, 16)
    s += f'<path d="M{x - 6:.1f},{y:.1f} h12 l-2,-6 h-8 Z" fill="{C["gold_dk"]}" stroke="{OUT}" stroke-width="1.4"/>'
    s += line((x, y - 6), (x, y - 14), OUT, 5) + line((x, y - 6), (x, y - 14), C["gold"], 3)
    s += f'<path d="M{x - 14:.1f},{y - 34:.1f} h28 q0,20 -14,20 q-14,0 -14,-20 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.8"/>'
    s += path(f"M{x - 14:.1f},{y - 30:.1f} q-9,0 -7,8 q2,5 9,2 M{x + 14:.1f},{y - 30:.1f} q9,0 7,8 q-2,5 -9,2", "none", OUT, 2.2)
    s += f'<path d="M{x - 9:.1f},{y - 31:.1f} q2,10 7,12" stroke="#FFF6C8" stroke-width="2" fill="none"/>'
    s += line((x, y - 34), (x, y - 58), OUT, 2.6)
    s += f'<path d="M{x + 1:.1f},{y - 57:.1f} q12,6 2,18 Z" fill="#F4F1EA" stroke="{OUT}" stroke-width="1.4"/><path d="M{x:.1f},{y - 58:.1f} l-8,3 8,3 Z" fill="#D8342F" stroke="{OUT}" stroke-width="1"/>'
    return s


def anvil_monument(gx=0, gy=0):
    """A giant rune anvil on a stone block, its hammer resting on top and embers glowing."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 0.8, 0.8)
    s += wall_box(gx + 0.18, gy + 0.18, 0.64, 0.64, 14, "stone", C["slate_st"], seed=31)
    x, y = P(gx + 0.5, gy + 0.5, 14)
    s += f'<path d="M{x - 8:.1f},{y:.1f} h16 l-3,-10 h-10 Z" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{x - 22:.1f},{y - 20:.1f} q4,-2 10,-2 h26 l6,4 -6,6 h-26 q-6,0 -10,-8 Z" fill="{C["steel"]}" stroke="{OUT}" stroke-width="1.8" stroke-linejoin="round"/>'
    s += f'<path d="M{x - 10:.1f},{y - 12:.1f} h18 l-3,4 h-12 Z" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="1.4"/>'
    s += rune_glyph(x + 4, y - 17, 4, 0.6)
    s += line((x - 4, y - 24), (x + 14, y - 40), OUT, 4.6) + line((x - 4, y - 24), (x + 14, y - 40), C["timber"], 2.6)
    s += f'<rect x="{x + 8:.1f}" y="{y - 50:.1f}" width="14" height="9" rx="2" fill="{C["steel"]}" stroke="{OUT}" stroke-width="1.6" transform="rotate(-40 {x + 15:.1f} {y - 45:.1f})"/>'
    for dx, dy in ((-16, -28), (-8, -34), (2, -30)):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="2" fill="#FF8A2A" class="rglow"/>'
    return s


# ---- invite rewards: decorations you can only get by bringing friends to Starvane
def _raven(x, y, flip=1, s_=1.0):
    k = flip * s_
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({k:.2f},{s_:.2f})">'
            f'<path d="M-7,0 q-2,-9 6,-11 q7,-1 9,5 l6,1 -6,2 q-1,6 -9,5 Z" fill="#2A2440" stroke="{OUT}" stroke-width="1.4" stroke-linejoin="round"/>'
            f'<path d="M-6,-3 q-6,4 -9,10 q6,-1 10,-5 Z" fill="#1E1A30" stroke="{OUT}" stroke-width="1.2"/>'
            f'<circle cx="4" cy="-7" r="1.3" fill="#4FF3FF"/><path d="M-1,0 v4 M3,0 v4" stroke="#E8B23A" stroke-width="1.4"/></g>')


def raven_stone(gx=0, gy=0):
    """The Raven Stone: a friendship runestone with Odin's two ravens on top. Invite reward."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 0.8, 0.8)
    x, y = P(gx + 0.5, gy + 0.5)
    for dx, dy, c in ((-16, 2, "#FF6B8A"), (14, 4, "#FFD23F"), (-6, 8, "#9D7BFF"), (8, 9, "#FFFFFF")):
        s += f'<circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="2.6" fill="{c}" stroke="{OUT}" stroke-width=".9"/>'
    slab = f"M{x - 13:.1f},{y + 2:.1f} L{x - 15:.1f},{y - 34:.1f} Q{x - 12:.1f},{y - 52:.1f} {x:.1f},{y - 54:.1f} Q{x + 13:.1f},{y - 52:.1f} {x + 15:.1f},{y - 34:.1f} L{x + 13:.1f},{y + 2:.1f} Z"
    s += path(slab, grad("#9AA3B4", "left"), OUT, 2)
    s += f'<path d="M{x + 4:.1f},{y - 52:.1f} Q{x + 13:.1f},{y - 50:.1f} {x + 15:.1f},{y - 34:.1f} L{x + 13:.1f},{y + 2:.1f} L{x + 6:.1f},{y + 2:.1f} Z" fill="#000" opacity=".14"/>'
    s += f'<path d="M{x - 7:.1f},{y - 40:.1f} q7,-8 14,0 q-1,9 -7,14 q-6,-5 -7,-14 Z" fill="none" stroke="{C["rune"]}" stroke-width="2.2" class="rglow"/>'
    s += rune_glyph(x - 4, y - 14, 2, 0.55) + rune_glyph(x + 4, y - 8, 5, 0.5)
    s += _raven(x - 7, y - 52, -1, 1.05) + _raven(x + 8, y - 54, 1, 1.0)
    return s


def golden_longship(gx=0, gy=0):
    """A gilded longship raised on timber trestles, sail up. Invite reward for five friends."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    a, b = P(gx + 0.35, gy + 1.65), P(gx + 1.65, gy + 0.35)
    for (px, py) in (a, b, P(gx + 1, gy + 1)):
        s += f'<path d="M{px - 8:.1f},{py:.1f} l4,-16 h8 l4,16 Z" fill="{C["timber"]}" stroke="{OUT}" stroke-width="1.5"/>'
    (ax, ay), (bx, by) = a, b
    ay -= 16; by -= 16
    hull = (f"M{ax - 18:.1f},{ay - 18:.1f} Q{ax - 6:.1f},{ay + 4:.1f} {(ax + bx) / 2:.1f},{(ay + by) / 2 + 6:.1f} "
            f"Q{bx + 6:.1f},{by + 4:.1f} {bx + 18:.1f},{by - 18:.1f} Q{(ax + bx) / 2:.1f},{(ay + by) / 2 - 6:.1f} {ax - 18:.1f},{ay - 18:.1f} Z")
    s += path(hull, grad(C["gold"], "left"), OUT, 2.2)
    mid = ((ax + bx) / 2, (ay + by) / 2)
    s += f'<path d="M{ax - 10:.1f},{ay - 10:.1f} Q{mid[0]:.1f},{mid[1] + 2:.1f} {bx + 10:.1f},{by - 10:.1f}" fill="none" stroke="#FFF6C8" stroke-width="2" opacity=".8"/>'
    for t in (0.2, 0.35, 0.5, 0.65, 0.8):
        cx, cy = ax + (bx - ax) * t, ay + (by - ay) * t - 2
        col = ("#D8342F", "#2F63D6", "#F4F1EA", "#D8342F", "#2F63D6")[int(t * 5) % 5]
        s += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{col}" stroke="{OUT}" stroke-width="1.3"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.6" fill="{C["gold"]}"/>'
    s += f'<path d="M{ax - 18:.1f},{ay - 18:.1f} q-10,-10 -4,-22 q8,2 6,10" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.8"/>'
    s += f'<path d="M{bx + 18:.1f},{by - 18:.1f} q10,-8 6,-20 q-8,0 -8,8" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.8"/>'
    mx, my = mid
    s += line((mx, my - 2), (mx, my - 70), OUT, 4.4) + line((mx, my - 2), (mx, my - 70), C["timber"], 2.4)
    sail = f"M{mx - 24:.1f},{my - 64:.1f} L{mx + 24:.1f},{my - 64:.1f} Q{mx + 28:.1f},{my - 40:.1f} {mx + 24:.1f},{my - 18:.1f} L{mx - 24:.1f},{my - 18:.1f} Q{mx - 28:.1f},{my - 40:.1f} {mx - 24:.1f},{my - 64:.1f} Z"
    s += path(sail, "#F4F1EA", OUT, 2)
    for k in (-16, 0, 16):
        s += f'<rect x="{mx + k - 4:.1f}" y="{my - 63:.1f}" width="8" height="44" fill="#D8342F" opacity=".9"/>'
    s += path(sail, "none", OUT, 2)
    s += f'<path d="M{mx:.1f},{my - 50:.1f} l4,8 9,1 -7,6 2,9 -8,-5 -8,5 2,-9 -7,-6 9,-1 Z" fill="{C["gold"]}" stroke="{OUT}" stroke-width="1.2"/>'
    return s


def bifrost_arch(gx=0, gy=0):
    """Bifröst, the rainbow bridge, arching between two rune pillars. Invite reward for ten friends."""
    s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
    s += wall_box(gx + 0.15, gy + 0.75, 0.4, 0.5, 40, "stone", C["slate_st"], seed=41)
    s += wall_box(gx + 1.45, gy + 0.75, 0.4, 0.5, 40, "stone", C["slate_st"], seed=42)
    a, b = P(gx + 0.35, gy + 1.0, 44), P(gx + 1.65, gy + 1.0, 44)
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    r = abs(b[0] - a[0]) / 2
    for k, col in enumerate(("#FF5A5A", "#FF9F3A", "#FFE04A", "#5FD068", "#4FB8FF", "#8B6BFF")):
        rr = r + 10 - k * 4
        s += f'<path d="M{cx - rr:.1f},{cy:.1f} A{rr:.1f},{rr * 0.95:.1f} 0 0 1 {cx + rr:.1f},{cy:.1f}" fill="none" stroke="{col}" stroke-width="4.4"/>'
    s += f'<path d="M{cx - r - 12:.1f},{cy:.1f} A{r + 12:.1f},{(r + 12) * 0.95:.1f} 0 0 1 {cx + r + 12:.1f},{cy:.1f}" fill="none" stroke="{OUT}" stroke-width="1.6"/>'
    s += f'<path d="M{cx - r + 10:.1f},{cy:.1f} A{r - 10:.1f},{(r - 10) * 0.95:.1f} 0 0 1 {cx + r - 10:.1f},{cy:.1f}" fill="none" stroke="{OUT}" stroke-width="1.6"/>'
    for (px, py) in (a, b):
        s += rune_glyph(px, py + 14, 3, 0.6)
        s += f'<circle cx="{px:.1f}" cy="{py - 4:.1f}" r="5" fill="{C["rune"]}" stroke="{OUT}" stroke-width="1.4" class="rglow"/>'
    for dx, dy in ((-20, -r - 6), (16, -r - 14), (0, -r - 24)):
        s += f'<path d="M{cx + dx:.1f},{cy + dy - 5:.1f} l1.6,3.4 3.4,1.6 -3.4,1.6 -1.6,3.4 -1.6,-3.4 -3.4,-1.6 3.4,-1.6 Z" fill="#FFF6C8" class="twinkle"/>'
    return s


# key: (art, size, charm)  — placed from the decorations tab once bought in an event shop
EVENT_DECOR = {"yule_tree": (yule_tree, 1, 6), "rune_arch": (rune_arch, 1, 6), "regatta_trophy": (regatta_trophy, 1, 6), "anvil_monument": (anvil_monument, 1, 6),
               "raven_stone": (raven_stone, 1, 12), "golden_longship": (golden_longship, 2, 25), "bifrost_arch": (bifrost_arch, 2, 40)}
