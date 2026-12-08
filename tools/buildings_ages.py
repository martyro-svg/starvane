"""Age variants of the key buildings (I–V): how each one evolves from timber-and-turf to moon-silver star-tech."""
import math

from iso import (PAL, OUT, P, Face, poly, line, path, grad, shade, wall_box, roof_gable, cylinder, cone_roof, arched_window,
                 door, ground_shadow, ellipse_r, rune_strip, rune_glyph, crystal, round_shield)
import buildings as B

# Material palette per age. Age I is the base palette.
AGE_PAL = {
    1: {},
    2: {"shingle": "#55627E", "slate_st": "#A3ACBA", "dtimber": "#5B3A26"},
    3: {"steel": "#6F7F96", "dtimber": "#3E3842", "slate_st": "#8F99AB"},
    4: {"steel": "#5A6A8E", "dtimber": "#363B57", "slate_st": "#9AA6C4", "turf": "#5FC9A0", "rune": "#7DF9FF"},
    5: {"steel": "#E2E8F5", "steel_lt": "#FFFFFF", "steel_dk": "#9AA5C0", "dtimber": "#C9D2E8", "slate_st": "#DCE3F2",
        "shingle": "#D6DEEE", "turf": "#8FE3C0", "rune": "#FFE7A0", "rune_dk": "#D9A93D", "stone_bl": "#E6EBF7", "bronze": "#F2C14E"},
}


class age_palette:
    def __init__(self, age):
        self.kw = AGE_PAL[age]
    def __enter__(self):
        self.saved = dict(PAL); PAL.update(self.kw)
    def __exit__(self, *a):
        PAL.clear(); PAL.update(self.saved)


# ------------------------------------------------------------------ futuristic parts (Age IV–V)
GLASS = "#8FD8F5"


def glass_box(gx, gy, w, d, h, z=0, tint=GLASS, frame=None, rows=2):
    """Glass curtain wall with metal mullions and a sky reflection."""
    fr = frame or PAL["steel_dk"]
    s = wall_box(gx, gy, w, d, h, "plain", tint, z=z, top=False, seed=7)
    for side, ln in (("L", w), ("R", d)):
        F = Face(gx, gy, w, d, z, side)
        n = max(2, int(ln / 0.32))
        for k in range(1, n):
            s += line(F.at(ln * k / n, 0), F.at(ln * k / n, h), fr, 1.6)
        for r in range(1, rows):
            s += line(F.at(0, h * r / rows), F.at(ln, h * r / rows), fr, 1.6)
        s += poly(F.quad(ln * 0.15, ln * 0.28, h * 0.15, h * 0.95), "#FFFFFF", None, 0, 'opacity=".28"')
        s += line(F.at(0, h), F.at(ln, h), PAL["rune"], 1.6, 0.9, 'class="rglow"')
    return s


def dome(cx, cy, r, z, h, tint=GLASS, ribs=True):
    rx, ry = ellipse_r(r)
    x, y = P(cx, cy, z)
    s = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 3:.1f}" ry="{ry + 2:.1f}" fill="{PAL["steel_dk"]}" stroke="{OUT}" stroke-width="2"/>'
    d = f"M{x - rx:.1f},{y:.1f} C{x - rx:.1f},{y - h * 1.33:.1f} {x + rx:.1f},{y - h * 1.33:.1f} {x + rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x - rx:.1f},{y:.1f} Z"
    s += path(d, grad(tint, "cyl"), OUT, 2.2, 'fill-opacity=".9"')
    if ribs:
        for t in (-0.5, 0, 0.5):
            s += path(f"M{x + rx * t:.1f},{y + ry * math.sqrt(1 - t * t):.1f} Q{x + rx * t * 0.9:.1f},{y - h * 0.9:.1f} {x:.1f},{y - h:.1f}", "none", PAL["steel_dk"], 1.4, 'opacity=".8"')
        s += path(f"M{x - rx * 0.95:.1f},{y - h * 0.45:.1f} Q{x:.1f},{y - h * 0.62:.1f} {x + rx * 0.95:.1f},{y - h * 0.45:.1f}", "none", PAL["rune"], 1.6, 'class="rglow"')
    s += path(f"M{x - rx * 0.6:.1f},{y - h * 0.3:.1f} Q{x - rx * 0.5:.1f},{y - h * 0.85:.1f} {x - rx * 0.05:.1f},{y - h * 0.97:.1f}", "none", "#FFFFFF", 3, 'opacity=".55"')
    return s


def needle(cx, cy, z, h, w=14, col=None):
    """Tapered sci-fi spire."""
    c = col or PAL["steel"]
    x, y = P(cx, cy, z)
    s = poly([(x - w, y), (x, y + w * 0.5), (x, y - h)], grad(c, "left"), OUT, 2)
    s += poly([(x, y + w * 0.5), (x + w, y), (x, y - h)], grad(c, "right"), OUT, 2)
    for k in (0.3, 0.55, 0.78):
        ww = w * (1 - k)
        s += path(f"M{x - ww:.1f},{y - h * k:.1f} L{x:.1f},{y - h * k + ww * 0.5:.1f} L{x + ww:.1f},{y - h * k:.1f}", "none", PAL["rune"], 1.8, 'class="rglow"')
    return s


def beam(x, y, h=420, w=10, col="#BFFBFF"):
    return (f'<g class="nobb"><rect x="{x - w * 2:.1f}" y="{y - h:.1f}" width="{w * 4}" height="{h}" fill="url(#beamG)" opacity=".35"/>'
            f'<rect x="{x - w / 2:.1f}" y="{y - h:.1f}" width="{w}" height="{h}" fill="url(#beamG)" class="glowpulse"/>'
            f'<rect x="{x - 2:.1f}" y="{y - h:.1f}" width="4" height="{h}" fill="url(#beamG)"/></g>')


def hover_pads(gx, gy, w, d):
    s = ""
    for u, v in ((0.2, 0.2), (w - 0.2, 0.2), (0.2, d - 0.2), (w - 0.2, d - 0.2)):
        x, y = P(gx + u, gy + v, 0)
        s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="4.5" fill="{PAL["rune"]}" fill-opacity=".55" class="glowpulse"/>'
    x, y = P(gx + w / 2, gy + d / 2, 0)
    s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{(w + d) * 13:.1f}" ry="{(w + d) * 5.5:.1f}" fill="{PAL["rune"]}" fill-opacity=".12"/>'
    return s


def shield_bubble(cx, cy, r, z=0):
    rx, ry = ellipse_r(r)
    x, y = P(cx, cy, z)
    return (f'<path d="M{x - rx:.1f},{y:.1f} C{x - rx:.1f},{y - rx * 1.5:.1f} {x + rx:.1f},{y - rx * 1.5:.1f} {x + rx:.1f},{y:.1f}" '
            f'fill="url(#shieldG)" stroke="{PAL["rune"]}" stroke-opacity=".45" stroke-width="2" class="glowpulse"/>')


def fins(x, y, s_=1.0):
    """Dragon-horn fins: the Viking gable horns reborn as swept metal fins."""
    out = ""
    for k in (-1, 1):
        out += path(f"M{x:.1f},{y:.1f} Q{x + 6 * k * s_:.1f},{y - 22 * s_:.1f} {x + 22 * k * s_:.1f},{y - 30 * s_:.1f} L{x + 14 * k * s_:.1f},{y - 18 * s_:.1f} Q{x + 6 * k * s_:.1f},{y - 8 * s_:.1f} {x + 2 * k:.1f},{y + 2:.1f} Z",
                    grad(PAL["steel"], "roofl"), OUT, 1.6)
        out += f'<circle cx="{x + 20 * k * s_:.1f}" cy="{y - 28 * s_:.1f}" r="2" fill="{PAL["rune"]}" class="rglow"/>'
    return out


def _ring(x, y, rx, ry, col, cls="ring"):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{OUT}" stroke-width="5"/>'
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="14 8" class="{cls}"/>')


def _spire(tx, ty, z, h, age):
    """The Starvane spire, growing with each age."""
    C = PAL
    s = cylinder(tx, ty, 0.62 if age < 4 else 0.7, h, C["stone_bl"] if age < 3 else C["steel"], z=z, mat="stone" if age < 3 else "plain", cap=False, seed=12)
    rx, ry = ellipse_r(0.62)
    for k in range(1, 2 + age):
        x, y = P(tx, ty, z + h * k / (2 + age))
        s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2.2, 'class="rglow"')
    zt = z + h
    if age >= 3:   # storm coils
        for k in range(3):
            x, y = P(tx, ty, zt - 10 - k * 14)
            s += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 5:.1f}" ry="{ry + 2:.1f}" fill="none" stroke="{OUT}" stroke-width="4"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx + 5:.1f}" ry="{ry + 2:.1f}" fill="none" stroke="{C["bronze"]}" stroke-width="2"/>'
    s += cone_roof(tx, ty, 0.62 if age < 4 else 0.7, zt, 40 + age * 8, C["steel"] if age >= 2 else C["steel"])
    cx, cy = P(tx, ty, zt + 60 + age * 10)
    s += _ring(cx, cy, 20 + age * 5, 6 + age * 1.5, C["bronze"])
    if age >= 4:
        s += _ring(cx, cy - 8, 30 + age * 4, 9 + age, C["aether"])
    s += crystal(cx, cy, 0.8 + age * 0.15, C["rune"] if age < 5 else "#FFE7A0")
    s += B.weathervane(cx, cy - 16 - age * 2, 20)
    return s


def _great_hall_classic(gx=0, gy=0, age=1):
    with age_palette(age):
        C = PAL
        s = ground_shadow(gx, gy, 4, 4)
        s += wall_box(gx, gy, 4, 4, 12 + (age - 1) * 2, "stone", C["slate_st"], seed=11)
        pz = 12 + (age - 1) * 2
        s += rune_strip(Face(gx, gy, 4, 4, 0, "L"), pz / 2, 0.2, 3.8, 9, seed=0)
        s += rune_strip(Face(gx, gy, 4, 4, 0, "R"), pz / 2, 0.2, 3.8, 9, seed=3)
        tx, ty = gx + 1.0, gy + 1.0
        s += _spire(tx, ty, pz, 90 + age * 12, age)
        # side towers from Age IV
        if age >= 4:
            for sx, sy in ((gx + 3.4, gy + 0.6),):
                s += cylinder(sx, sy, 0.34, 70, C["steel"], z=pz, cap=False)
                s += cone_roof(sx, sy, 0.34, pz + 70, 34, C["aether"])
                x, y = P(sx, sy, pz + 120)
                s += crystal(x, y, 0.6, C["aether"])
        hx, hy, hw, hd = gx + 0.45, gy + 1.3, 3.1, 2.25
        if age == 1:
            s += wall_box(hx, hy, hw, hd, 36, "wood", C["dtimber"], z=pz, top=False, seed=13); hh = 36
        elif age == 2:   # stone ground floor, timber upper floor
            s += wall_box(hx, hy, hw, hd, 20, "stone", C["slate_st"], z=pz, top=False, seed=13)
            s += wall_box(hx, hy, hw, hd, 22, "wood", C["dtimber"], z=pz + 20, top=False, seed=14); hh = 42
        elif age == 3:   # starsteel plates with rune bands
            s += wall_box(hx, hy, hw, hd, 18, "stone", C["slate_st"], z=pz, top=False, seed=13)
            s += wall_box(hx, hy, hw, hd, 26, "plain", C["steel"], z=pz + 18, top=False, seed=14); hh = 44
        else:            # Age IV/V: tall citadel hall
            s += wall_box(hx, hy, hw, hd, 22, "stone", C["slate_st"], z=pz, top=False, seed=13)
            s += wall_box(hx, hy, hw, hd, 30, "plain", C["steel"], z=pz + 22, top=False, seed=14); hh = 52
        L, R = Face(hx, hy, hw, hd, pz, "L"), Face(hx, hy, hw, hd, pz, "R")
        s += door(L, 1.35, 0.42, 24)
        for u in (0.3, 2.35):
            s += arched_window(L, u, 6, 0.3, 13, rune=age >= 3)
        for u in (0.35, 1.5):
            s += arched_window(R, u, 6, 0.3, 13, rune=True)
        if age >= 2:
            L2, R2 = Face(hx, hy, hw, hd, pz + 20, "L"), Face(hx, hy, hw, hd, pz + 20, "R")
            for u in (0.4, 1.3, 2.2):
                s += arched_window(L2, u, 4, 0.28, 12, rune=age >= 3)
            s += rune_strip(L, 20, 0.05, hw - 0.05, 7, seed=age)
        if age >= 3:
            s += rune_strip(Face(hx, hy, hw, hd, pz, "L"), hh - 4, 0.05, hw - 0.05, 7, seed=age + 2)
            s += rune_strip(Face(hx, hy, hw, hd, pz, "R"), hh - 4, 0.05, hd - 0.05, 5, seed=age + 4)
        shields_z = 29 if age == 1 else hh - 10
        for k, u in enumerate((0.2, 0.62, 1.04, 1.95, 2.37, 2.8)):
            x, y = L.at(u + 0.08, shields_z)
            s += round_shield(x, y, 6.5, [C["banner_r"], C["banner_b"], C["bronze"]][k % 3])
        kind = {1: "shingle", 2: "shingle", 3: "steel", 4: "steel", 5: "steel"}[age]
        rcol = {1: C["shingle"], 2: C["shingle"], 3: C["steel"], 4: C["steel"], 5: "#F2C14E"}[age]
        s += roof_gable(hx, hy, hw, hd, pz + hh, 40 + age * 3, rcol, kind, seed=15)
        # banners / braziers
        for bxp, byp, col in ((gx + 0.25, gy + 3.75, C["banner_b"]), (gx + 3.75, gy + 3.75, C["banner_r"])):
            bx, by = P(bxp, byp, pz)
            s += B.rune_banner(bx, by, col, 40 + age * 4)
        s += wall_box(gx + 1.6, gy + 3.55, 0.8, 0.45, 6, "stone", C["stone_dk"], seed=15)
        s += B.brazier(gx + 1.35, gy + 3.85, pz) + B.brazier(gx + 2.65, gy + 3.85, pz)
        if age >= 4:   # crystal pylons at the corners
            for cx_, cy_ in ((gx + 0.3, gy + 0.3), (gx + 3.7, gy + 2.4)):
                x, y = P(cx_, cy_, pz + 30)
                s += f'<g class="hover">{crystal(x, y, 0.7, C["aether"] if age == 4 else "#FFE7A0")}</g>'
        if age == 5:   # halo above the whole hall
            x, y = P(gx + 2, gy + 2.4, pz + hh + 80)
            s += _ring(x, y, 70, 18, "#FFE7A0")
        return s


def great_hall(gx=0, gy=0, age=1):
    if age <= 3:
        return _great_hall_classic(gx, gy, age)
    with age_palette(age):
        C = PAL
        gold = age == 5
        s = ground_shadow(gx, gy, 4, 4)
        lift = 0 if age == 4 else 14
        if gold:
            s += hover_pads(gx, gy, 4, 4)
        s += f'<g class="{"hover" if gold else ""}">'
        s += wall_box(gx, gy, 4, 4, 12, "plain", C["slate_st"], z=lift, seed=11)
        s += rune_strip(Face(gx, gy, 4, 4, lift, "L"), 6, 0.2, 3.8, 9, seed=0)
        s += rune_strip(Face(gx, gy, 4, 4, lift, "R"), 6, 0.2, 3.8, 9, seed=3)
        pz = lift + 12
        # main hall: stone/steel base + glass upper floors
        hx, hy, hw, hd = gx + 0.45, gy + 1.3, 3.1, 2.25
        s += wall_box(hx, hy, hw, hd, 16, "plain", C["steel"], z=pz, top=False, seed=13)
        L = Face(hx, hy, hw, hd, pz, "L")
        s += door(L, 1.35, 0.42, 16)
        for k, u in enumerate((0.25, 0.7, 2.25, 2.7)):
            x, y = L.at(u, 9)
            s += round_shield(x, y, 6, [C["banner_r"], C["banner_b"], C["bronze"], C["banner_b"]][k])
        s += glass_box(hx, hy, hw, hd, 34 if age == 4 else 40, z=pz + 16, tint=GLASS if age == 4 else "#D9F4FF", rows=3)
        top = pz + 16 + (34 if age == 4 else 40)
        s += poly([P(hx, hy, top), P(hx + hw, hy, top), P(hx + hw, hy + hd, top), P(hx, hy + hd, top)], grad(C["steel"], "top"))
        if age == 4:
            # slanted steel crown roof with dragon fins
            s += roof_gable(hx, hy, hw, hd, top, 26, C["steel"], "steel", seed=15)
        else:
            s += dome(hx + hw / 2, hy + hd / 2, 0.95, top, 52, "#E9F7FF")
            x, y = P(hx + hw / 2, hy + hd / 2, top + 70)
            s += fins(x, y + 8, 0.9)
        # the Starvane needle tower
        tx, ty = gx + 1.0, gy + 1.0
        th = 170 if age == 4 else 210
        s += cylinder(tx, ty, 0.5, 40, C["steel"], z=pz, cap=False)
        s += needle(tx, ty, pz + 40, th, 18, C["steel"] if age == 4 else "#EEF2FA")
        cx, cy = P(tx, ty, pz + 40 + th * 0.62)
        s += _ring(cx, cy, 34, 10, C["aether"] if age == 4 else "#FFE7A0")
        s += _ring(cx, cy - 26, 24, 7, C["bronze"])
        x, y = P(tx, ty, pz + 40 + th)
        if gold:
            s += beam(x, y - 10, 440, 14, "#FFF4C8")
        s += crystal(x, y - 6, 0.9, C["aether"] if age == 4 else "#FFE7A0")
        s += B.weathervane(x, y - 22, 16)
        # side pods
        for sx, sy in ((gx + 3.4, gy + 0.6), (gx + 0.5, gy + 3.5)):
            s += cylinder(sx, sy, 0.3, 46, C["steel"], z=pz, cap=False)
            s += dome(sx, sy, 0.3, pz + 46, 22, GLASS if age == 4 else "#FFE7A0")
        s += "</g>"
        if gold:
            s += shield_bubble(gx + 2, gy + 2, 3.2, 0)
        return s


def home(gx=0, gy=0, age=1):
    if age >= 4:
        return _home_future(gx, gy, age)
    with age_palette(age):
        C = PAL
        if age == 1:
            return B.cottage(gx, gy, "turf", 21)
        s = ground_shadow(gx + 0.15, gy + 0.2, 1.7, 1.6)
        bx, by, bw, bd = gx + 0.25, gy + 0.35, 1.5, 1.3
        if age == 2:
            s += wall_box(bx, by, bw, bd, 12, "stone", C["slate_st"], top=False, seed=22)
            s += wall_box(bx, by, bw, bd, 14, "wood", "#8A5A3A", z=12, top=False, seed=23); bh = 26
            roof, rcol = "shingle", C["shingle"]
        elif age == 3:
            s += wall_box(bx, by, bw, bd, 10, "stone", C["slate_st"], top=False, seed=22)
            s += wall_box(bx, by, bw, bd, 16, "wood", C["dtimber"], z=10, top=False, seed=23); bh = 26
            roof, rcol = "steel", C["steel"]
        else:
            s += wall_box(bx, by, bw, bd, 14, "stone", C["slate_st"], top=False, seed=22)
            s += wall_box(bx, by, bw, bd, 20, "plain", C["steel"], z=14, top=False, seed=23); bh = 34
            roof, rcol = "steel", C["steel"] if age == 4 else "#F2C14E"
        L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
        s += door(L, 0.95, 0.32, 17)
        s += arched_window(L, 0.25, 7, 0.3, 10, rune=age >= 4)
        s += arched_window(R, 0.45, 7, 0.32, 10, rune=age >= 3)
        if age >= 3:
            s += rune_strip(Face(bx, by, bw, bd, 0, "L"), bh - 4, 0.05, bw - 0.05, 4, seed=age)
        if age >= 4:
            L2 = Face(bx, by, bw, bd, 14, "L")
            s += arched_window(L2, 0.3, 4, 0.26, 10, rune=True) + arched_window(L2, 0.95, 4, 0.26, 10, rune=True)
        x, y = L.at(0.65, 15)
        s += round_shield(x, y, 5, C["banner_b"])
        s += B.chimney(bx + 1.05, by + 0.25, bh + 8, 10)
        s += roof_gable(bx, by, bw, bd, bh, 24, rcol, roof, seed=24)
        if age >= 4:
            x, y = P(bx + 0.75, by + 0.65, bh + 58)
            s += f'<g class="hover">{crystal(x, y, 0.6, C["aether"] if age == 4 else "#FFE7A0")}</g>'
        return s


def forge(gx=0, gy=0, age=1):
    if age == 5:
        return _star_forge(gx, gy)
    with age_palette(age):
        C = PAL
        if age == 1:
            return B.workshop(gx, gy)
        s = B.workshop(gx, gy) if age == 2 else ""
        if age == 2:   # bigger smithy: stone annex with turf roof, tall chimney, clan banner
            s += wall_box(gx + 0.05, gy + 1.45, 0.7, 0.5, 16, "stone", C["slate_st"], top=False, seed=33)
            s += roof_gable(gx + 0.05, gy + 1.45, 0.7, 0.5, 16, 12, C["turf"], "turf", seed=34)
            s += B.chimney(gx + 0.95, gy + 0.3, 30, 26)
            x, y = P(gx + 1.9, gy + 1.9, 0)
            s += B.rune_banner(x, y, C["banner_r"], 40)
            return s
        # Age III+: forge hall with a glowing reactor
        s = ground_shadow(gx + 0.05, gy + 0.1, 1.9, 1.8)
        bx, by, bw, bd = gx + 0.15, gy + 0.2, 1.3, 1.5
        s += wall_box(bx, by, bw, bd, 26, "stone" if age == 3 else "plain", C["slate_st"] if age == 3 else C["steel"], top=False, seed=31)
        R = Face(bx, by, bw, bd, 0, "R")
        s += poly(R.quad(0.35, 1.15, 0, 17), "#1B2433", OUT, 2)
        s += poly(R.quad(0.45, 1.05, 0, 9), C["rune"], None, 0, 'opacity=".85" class="rglow"')
        s += rune_strip(Face(bx, by, bw, bd, 0, "L"), 20, 0.1, 1.2, 3, seed=2)
        s += roof_gable(bx, by, bw, bd, 26, 20, C["steel"] if age < 5 else "#F2C14E", "steel", seed=32)
        cx, cy = gx + 1.65, gy + 1.1
        s += cylinder(cx, cy, 0.3, 30 + age * 4, C["steel"], cap=True)
        rx, ry = ellipse_r(0.3)
        for zz in (10, 22, 34):
            x, y = P(cx, cy, zz)
            s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2.2, 'class="rglow"')
        x, y = P(cx, cy, 30 + age * 4 + 20)
        col = {3: C["rune"], 4: C["aether"], 5: "#FFE7A0"}[age]
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{col}" fill-opacity=".25" class="glowpulse"/>' + crystal(x, y, 0.8, col)
        return s


def mill(gx=0, gy=0, age=1):
    if age == 5:
        return _star_collector(gx, gy)
    with age_palette(age):
        C = PAL
        if age == 1:
            return B.windmill(gx, gy)
        if age == 2:   # stone granary ring + banner around the mill
            s = B.windmill(gx, gy)
            s += wall_box(gx + 0.05, gy + 1.45, 0.8, 0.5, 14, "wood", "#8A5A3A", top=False, seed=41)
            s += roof_gable(gx + 0.05, gy + 1.45, 0.8, 0.5, 14, 12, C["shingle"], "shingle", seed=42)
            x, y = P(gx + 1.95, gy + 1.95, 0)
            s += B.rune_banner(x, y, C["banner_b"], 44)
            return s
        cx, cy = gx + 1, gy + 1
        s = ground_shadow(gx + 0.3, gy + 0.3, 1.4, 1.4)
        s += cylinder(cx, cy, 0.58, 62, C["steel"], cap=False)
        rx, ry = ellipse_r(0.58)
        for zz in (14, 34, 54):
            x, y = P(cx, cy, zz)
            s += path(f"M{x - rx:.1f},{y:.1f} A{rx:.1f},{ry:.1f} 0 0 0 {x + rx:.1f},{y:.1f}", "none", C["rune"], 2, 'class="rglow"')
        s += cone_roof(cx, cy, 0.58, 62, 26, C["steel"] if age < 5 else "#F2C14E")
        hx, hy = P(cx + 0.45, cy + 0.45, 72)
        col = {3: C["rune"], 4: C["aether"], 5: "#FFE7A0"}[age]
        blades = ""
        for k in range(3 if age >= 4 else 4):
            ang = k * (120 if age >= 4 else 90)
            blades += (f'<g transform="rotate({ang})"><path d="M-3,-4 L-6,-48 Q0,-54 6,-48 L3,-4 Z" fill="{col}" fill-opacity=".55" stroke="{OUT}" stroke-width="1.6"/>'
                       f'<path d="M0,-8 L0,-46" stroke="#fff" stroke-width="1.4" opacity=".7"/></g>')
        s += (f'<g transform="translate({hx:.1f},{hy:.1f}) scale(1.25,1.1) skewY(-12)"><circle r="50" fill="none" stroke="{col}" stroke-opacity=".35" stroke-width="3"/>'
              f'<g class="sails">{blades}</g><circle r="7" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="1.6"/><circle r="3.4" fill="{col}" class="rglow"/></g>')
        return s


def vault(gx=0, gy=0, age=1):
    if age >= 4:
        return _vault_future(gx, gy, age)
    with age_palette(age):
        C = PAL
        if age == 1:
            return B.storehouse(gx, gy)
        if age == 2:   # watch turret on the corner
            s = B.storehouse(gx, gy)
            s += cylinder(gx + 1.75, gy + 0.35, 0.22, 50, C["slate_st"], mat="stone", cap=False, seed=51)
            s += cone_roof(gx + 1.75, gy + 0.35, 0.22, 50, 24, C["shingle"])
            x, y = P(gx + 1.75, gy + 0.35, 82)
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{C["rune"]}" class="rglow"/>'
            return s
        s = B.storehouse(gx, gy)
        x, y = P(gx + 1, gy + 0.8, 70 + age * 6)
        col = {3: C["rune"], 4: C["aether"], 5: "#FFE7A0"}[age]
        s += f'<g class="hover">{_ring(x, y, 24, 7, C["bronze"])}{crystal(x, y, 0.7, col)}</g>'
        return s


EVOLUTION = [("Great Hall", great_hall, 4, 300), ("Home", home, 2, 120), ("Rune Forge", forge, 2, 120), ("Aether Mill", mill, 2, 150), ("Clan Vault", vault, 2, 150)]


def _home_future(gx, gy, age):
    with age_palette(age):
        C = PAL
        s = ground_shadow(gx + 0.2, gy + 0.25, 1.6, 1.5) + hover_pads(gx + 0.3, gy + 0.4, 1.4, 1.2)
        s += '<g class="hover">'
        bx, by, bw, bd = gx + 0.3, gy + 0.4, 1.4, 1.2
        if age == 4:   # hovering glass cabin with finned roof
            s += wall_box(bx, by, bw, bd, 8, "plain", C["steel"], z=14, top=False, seed=22)
            s += glass_box(bx, by, bw, bd, 20, z=22)
            s += roof_gable(bx, by, bw, bd, 42, 18, C["steel"], "steel", seed=24)
            x, y = Face(bx, by, bw, bd, 14, "L").at(0.2, 4)
            s += round_shield(x, y, 4.5, C["banner_b"])
        else:          # moon-silver dome home
            cx, cy = bx + bw / 2, by + bd / 2
            s += cylinder(cx, cy, 0.62, 12, "#E2E8F5", z=14, cap=True)
            s += dome(cx, cy, 0.6, 26, 34, "#E9F7FF")
            x, y = P(cx, cy, 66)
            s += fins(x, y + 6, 0.6)
            x, y = P(cx + 0.45, cy + 0.45, 20)
            s += round_shield(x, y, 4.5, C["bronze"])
        s += "</g>"
        return s


def _star_forge(gx, gy):
    with age_palette(5):
        C = PAL
        s = ground_shadow(gx + 0.1, gy + 0.1, 1.8, 1.8)
        s += wall_box(gx + 0.15, gy + 0.2, 1.3, 1.5, 14, "plain", C["steel"], top=True, seed=31)
        s += glass_box(gx + 0.15, gy + 0.2, 1.3, 1.5, 16, z=14, tint="#D9F4FF")
        cx, cy = gx + 1.5, gy + 1.2
        x, y = P(cx, cy, 0)
        s += f'<path d="M{x - 26:.1f},{y:.1f} L{x - 16:.1f},{y - 70:.1f} M{x + 26:.1f},{y:.1f} L{x + 16:.1f},{y - 70:.1f}" stroke="{OUT}" stroke-width="7"/><path d="M{x - 26:.1f},{y:.1f} L{x - 16:.1f},{y - 70:.1f} M{x + 26:.1f},{y:.1f} L{x + 16:.1f},{y - 70:.1f}" stroke="#E2E8F5" stroke-width="4"/>'
        s += f'<circle cx="{x:.1f}" cy="{y - 54:.1f}" r="30" fill="#FFE7A0" fill-opacity=".25" class="glowpulse"/>'
        s += f'<circle cx="{x:.1f}" cy="{y - 54:.1f}" r="16" fill="url(#starCore)" stroke="{OUT}" stroke-width="2"/>'
        s += _ring(x, y - 54, 26, 9, "#FFE7A0")
        return s


def _star_collector(gx, gy):
    with age_palette(5):
        C = PAL
        cx, cy = gx + 1, gy + 1
        s = ground_shadow(gx + 0.3, gy + 0.3, 1.4, 1.4)
        s += cylinder(cx, cy, 0.5, 16, "#E2E8F5", cap=True)
        s += needle(cx, cy, 16, 60, 10, "#EEF2FA")
        x, y = P(cx, cy, 110)
        s += (f'<g class="hover"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="46" ry="15" fill="none" stroke="{OUT}" stroke-width="7"/>'
              f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="46" ry="15" fill="none" stroke="#E2E8F5" stroke-width="4"/>'
              f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="46" ry="15" fill="none" stroke="#FFE7A0" stroke-width="2" stroke-dasharray="10 8" class="ring"/>'
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="url(#starCore)" stroke="{OUT}" stroke-width="2"/></g>')
        s += beam(x, y - 14, 160, 8, "#FFF4C8")
        return s


def _vault_future(gx, gy, age):
    with age_palette(age):
        C = PAL
        s = ground_shadow(gx + 0.1, gy + 0.15, 1.8, 1.7)
        bx, by, bw, bd = gx + 0.2, gy + 0.25, 1.6, 1.3
        s += wall_box(bx, by, bw, bd, 30, "plain", C["steel"], top=True, seed=61)
        L, R = Face(bx, by, bw, bd, 0, "L"), Face(bx, by, bw, bd, 0, "R")
        for F, ln in ((L, bw), (R, bd)):
            for k in range(1, 4):
                s += line(F.at(ln * k / 4, 0), F.at(ln * k / 4, 30), C["steel_dk"], 1.6)
            s += line(F.at(0, 24), F.at(ln, 24), C["rune"], 2, 0.9, 'class="rglow"')
        x, y = L.at(0.8, 11)
        s += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{C["steel_dk"]}" stroke="{OUT}" stroke-width="2"/>'
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{C["rune"]}" stroke-width="2.4" class="rglow"/>')
        s += rune_glyph(x, y, 4, 0.7)
        if age == 4:
            s += glass_box(bx + 0.3, by + 0.25, 1.0, 0.8, 14, z=30)
            s += poly([P(bx + 0.3, by + 0.25, 44), P(bx + 1.3, by + 0.25, 44), P(bx + 1.3, by + 1.05, 44), P(bx + 0.3, by + 1.05, 44)], grad(C["steel"], "top"))
        else:
            s += dome(bx + bw / 2, by + bd / 2, 0.6, 30, 32, "#FFE7A0")
        x, y = P(bx + bw / 2, by + bd / 2, 100)
        col = C["aether"] if age == 4 else "#FFE7A0"
        s += f'<g class="hover">{_ring(x, y, 24, 7, C["bronze"])}{crystal(x, y, 0.7, col)}</g>'
        return s
