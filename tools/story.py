"""Story scenes for the intro and the Age-up micro stories (motion comic), drawn with the game's own art:
the same floating islands, buildings, clouds, longships and Pip. Each scene is one SVG (1600 x 900, cropped to fit the
screen); CSS classes in ui.py animate its parts (drift, sail, pop-in, bob, flashes)."""
import math
import random

import iso
from iso import P, OUT, TW, TH, PAL
import buildings as B

VB = '-800 -450 1600 900'
INK = OUT


def _sky(sid, top, mid, bot):
    return (f'<defs><linearGradient id="sk{sid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
            f'<rect x="-2000" y="-1700" width="4000" height="3400" fill="url(#sk{sid})"/>')


def _stars(n, seed=4, y1=150):
    rnd = random.Random(seed)
    s = ''.join(f'<circle cx="{rnd.uniform(-800, 800):.0f}" cy="{rnd.uniform(-450, y1):.0f}" r="{rnd.uniform(1, 2.6):.1f}" fill="#fff"/>' for _ in range(n))
    return f'<g class="st-tw">{s}</g>'


def _moon(x, y, r=70):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 2.2}" fill="#FFF6D8" opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="#FFF3C8" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{x - r * .3:.0f}" cy="{y - r * .2:.0f}" r="{r * .18:.0f}" fill="#EADBA8"/><circle cx="{x + r * .3:.0f}" cy="{y + r * .3:.0f}" r="{r * .12:.0f}" fill="#EADBA8"/>')


def _sun(x, y, r=80):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 2.4}" fill="#FFF3B0" opacity=".25"/><circle cx="{x}" cy="{y}" r="{r * 1.5}" fill="#FFF3B0" opacity=".35"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFE98A"/>')


def _cloudsea(A, y=330, night=False):
    y += 40
    return f'<rect x="-2000" y="{y + 70}" width="4000" height="1600" fill="#FFFFFF"/><rect x="-2000" y="{y + 62}" width="4000" height="14" fill="#B9D7F2"/>' + '<g class="st-sea">' + ''.join(A.cloud(x, y + dy, s, "", 1.0) for x, dy, s in
                   ((-760, 0, 2.4), (-420, 40, 2.8), (-60, 60, 2.6), (300, 30, 2.8), (660, 10, 2.4), (980, 40, 2.4), (-1060, 40, 2.4))) + '</g>'


SIZES = {}          # building art function -> (w, d) footprint in tiles; filled by _sizes()
PROBLEMS = []


def _sizes(*ages):
    for name, v in B.CATALOG.items():
        SIZES[v[0]] = (v[1], v[2])
    for age in ages:
        for name, v in age.items():
            if name in B.CATALOG:
                SIZES[v[0]] = B.CATALOG[name][1:3]


def _check(n, items, where, cells=None):
    """Every building must stand fully on the island (or its added plots and islets) and not overlap another one."""
    boxes = []
    for fn, gx, gy, _ in items:
        w, d = SIZES.get(fn, (1, 1))
        if cells is not None:
            off = any((x, y) not in cells for x in range(math.floor(gx), math.ceil(gx + w - 1e-6)) for y in range(math.floor(gy), math.ceil(gy + d - 1e-6)))
        else:
            off = gx < 0 or gy < 0 or gx + w > n + 1e-6 or gy + d > n + 1e-6
        if off:
            PROBLEMS.append(f'{where}: {fn.__name__} at ({gx},{gy}) size {w}x{d} hangs over the edge of a {n}x{n} island')
        for bx, by, bw, bd, bn in boxes:
            if gx < bx + bw - 1e-6 and bx < gx + w - 1e-6 and gy < by + bd - 1e-6 and by < gy + d - 1e-6:
                PROBLEMS.append(f'{where}: {fn.__name__} at ({gx},{gy}) overlaps {bn}')
        if w >= 2:
            for bx, by, bw, bd, bn in boxes:
                if bw >= 2 and gx < bx + bw + 1 - 1e-6 and bx < gx + w + 1 - 1e-6 and gy < by + bd + 1 - 1e-6 and by < gy + d + 1 - 1e-6:
                    PROBLEMS.append(f'{where}: {fn.__name__} at ({gx},{gy}) touches {bn} (buildings need a one-tile gap)')
        boxes.append((gx, gy, w, d, fn.__name__))


FLAT = {'road', 'farm_field', 'veg_garden'}


def _order(items):
    """Back-to-front: ground pieces (roads, fields) first, then footprints so that a building is drawn after every
    building that stands behind it on either axis (sorting by corner alone draws big buildings over small ones)."""
    flat = sorted((it for it in items if it[0].__name__ in FLAT), key=lambda it: it[1] + it[2])
    rest = [it for it in items if it[0].__name__ not in FLAT]
    box = lambda it: (it[1], it[2]) + SIZES.get(it[0], (1, 1))
    def behind(a, b):
        ax, ay, aw, ad = box(a); bx, by, bw, bd = box(b)
        sx, sy = ax + aw <= bx + 1e-6, ay + ad <= by + 1e-6
        rx, ry = bx + bw <= ax + 1e-6, by + bd <= ay + 1e-6
        return (sx and not ry) or (sy and not rx)
    out, left = [], sorted(rest, key=lambda it: it[1] + it[2])
    while left:
        for i, it in enumerate(left):
            if not any(behind(o, it) for j, o in enumerate(left) if j != i):
                out.append(left.pop(i)); break
        else:
            out.append(left.pop(0))
    return flat + out


def _village8(f, hall, slots, small=(), trees=None, delay=None):
    """A small in-game-style village on an 8x8 island: the Great Hall at the back, a road along its front sides,
    up to five 2x2 buildings that each touch the road with a tile of grass between them, 1x1 pieces and trees
    in the free spots. slots: up to 5 art functions (None to skip). delay: optional pop-in delays (hall first)."""
    d = (lambda k: None) if delay is None else (lambda k: delay[k] if k < len(delay) else None)
    items = [(hall, 1, 1, d(0))]
    items += [(f('road'), x, 5, None) for x in range(8)] + [(f('road'), 5, y, None) for y in range(5)]
    for k, (fn, (gx, gy)) in enumerate(zip(slots, ((6, 0), (6, 3), (3, 6), (0, 6), (6, 6)))):
        if fn is not None:
            items.append((fn, gx, gy, d(k + 1)))
    free = [(0, 0), (0, 3), (2, 0), (7, 2), (0, 2), (4, 0), (6, 2), (2, 7), (5, 7), (0, 4)]
    used = len(slots) + 1
    for k, (fn, gx, gy) in enumerate((fn, *free[k]) for k, fn in enumerate(small)):
        items.append((fn, gx, gy, d(used + k)))
    pool = free[len(small):]
    for k, (fn, (gx, gy)) in enumerate(zip(trees or (), pool)):
        items.append((fn, gx, gy, d(used + len(small) + k)))
    return items


def _kingdom12(f, hall, eight, small=(), trees=()):
    """A grown kingdom on a 12x12 island: the Great Hall in the middle, a grid of roads around it, one 2x2
    building in each of the eight blocks (each touching a road), 1x1 decor and trees in the open grass."""
    items = [(hall, 4, 4, None)]
    road = {(x, y) for x in range(12) for y in (3, 8)} | {(x, y) for x in (3, 8) for y in range(12)}
    items += [(f('road'), x, y, None) for x, y in sorted(road)]
    spots = ((1, 1), (5, 1), (9, 1), (1, 5), (9, 5), (1, 9), (5, 9), (9, 9))
    items += [(fn, gx, gy, None) for fn, (gx, gy) in zip(eight, spots)]
    free = [(4, 1), (7, 1), (1, 4), (10, 4), (1, 7), (10, 7), (4, 10), (7, 10), (0, 0), (11, 0), (0, 11), (11, 11), (7, 2), (4, 2), (2, 7), (9, 4)]
    items += [(fn, gx, gy, None) for fn, (gx, gy) in zip(list(small) + list(trees), free)]
    return items


VIK = (('#2F63D6', '#E9A23B', 0), ('#D8342F', '#8A5A3A', 1), ('#3E9A4A', '#E9A23B', 2), ('#8A5AC8', '#7A4A2A', 3))


def _viking(k, carry=''):
    """A little villager in the game's walker style (Age I clothes). k picks the look; drawn standing on (0,0)."""
    tun, hair, kind = VIK[k % 4]
    ink = INK
    hat = (f'<path d="M-5.6,-23 A5.6,5.6 0 0 1 5.6,-23 Z" fill="#A9B3C2" stroke="{ink}" stroke-width="1.2"/>'
           f'<path d="M-5,-24 q-4,-1 -4,-6 M5,-24 q4,-1 4,-6" stroke="#F3E7C9" stroke-width="2" fill="none" stroke-linecap="round"/>') if kind % 2 else \
          f'<path d="M-5,-23 q0,-6 5,-6 q5,0 5,6 l1,6 -2,-3 Z" fill="{hair}" stroke="{ink}" stroke-width="1.1"/>'
    beard = f'<path d="M-4.5,-20 q4.5,9 9,0 q-1,4 -4.5,5 q-3.5,-1 -4.5,-5 Z" fill="#C9772E" stroke="{ink}" stroke-width=".9"/>' if kind == 1 else ''
    load = {'wood': f'<rect x="3" y="-19" width="10" height="4" rx="2" fill="#8A5A3A" stroke="{ink}" stroke-width="1"/><rect x="2" y="-15.5" width="10" height="4" rx="2" fill="#A86E3C" stroke="{ink}" stroke-width="1"/>',
            'sack': f'<circle cx="6.5" cy="-14" r="4.2" fill="#C9A46A" stroke="{ink}" stroke-width="1.2"/><path d="M5,-18 l3,-2" stroke="{ink}" stroke-width="1.2"/>',
            'fish': f'<path d="M4,-15 q5,-4 10,0 l3,-2 v4 l-3,-2 q-5,4 -10,0 Z" fill="#8FC7E8" stroke="{ink}" stroke-width="1"/>', '': ''}[carry]
    sc = .78 if kind == 3 else 1
    return (f'<ellipse cy="1" rx="7" ry="2.4" fill="#0004"/><g transform="scale({sc})">'
            f'<rect x="-4" y="-8.5" width="3.2" height="8.5" rx="1.4" fill="#3B2A20" stroke="{ink}" stroke-width=".9"/>'
            f'<rect x=".8" y="-8.5" width="3.2" height="8.5" rx="1.4" fill="#3B2A20" stroke="{ink}" stroke-width=".9"/>'
            f'<path d="M-6.4,-7 Q-7.4,-18.5 0,-19.5 Q7.4,-18.5 6.4,-7 Z" fill="{tun}" stroke="{ink}" stroke-width="1.4"/>'
            f'<rect x="-6.4" y="-11.5" width="12.8" height="2" fill="#5B3A26"/>'
            f'<circle cy="-23" r="5.6" fill="#F2C9A0" stroke="{ink}" stroke-width="1.3"/>{beard}{hat}'
            f'<circle cx="-2" cy="-23" r=".9" fill="{ink}"/><circle cx="2" cy="-23" r=".9" fill="{ink}"/>{load}</g>')


def _walker(k, a, b, dur, delay=0.0, carry='', zoom=1.6, sc=1.0):
    """A villager walking from tile a to tile b and back (island-local grid coords), turning round at each end."""
    (ax, ay), (bx, by) = P(*a), P(*b)
    face = -1 if bx < ax else 1
    return (f'<g class="st-walk" style="--dx:{(bx - ax) * sc:.1f}px;--dy:{(by - ay) * sc:.1f}px;animation-duration:{dur}s;animation-delay:-{delay}s">'
            f'<g class="st-step" style="animation-delay:-{delay % .5:.2f}s"><g transform="translate({ax:.1f},{ay:.1f}) scale({face * zoom},{zoom})">{_viking(k, carry)}</g></g></g>')


def _stander(k, at, zoom=1.6, flip=False, cls='st-chat'):
    x, y = P(*at)
    return f'<g class="{cls}"><g transform="translate({x:.1f},{y:.1f}) scale({-zoom if flip else zoom},{zoom})">{_viking(k)}</g></g>'



def _land(A, n, seed, wf, plots, islets):
    """The island grown the way it grows in the game: the n x n start island plus 3x3 land plots fused to its edges,
    and small islets on rope bridges. Returns (svg, set of land cells)."""
    cells = {(i, j) for i in range(n) for j in range(n)}
    for px, py in plots:
        cells |= {(px + i, py + j) for i in range(3) for j in range(3)}
    rnd = random.Random(seed * 7 + 1)
    piece = lambda ox, oy, k, sd: f'<g transform="translate({P(ox, oy)[0] - P(0, 0)[0]:.1f},{P(ox, oy)[1] - P(0, 0)[1]:.1f})">{A.island(k, seed=sd, waterfall=False, detail=False)[0]}</g>'
    behind = lambda ox, oy, k: ox + k <= 0 or oy + k <= 0
    back, front = '', ''
    for k, (px, py) in enumerate(plots):
        svg = piece(px, py, 3, seed + 40 + k)
        if behind(px, py, 3): back += svg
        else: front += svg
    isl_back, isl_front, bridges = '', '', ''
    for k, (ox, oy, m, (ax, ay), (bx, by)) in enumerate(islets):
        cells |= {(ox + i, oy + j) for i in range(m) for j in range(m)}
        svg = piece(ox, oy, m, seed + 60 + k)
        if behind(ox, oy, m) or ox + m <= 0 or oy + m <= 0: isl_back += svg
        else: isl_front += svg
        bridges += _bridge(P(ax, ay), P(bx, by))
    main, _ = A.island(n, seed=seed, waterfall=wf, detail=n >= 5)
    # one grass surface over every plot and its seam, using the main island's own gradient laid out in user space
    o = -.5
    L, T, R, Bm = P(o, n + o), P(o, o), P(n + o, o), P(n + o, n + o)
    W, H = R[0] - L[0], Bm[1] - T[1]
    kk = 2 * W * H / (H * H + W * W)
    gid = iso.uid('pg')
    g = PAL['grass']
    patch = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{L[0]:.1f}" y1="{T[1]:.1f}" x2="{L[0] + kk * H:.1f}" y2="{T[1] + kk * W:.1f}">'
             f'<stop offset="0" stop-color="{iso.shade(g, .28)}"/><stop offset="1" stop-color="{iso.shade(g, .05)}"/></linearGradient></defs>')
    quad = lambda x0, y0, x1, y1: ' '.join('%.1f,%.1f' % P(a, b) for a, b in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)))
    for px, py in plots:
        x0, y0, x1, y1 = px - .5, py - .5, px + 2.5, py + 2.5
        if px >= n: x0 -= .35
        if py >= n: y0 -= .35
        if px + 3 <= 0: x1 += .35
        if py + 3 <= 0: y1 += .35
        patch += f'<polygon points="{quad(x0, y0, x1, y1)}" fill="url(#{gid})"/>'
        for _ in range(7):
            gx, gy = rnd.uniform(px, px + 2), rnd.uniform(py, py + 2)
            ex, ey = P(gx, gy)
            patch += f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{rnd.uniform(14, 30):.1f}" ry="{rnd.uniform(6, 12):.1f}" fill="{rnd.choice([PAL["grass_dk"], PAL["grass_lt"]])}" opacity=".3"/>'
        for _ in range(6):
            ex, ey = P(rnd.uniform(px, px + 2), rnd.uniform(py, py + 2))
            patch += f'<path d="M{ex - 3:.1f},{ey:.1f} L{ex - 1:.1f},{ey - 5:.1f} M{ex:.1f},{ey:.1f} L{ex + 1:.1f},{ey - 6:.1f} M{ex + 3:.1f},{ey:.1f} L{ex + 3.5:.1f},{ey - 4:.1f}" fill="none" stroke="{PAL["grass_dk"]}" stroke-width="1.2"/>'
        # the outline only where the plot meets the sky
        for (i, j) in [(px + a, py + b) for a in range(3) for b in range(3)]:
            for di, dj, e in ((1, 0, ((i + .5, j - .5), (i + .5, j + .5))), (-1, 0, ((i - .5, j - .5), (i - .5, j + .5))),
                              (0, 1, ((i - .5, j + .5), (i + .5, j + .5))), (0, -1, ((i - .5, j - .5), (i + .5, j - .5)))):
                if (i + di, j + dj) not in cells:
                    (x0_, y0_), (x1_, y1_) = P(*e[0]), P(*e[1])
                    patch += f'<line x1="{x0_:.1f}" y1="{y0_:.1f}" x2="{x1_:.1f}" y2="{y1_:.1f}" stroke="{OUT}" stroke-width="2.2" stroke-linecap="round"/>'
    return isl_back + back + main + front + isl_front + patch + bridges, cells


def _bridge(a, b):
    """A plank bridge with rope rails between two points on the grass."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    ln = math.hypot(dx, dy) or 1
    nx, ny = -dy / ln * 9, dx / ln * 9
    sag = lambda t: 10 * math.sin(math.pi * t)
    out = ''
    for side in (-1, 1):
        pts = ' '.join('%.1f,%.1f' % (ax + dx * t + nx * side, ay + dy * t + ny * side + sag(t)) for t in [i / 10 for i in range(11)])
        out += f'<polyline points="{pts}" fill="none" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="#C9A46A" stroke-width="2.4" stroke-linejoin="round"/>'
    k = max(4, int(ln / 14))
    for i in range(k + 1):
        t = i / k
        cx, cy = ax + dx * t, ay + dy * t + sag(t)
        out += f'<line x1="{cx - nx:.1f}" y1="{cy - ny:.1f}" x2="{cx + nx:.1f}" y2="{cy + ny:.1f}" stroke="{OUT}" stroke-width="8" stroke-linecap="round"/><line x1="{cx - nx:.1f}" y1="{cy - ny:.1f}" x2="{cx + nx:.1f}" y2="{cy + ny:.1f}" stroke="#A86E3C" stroke-width="5" stroke-linecap="round"/>'
    return out


def _island(A, n, seed, items, x, y, s, wf=True, cls='', extra='', floaty=True, plots=(), islets=()):
    """A floating island with buildings, centred at (x, y). items: (fn, gx, gy, delay seconds or None).
    plots: 3x3 land plots fused to the edges (top-left tile); islets: (ox, oy, size, bridge start tile, bridge end tile)."""
    if plots or islets:
        body, cells = _land(A, n, seed, wf, plots, islets)
        _check(n, items, f'island seed {seed} at ({x},{y})', cells)
        pts = [P(i + a, j + b) for i, j in cells for a in (-.5, .5) for b in (-.5, .5)]
        cx = (min(p[0] for p in pts) + max(p[0] for p in pts)) / 2
        cy = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2 + P(0, 0)[1] - P(-.5, -.5)[1] * 0
    else:
        _check(n, items, f'island seed {seed} at ({x},{y})')
        body, _ = A.island(n, seed=seed, waterfall=wf, detail=n >= 5)
        cx, cy = P(n / 2 - .5, n / 2 - .5)
    for fn, gx, gy, d in _order(items):
        art = fn(gx, gy)
        body += f'<g class="st-pop" style="animation-delay:{d}s">{art}</g>' if d is not None else art
    inner = f'<g transform="translate({x},{y - 40}) scale({s * 1.25:.3f}) translate({-cx:.1f},{-cy:.1f})">{body}{extra}</g>'
    return f'<g class="{cls}"><g class="st-float">{inner}</g></g>' if floaty else inner


def _chunk(A, n, seed, x, y, s, cls, items=()):
    return _island(A, n, seed, items, x, y, s, wf=False, cls=cls)


def _pip(x, y, s, pip, cls='st-bob', face='norm'):
    """Pip as a cartoon: the body bobs with a little squash, the wing flaps and the eyes blink (each its own moving layer)."""
    import re
    body = re.sub(r'<g class="pe pe-(\w+)">.*?</g>\n?', lambda m: m.group(0).replace('class="pe pe-', 'class="pe-') if m.group(1) == face else '', pip, flags=re.S)
    wing_re = r'<path d="M26,58 Q14,72 22,86 Q34,80 38,66 Z"[^>]*/>\n?<path d="M30,66 L34,76 M26,70 L30,80"[^>]*/>\n?'
    wing = re.search(wing_re, body).group(0)
    body = re.sub(wing_re, '', body).replace('<svg viewBox="0 0 100 100" class="pip">', '<svg x="-50" y="-50" width="100" height="100" viewBox="0 0 100 100">')
    part = lambda inner: f'<g transform="translate({x},{y}) scale({s})"><svg x="-50" y="-50" width="100" height="100" viewBox="0 0 100 100">{inner}</svg></g>'
    eyes = {'norm': ((42, 46, 12.5), (66, 46, 12.5)), 'wow': ((42, 45, 14), (66, 45, 14))}.get(face)
    lids = ''
    if eyes:
        lids = '<g class="st-blink">' + part(''.join(f'<ellipse cx="{ex}" cy="{ey}" rx="{r}" ry="{r}" fill="#2A3150" stroke="{INK}" stroke-width="3"/>' for ex, ey, r in eyes)) + '</g>'
    return (f'<g class="{cls}"><g class="st-pipbob"><g transform="translate({x},{y}) scale({s})">{body}</g>'
            f'<g class="st-flap">{part(wing)}</g>{lids}</g></g>')


def _egg(x, y, s=1.0, cls=''):
    return (f'<g class="{cls}"><g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="90" fill="#FFB347" opacity=".3"/>'
            f'<path d="M0,-62 C34,-62 48,-10 48,14 C48,44 26,60 0,60 C-26,60 -48,44 -48,14 C-48,-10 -34,-62 0,-62 Z" fill="#F7E3B5" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-30,-8 Q-14,-20 0,-8 Q14,4 30,-8" fill="none" stroke="#E0663A" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-36,24 Q-18,12 0,24 Q18,36 36,24" fill="none" stroke="#3FA87A" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="-14" cy="-36" r="6" fill="#E0663A"/><circle cx="18" cy="-28" r="4" fill="#3FA87A"/>'
            f'<path d="M-22,-40 Q-28,-24 -26,-14" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/></g></g>')


def _baby_dragon(x, y, s=1.0, cls=''):
    """A cute hatchling poking out of a cracked shell."""
    return (f'<g class="{cls}"><g transform="translate({x},{y}) scale({s})">'
            f'<g class="st-peek"><path d="M-30,30 C-34,-20 -24,-56 0,-60 C26,-58 36,-24 30,30 Z" fill="#4FB98A" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-14,-54 L-24,-86 L-2,-60 Z M14,-54 L26,-84 L4,-60 Z" fill="#F7E3B5" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-6" rx="22" ry="16" fill="#9BE3B8"/>'
            f'<circle cx="-13" cy="-30" r="10" fill="#fff" stroke="{INK}" stroke-width="3.4"/><circle cx="13" cy="-30" r="10" fill="#fff" stroke="{INK}" stroke-width="3.4"/>'
            f'<circle cx="-11" cy="-29" r="5.5" fill="{INK}"/><circle cx="15" cy="-29" r="5.5" fill="{INK}"/><circle cx="-9" cy="-32" r="2" fill="#fff"/><circle cx="17" cy="-32" r="2" fill="#fff"/>'
            f'<path d="M-8,-8 Q0,0 8,-8" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><circle cx="-5" cy="-14" r="2" fill="{INK}"/><circle cx="5" cy="-14" r="2" fill="{INK}"/></g>'
            f'<path d="M-50,10 C-50,50 -28,70 0,70 C28,70 50,50 50,10 L36,22 L22,6 L8,24 L-8,6 L-22,24 L-36,6 Z" fill="#F7E3B5" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-34,40 Q-16,28 0,40 Q16,52 34,40" fill="none" stroke="#3FA87A" stroke-width="7" stroke-linecap="round"/></g></g>')


def _dragon(x, y, s=1.0, col='#3FA87A', cls=''):
    """The returning sky dragon, big wings, side view, flying right."""
    d = iso.shade(col, -0.25)
    w = iso.shade(col, 0.25)
    return (f'<g class="{cls}"><g transform="translate({x},{y}) scale({s})">'
            f'<path class="st-wing2" d="M-10,-10 Q-30,-120 40,-150 Q30,-100 60,-90 Q60,-60 90,-56 Q50,-20 -10,-10 Z" fill="{d}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-150,30 Q-100,10 -40,10 Q30,10 80,-10 Q110,-24 128,-14 Q138,-8 150,-16 Q160,4 140,12 Q110,26 70,30 Q-20,44 -150,30 Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-150,30 Q-190,26 -220,0 Q-200,22 -186,30" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M-150,30 Q-190,26 -220,0" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-226,-4 L-206,-6 L-214,10 Z" fill="#E0663A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M-80,18 Q-20,30 60,22" fill="none" stroke="{w}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M126,-16 L138,-44 L144,-14 Z M112,-16 L116,-38 L126,-14 Z" fill="#F7E3B5" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="138" cy="-4" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="139" cy="-4" r="2.6" fill="{INK}"/>'
            f'<path d="M-60,30 L-66,52 L-52,40 M20,28 L18,50 L30,38" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<path class="st-wing" d="M-30,4 Q-60,-150 30,-190 Q20,-130 60,-118 Q60,-80 100,-70 Q50,-20 -30,4 Z" fill="{w}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path class="st-wing" d="M30,-190 L-10,0 M60,-118 L10,0 M100,-70 L30,0" stroke="{INK}" stroke-width="2.6" opacity=".5"/>'
            '</g></g>')


def _world_tree(x, y):
    """The World Tree in island coordinates: a thick twisting trunk, roots, a big layered canopy with glowing rune fruit."""
    T = lambda a: f'{a}'
    leaf = lambda cx, cy, r, c: f'<circle cx="{x + cx}" cy="{y + cy}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="3"/>'
    s = (f'<ellipse cx="{x}" cy="{y + 4}" rx="34" ry="12" fill="#000" opacity=".22"/>'
         f'<path d="M{x - 30},{y + 4} C{x - 18},{y - 2} {x - 12},{y - 6} {x - 9},{y - 16} M{x + 30},{y + 6} C{x + 18},{y} {x + 12},{y - 6} {x + 8},{y - 16}" '
         f'fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
         f'<path d="M{x - 30},{y + 4} C{x - 18},{y - 2} {x - 12},{y - 6} {x - 9},{y - 16} M{x + 30},{y + 6} C{x + 18},{y} {x + 12},{y - 6} {x + 8},{y - 16}" '
         f'fill="none" stroke="#8A5A32" stroke-width="5" stroke-linecap="round"/>'
         f'<path d="M{x - 12},{y} C{x - 8},{y - 40} {x - 16},{y - 70} {x - 6},{y - 104} L{x + 8},{y - 104} C{x + 4},{y - 72} {x + 14},{y - 40} {x + 12},{y} Z" fill="#9A6A3E" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
         f'<path d="M{x - 2},{y - 8} C{x},{y - 40} {x - 6},{y - 66} {x + 2},{y - 96}" fill="none" stroke="#C8925C" stroke-width="3" opacity=".8"/>'
         f'<path d="M{x - 4},{y - 70} C{x - 22},{y - 84} {x - 34},{y - 92} {x - 44},{y - 110} M{x + 6},{y - 78} C{x + 24},{y - 88} {x + 34},{y - 98} {x + 42},{y - 116}" '
         f'fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
         f'<path d="M{x - 4},{y - 70} C{x - 22},{y - 84} {x - 34},{y - 92} {x - 44},{y - 110} M{x + 6},{y - 78} C{x + 24},{y - 88} {x + 34},{y - 98} {x + 42},{y - 116}" '
         f'fill="none" stroke="#9A6A3E" stroke-width="3.5" stroke-linecap="round"/>')
    for cx, cy, r, c in ((-46, -118, 26, '#2E8A5E'), (44, -124, 26, '#2E8A5E'), (0, -150, 34, '#2E8A5E'), (-28, -140, 26, '#3FA87A'), (28, -146, 26, '#3FA87A'),
                         (0, -122, 28, '#3FA87A'), (-50, -128, 18, '#4FC08C'), (48, -134, 18, '#4FC08C'), (-6, -164, 22, '#5ACF98'), (16, -132, 16, '#5ACF98')):
        s += leaf(cx, cy, r, c)
    for cx, cy in ((-30, -124), (22, -150), (6, -118), (-12, -152), (40, -120), (-42, -112)):
        s += f'<circle cx="{x + cx}" cy="{y + cy}" r="5" fill="#9FF8FF" stroke="{INK}" stroke-width="1.6"/><circle cx="{x + cx - 1.5}" cy="{y + cy - 1.5}" r="1.6" fill="#fff"/>'
    return s


def _sparks(x, y, n, r, col='#FFE98A', seed=1, d0=0.0):
    rnd = random.Random(seed)
    s = ''
    for k in range(n):
        a = rnd.uniform(0, 6.283)
        d = rnd.uniform(r * .4, r)
        s += (f'<path class="st-spark" style="animation-delay:{d0 + rnd.uniform(0, 1.6):.2f}s" transform="translate({x + d * math.cos(a):.0f},{y + d * math.sin(a):.0f})" '
              f'd="M0,-12 L3,-3 12,0 3,3 0,12 -3,3 -12,0 -3,-3Z" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
    return s


def _icon(name, x, y, s, cls=''):
    return f'<g class="{cls}"><g transform="translate({x},{y}) scale({s})"><use href="#i-{name}" x="-32" y="-32" width="64" height="64"/></g></g>'


def _burst(x, y, col, delay):
    rays = ''.join(f'<path d="M0,-30 L0,-70" transform="rotate({k * 30})" stroke="{col}" stroke-width="8" stroke-linecap="round"/>' for k in range(12))
    return f'<g transform="translate({x},{y})"><g class="st-boom" style="animation-delay:{delay}s">{rays}<circle r="16" fill="#fff"/></g></g>'


def keyart(A, pip, sky=False):
    _sizes()
    """Clash-style key art for the loading screen and the intro's title card: a big busy village island in front,
    Pip waving, longships and little isles behind, a bank of clouds. The logo sits on top in HTML."""
    C = B.CATALOG
    f = lambda name: C[name][0]
    s = _sky(14, '#3F8EE0', '#7DBEF0', '#D6EEFC') + _sun(-560, -300, 80) if sky else ''
    s += f'<g class="st-pan">{A.cloud(-420, -330, 1.3)}{A.cloud(380, -360, 1.1)}{A.cloud(700, -150, 1.4)}{A.cloud(-760, -120, 1.2)}</g>'
    s += _island(A, 3, 21, ((f('pine'), .6, .6, None), (f('pine'), 1.6, 1.2, None)), -650, -20, .55, wf=False)
    s += _island(A, 3, 22, ((f('windmill'), .7, .7, None),), 660, 10, .5, wf=False)
    s += f'<g class="st-in-l"><g class="st-rock">{B.sky_ship(-470, -70, .95)}</g></g><g class="st-bob"><g class="st-rock">{B.sky_ship(520, -210, .5)}</g></g>'
    items = _village8(f, f('town_hall'), (f('windmill'), f('bakery'), f('cottage'), f('cottage_red'), f('farm_field')),
                      (f('well'), f('bonfire')), (f('pine'), f('oak'), f('pine'), f('pine'), f('oak'), f('pine')))
    s += _island(A, 8, 5, items, 0, 160, 1.08)
    s += _pip(500, 60, 2.4, pip, 'st-bob', 'happy')
    s += _sparks(0, -40, 10, 420, '#FFE98A', 31)
    s += _cloudsea(A, 350)
    return s


def scenes(A, pip, AGE2, AGE3, AGE4):
    """Returns the list of scene SVG bodies (index used by TRAILERS in ui.py)."""
    _sizes(AGE2, AGE3, AGE4)
    C = B.CATALOG
    f = lambda name: C[name][0]
    out = []

    # 0 · the World Tree stands on one great island in a storm; lightning strikes it and the island splits into three pieces
    s = _sky(0, '#120E2C', '#2E2560', '#6A5898') + _stars(40, 4, -150)
    storm = ''.join(A.cloud(x, y, sc, '', 1) for x, y, sc in ((-640, -350, 2.2), (-240, -410, 2.6), (220, -380, 2.4), (640, -340, 2.2), (980, -380, 2.0), (-980, -360, 2.0)))
    s += '<g class="st-pan">' + storm.replace('#FFFFFF', '#4A4478').replace('#B9D7F2', '#2E2A54') + '</g>'
    s += '<g class="st-glow"><circle cx="0" cy="-110" r="230" fill="#4FF3FF" opacity=".16"/><circle cx="0" cy="-110" r="120" fill="#9FF8FF" opacity=".2"/></g>'
    n = 6
    cx, cy = P(n / 2 - .5, n / 2 - .5)
    whole = _island(A, n, 5, ((f('cottage'), 0, 3, None), (f('windmill'), 3, 0, None), (f('pine'), 5, 2, None), (f('pine'), 1, 5, None),
                              (f('pine'), 2, 5, None), (f('oak'), 5, 0, None)), 0, 90, 1.25, wf=False, floaty=False, extra=_world_tree(cx, cy + TH * .5))
    c1 = [(-130, -500), (-124, -150), (-62, -50), (-98, 50), (-56, 160), (-110, 320), (-104, 700)]
    c2 = [(132, -500), (128, -150), (66, -40), (120, 70), (80, 190), (134, 340), (128, 700)]
    pts = lambda p: ' '.join(f'{a},{b}' for a, b in p)
    s += (f'<defs><clipPath id="cutL"><polygon points="-2000,-2000 {pts(c1)} -2000,2000"/></clipPath>'
          f'<clipPath id="cutM"><polygon points="{pts(c1)} {pts(reversed(c2))}"/></clipPath>'
          f'<clipPath id="cutR"><polygon points="2000,-2000 {pts(c2)} 2000,2000"/></clipPath></defs>')
    s += ('<g class="st-shake">'
          f'<g class="st-splitM"><g clip-path="url(#cutM)">{whole}</g></g>'
          f'<g class="st-splitL"><g clip-path="url(#cutL)">{whole}</g></g>'
          f'<g class="st-splitR"><g clip-path="url(#cutR)">{whole}</g></g></g>')
    glow = lambda p: (f'<polyline points="{pts(p[2:6])}" fill="none" stroke="#4FF3FF" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" opacity=".4"/>'
                      f'<polyline points="{pts(p[2:6])}" fill="none" stroke="#E8FFFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    s += f'<g class="st-crack">{glow(c1)}{glow(c2)}</g>'
    s += _sparks(-70, 40, 7, 150, '#9FF8FF', 41, 1.35) + _sparks(100, 40, 7, 150, '#9FF8FF', 42, 1.4)
    chunk = lambda x, y, r, d: (f'<g class="st-fall" style="animation-delay:{d}s"><g transform="translate({x},{y}) rotate({r})">'
                                f'<path d="M-16,-4 L0,-12 L18,-4 L12,16 L-4,20 L-14,10 Z" fill="#6A5A7A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
                                f'<path d="M-16,-4 L0,-12 L18,-4 L2,2 Z" fill="#5FBF5A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g></g>')
    s += ''.join(chunk(x, y, r, d) for x, y, r, d in ((-80, 120, 10, 1.45), (100, 160, -20, 1.55), (10, 260, 30, 1.7), (-120, 220, -10, 1.85), (140, 80, 15, 2.0),
                                                     (-20, 180, -25, 2.15), (60, 300, 5, 2.3)))
    s += '<g class="st-rain">' + ''.join(f'<path d="M{x:.0f},{y:.0f} l-12,36" stroke="#B8C4F0" stroke-width="3" opacity=".45"/>' for x, y in
                                         ((random.Random(k + 7).uniform(-1000, 1000), random.Random(k + 300).uniform(-480, 480)) for k in range(80))) + '</g>'
    s += '<rect class="st-light" x="-2000" y="-1700" width="4000" height="3400" fill="#E8F4FF"/>'
    bolt = 'M60,-470 L5,-330 L48,-318 L-16,-200 L24,-188 L-4,-110'
    s += (f'<g class="st-bolt"><path d="{bolt}" fill="none" stroke="#7FE6FF" stroke-width="40" stroke-linejoin="round" stroke-linecap="round" opacity=".45"/>'
          f'<path d="{bolt}" fill="none" stroke="{INK}" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/>'
          f'<path d="{bolt}" fill="none" stroke="#FFF7C0" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
          '<circle cx="-4" cy="-110" r="70" fill="#FFF7C0" opacity=".5"/></g>')
    s += _cloudsea(A).replace('#FFFFFF', '#5A5488').replace('#B9D7F2', '#3A3466')
    out.append(s)

    # 1 · one lonely rock drifts above the clouds
    s = _sky(1, '#2B3E7A', '#5A78B8', '#A7C4E6') + _stars(30, 6, -100) + _moon(-520, -260, 55)
    s += f'<g class="st-pan">{A.cloud(-500, -120, 1.2, "", .9)}{A.cloud(460, -40, 1.5, "", .9)}{A.cloud(80, -300, .9, "", .8)}</g>'
    folk = (_walker(0, (.6, 3.4), (3.3, 3.4), 7.0, 0, 'wood', sc=1.35 * 1.25) + _walker(2, (3.4, .7), (3.4, 2.9), 6.0, 2.2, 'sack', sc=1.35 * 1.25)
            + _stander(1, (1.75, 2.55)) + _stander(3, (2.55, 1.85), flip=True, cls='st-hop'))
    s += _island(A, 4, 9, ((f('pine'), 0, 0, None), (f('oak'), 0, 2, None), (f('rock'), 3, 0, None), (f('bonfire'), 2, 2, None), (f('pine'), 1, 0, None)),
                 0, 40, 1.35, wf=False, cls='st-bob', extra=folk)
    s += _cloudsea(A)
    out.append(s)

    # 2 · Pip finds the young Jarl and the glowing Starvane
    s = _sky(2, '#4C8BD6', '#89BDEB', '#D8ECFA') + _sun(-560, -260, 70)
    s += f'<g class="st-pan">{A.cloud(-380, -200, 1.1)}{A.cloud(520, -260, 1.0)}</g>'
    vane = (f'<g class="st-glow"><circle cx="0" cy="-250" r="80" fill="#4FF3FF" opacity=".25"/><circle cx="0" cy="-250" r="45" fill="#4FF3FF" opacity=".35"/></g>'
            f'<path d="M0,-130 V-240" stroke="{INK}" stroke-width="10"/><path d="M0,-130 V-240" stroke="#D99A3D" stroke-width="5"/>'
            f'<g class="st-spin"><path d="M0,-288 L12,-262 L40,-258 L18,-240 L24,-212 L0,-226 L-24,-212 L-18,-240 L-40,-258 L-12,-262 Z" fill="#FFD84A" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>')
    s += _island(A, 4, 3, ((f('cottage'), 1, 1, None), (f('pine'), 0, 3, None), (f('pine'), 3, 0, None)), -80, 120, 1.5, wf=True)
    s += f'<g transform="translate(-80,0)">{vane}</g>'
    s += _pip(300, -40, 2.4, pip, 'st-flyin', 'happy')
    s += _sparks(-80, -250, 8, 90, '#4FF3FF', 2)
    s += _cloudsea(A, 360)
    out.append(s)

    # 3 · a longship of friends sails to the rock
    s = _sky(3, '#3F86D4', '#7DB6EA', '#CFE6F8') + _sun(560, -280, 60)
    s += f'<g class="st-pan">{A.cloud(-600, -260, 1.0)}{A.cloud(200, -320, .8)}{A.cloud(640, -80, 1.2)}</g>'
    s += f'<g class="st-sail"><g class="st-bob"><g class="st-rock">{B.sky_ship(0, 40, 2.4)}</g></g></g>'
    s += _pip(30, -300, 1.2, pip, 'st-sail2', 'happy')
    s += f'<g class="st-pan2">{A.cloud(-300, 240, 1.8)}{A.cloud(380, 260, 2.0)}</g>' + _cloudsea(A, 380)
    out.append(s)

    # 4 · hall by hall, a new home rises
    s = _sky(4, '#4C8BD6', '#8EC2EE', '#E2F1FB') + _sun(-600, -280, 60)
    items = _village8(f, f('town_hall'), (f('windmill'), f('cottage'), f('farm_field'), f('cottage_red'), None), (f('well'),),
                      (f('pine'), f('oak'), f('pine')), delay=(.3, .9, 1.2, 1.5, 1.8, 2.0, 2.1, 2.2, 2.3))
    s += _island(A, 8, 3, items, 0, 90, 1.14, wf=True, cls='st-rise')
    s += _sparks(0, -60, 10, 360, '#FFE98A', 5)
    s += _cloudsea(A, 360)
    out.append(s)

    # ---- Age II · The Age of Jarls
    a2 = lambda k: AGE2[k][0]
    # 5 · ships arrive from every side
    s = _sky(5, '#E98A4A', '#F7C27A', '#FCE6BE') + _sun(0, -250, 90)
    P2 = ((8, 5), (2, -3))
    grow2 = [(f('road'), x, 5, None) for x in (8, 9, 10)] + [(f('cottage'), 9, 6, None), (f('pine'), 8, 7, None), (f('farm_field'), 2, -3, None), (f('pine'), 4, -3, None), (f('oak'), 4, -1, None)]
    s += _island(A, 8, 3, _village8(f, f('town_hall'), (f('windmill'), f('cottage'), f('farm_field'), f('cottage_red'), f('bakery')), (f('bonfire'),), (f('pine'), f('oak'), f('pine'))) + grow2,
                 0, 100, .82, plots=P2)
    s += f'<g class="st-in-l"><g class="st-rock">{B.sky_ship(-520, -60, 1.0)}</g></g><g class="st-in-r"><g class="st-rock">{B.sky_ship(540, -120, .8)}</g></g><g class="st-in-l2"><g class="st-rock">{B.sky_ship(-420, -260, .55)}</g></g>'
    s += _cloudsea(A, 380)
    out.append(s)
    # 6 · merchants and nobles build grand halls
    s = _sky(6, '#4C8BD6', '#8EC2EE', '#E2F1FB')
    items = _village8(f, a2('town_hall'), (f('jewelers_hall'), a2('manor'), f('royal_meadhall'), a2('cottage_red'), None), (f('well'),),
                      (f('pine'), f('oak'), f('pine'), f('oak')), delay=(.2, .7, 1.0, 1.3, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1))
    P3 = P2 + ((-3, 3),)
    grow3 = grow2 + [(f('road'), x, 5, None) for x in (-3, -2, -1)] + [(a2('cottage'), -3, 3, None), (f('oak'), -1, 3, None)]
    s += _island(A, 8, 4, items + grow3, 0, 100, .86, cls='st-zoom', plots=P3)
    s += _cloudsea(A, 370)
    out.append(s)
    # 7 · the clans crown the High Jarl
    s = _sky(7, '#1B2350', '#3A3F8C', '#8A5AA8') + _stars(50, 8)
    s += _island(A, 4, 6, ((a2('town_hall'), 0, 0, None),), 0, 140, 1.7)
    s += _burst(-420, -220, '#FFD84A', .1) + _burst(400, -260, '#FF8FB0', .6) + _burst(-200, -330, '#4FF3FF', 1.1) + _burst(260, -120, '#9BE37A', 1.6)
    s += _icon('circlet', 0, -230, 3.2, 'st-drop') + _sparks(0, -230, 10, 150, '#FFE98A', 7)
    out.append(s)

    # ---- Age III · The Starsteel Age
    a3 = lambda k: AGE3[k][0]
    # 8 · Pip finds a glowing ore deep in the rock
    s = _sky(8, '#120F24', '#221C3E', '#30264E')
    s += f'<path d="M-900,-500 H900 V-300 Q600,-200 300,-320 Q0,-180 -300,-300 Q-600,-200 -900,-320 Z" fill="#3A3256" stroke="{INK}" stroke-width="6"/>'
    s += f'<path d="M-900,500 H900 V250 Q500,170 200,240 Q-200,160 -500,250 Q-700,200 -900,260 Z" fill="#3A3256" stroke="{INK}" stroke-width="6"/>'
    s += '<g class="st-glow">' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4FF3FF" opacity=".22"/>' for x, y, r in ((120, 120, 220), (-320, 180, 120))) + '</g>'
    s += _icon('ore', 120, 130, 4.4, 'st-pulse') + _icon('shard', -320, 190, 2.4, 'st-pulse') + _icon('shard', 420, 210, 1.8, 'st-pulse')
    s += _icon('lantern', -150, -150, 2.2, 'st-swing')
    s += _pip(-330, 30, 2.0, pip, 'st-bob', 'wow')
    s += _sparks(120, 120, 10, 200, '#4FF3FF', 9)
    out.append(s)
    # 9 · Starsteel is forged
    s = _sky(9, '#2A1C2E', '#5A2E2A', '#C4602A')
    s += '<g class="st-glow"><circle cx="0" cy="40" r="300" fill="#FF9A3A" opacity=".25"/><circle cx="0" cy="40" r="160" fill="#FFD27A" opacity=".3"/></g>'
    s += f'<path d="M-180,170 H180 L140,120 H-140 Z" fill="#4A4F5E" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><rect x="-70" y="170" width="140" height="150" fill="#3A3E4C" stroke="{INK}" stroke-width="6"/>'
    s += _icon('ingot', 0, 60, 4.2, 'st-rise2') + _sparks(0, 40, 14, 260, '#FFE98A', 11)
    s += _icon('hammer', 300, -120, 3.0, 'st-strike')
    out.append(s)
    # 10 · rune machines hum across the island
    s = _sky(10, '#2B3E7A', '#4F6FB8', '#9FBBE6') + _stars(20, 3, -200)
    items = _village8(f, a3('town_hall'), (f('golem_foundry'), f('runecircuit_lab'), f('capacitor_hall'), a3('workshop'), None), (f('pylon'), f('pylon'), f('pylon')),
                      (f('pine'), f('oak')), delay=(.2, .6, .9, 1.2, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9))
    P5 = P3 + ((5, -3), (8, 1))
    grow5 = grow3 + [(f('road'), 5, y, None) for y in (-3, -2, -1)] + [(f('storm_catcher'), 6, -3, None), (f('pylon'), 9, 1, None), (f('pine'), 10, 2, None), (f('pine'), 9, 3, None)]
    I3 = ((13, 1, 3, (10.5, 2), (12.5, 2)),)
    isle3 = [(f('crystal_garden'), 13, 1, None), (f('pine'), 15, 3, None), (f('pylon'), 15, 1, None)]
    s += _island(A, 8, 7, items + grow5 + isle3, 0, 100, .74, plots=P5, islets=I3)
    s += _sparks(0, -40, 16, 380, '#4FF3FF', 21)
    s += _cloudsea(A, 370)
    out.append(s)

    # ---- Age IV · The Dragon Age
    a4 = lambda k: AGE4[k][0]
    # 11 · something falls from the storm
    s = _sky(11, '#0E1428', '#1E2A4A', '#3A4A70')
    s += '<rect class="st-light" x="-1000" y="-600" width="2000" height="1200" fill="#E8F4FF"/>'
    s += f'<path class="st-bolt" d="M260,-460 L200,-300 L250,-300 L170,-120" fill="none" stroke="#FFF7C0" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>'
    s += f'<g>{A.cloud(-500, -330, 2.4, "", 1)}{A.cloud(100, -380, 2.8, "", 1)}{A.cloud(560, -330, 2.2, "", 1)}</g>'.replace('#FFFFFF', '#5A6488').replace('#B9D7F2', '#3A4466')
    s += '<g class="st-rain">' + ''.join(f'<path d="M{x},{y} l-14,40" stroke="#9FB4E0" stroke-width="3" opacity=".6"/>' for x, y in
                                         ((random.Random(k).uniform(-800, 800), random.Random(k + 99).uniform(-400, 400)) for k in range(70))) + '</g>'
    s += _egg(0, 0, 1.4, 'st-eggfall')
    s += _cloudsea(A, 380).replace('#FFFFFF', '#6A7498').replace('#B9D7F2', '#4A5478')
    out.append(s)
    # 12 · it hatches
    s = _sky(12, '#2B3E7A', '#6A8AC8', '#C8DCF4')
    s += '<g class="st-glow"><circle cx="0" cy="40" r="260" fill="#FFE98A" opacity=".35"/></g>'
    s += _island(A, 3, 4, ((f('dragon_nest'), .7, .7, None),), 0, 160, 1.9, wf=False)
    s += _baby_dragon(0, -40, 1.6, 'st-wobble') + _sparks(0, -60, 10, 220, '#FFE98A', 13)
    s += _pip(-330, -20, 1.9, pip, 'st-bob', 'wow')
    out.append(s)
    # 13 · the dragons return
    s = _sky(13, '#1B2350', '#43407E', '#C46A6A') + _stars(40, 10) + _moon(380, -230, 120)
    items = _village8(f, a4('town_hall'), (f('wyvern_aerie'), f('dragon_hatchery'), f('dragonforge'), f('rune_mint'), None), (), (f('pine'), f('oak'), f('pine')))
    P7 = ((8, 5), (2, -3), (-3, 3), (5, -3), (8, 1), (-3, 0), (5, 8))
    grow7 = ([(f('road'), x, 5, None) for x in (8, 9, 10, -3, -2, -1)] + [(f('road'), 5, y, None) for y in (-3, -2, -1)]
             + [(a4('cottage'), 9, 6, None), (f('golden_hives'), 2, -3, None), (a4('manor'), -3, 3, None), (f('clockwright'), 6, -3, None),
                (f('pylon'), 9, 1, None), (f('pine'), 10, 2, None), (f('oak'), -3, 0, None), (f('pine'), -1, 1, None), (f('crystal_resonator'), 5, 9, None), (f('oak'), 7, 8, None)])
    I4 = ((2, -9, 3, (3, -3.5), (3, -6.5)),)
    isle4 = [(f('dragon_nest'), 2, -9, None), (f('pine'), 4, -7, None)]
    s += _island(A, 8, 8, items + grow7 + isle4, 0, 120, .7, plots=P7, islets=I4)
    s += _dragon(0, -160, 1.3, '#3FA87A', 'st-flyby') + _dragon(0, -300, .6, '#C8344A', 'st-flyby2')
    s += _cloudsea(A, 400)
    out.append(s)
    out.append(keyart(A, pip, sky=True))   # 14 · the title card

    # 15 · a glimpse of the future: one fully grown Dragon-Age kingdom, so new players see what they can build
    s = _sky(15, '#3F7FD8', '#8FBEEC', '#FBE3B6') + _sun(-600, -300, 60)
    s += f'<g class="st-pan">{A.cloud(-640, -330, 1.2)}{A.cloud(240, -380, 1.0)}{A.cloud(700, -230, 1.3)}</g>'
    items = _kingdom12(f, a4('town_hall'), (f('alchemist_tower'), f('clockwright'), f('wyvern_aerie'), f('dragon_hatchery'), f('crystal_resonator'),
                                           f('golden_hives'), f('royal_meadhall'), f('dragonforge')),
                       (f('pylon'), f('pylon'), f('runestone'), f('runestone'), f('well'), f('bonfire'), f('watchtower'), f('watchtower')),
                       (f('pine'), f('oak'), f('pine'), f('oak'), f('pine'), f('oak')))
    PK = ((12, 2), (12, 7), (-3, 7), (7, -3), (2, -3), (8, 12))
    growk = ([(f('road'), x, y, None) for x in (12, 13, 14) for y in (3, 8)] + [(f('road'), x, 8, None) for x in (-3, -2, -1)]
             + [(f('road'), x, y, None) for x in (3, 8) for y in (-3, -2, -1)] + [(f('road'), 8, y, None) for y in (12, 13, 14)]
             + [(f('pine'), 13, 2, None), (f('oak'), 14, 4, None), (f('runestone'), 12, 4, None), (f('pine'), 13, 7, None), (f('pylon'), 12, 9, None),
                (f('oak'), -2, 7, None), (f('pine'), -3, 9, None), (f('well'), -1, 9, None), (f('oak'), 7, -3, None), (f('pine'), 9, -2, None),
                (f('pine'), 2, -2, None), (f('oak'), 4, -3, None), (f('pine'), 9, 13, None), (f('oak'), 10, 14, None)])
    IK = ((-8, 1, 5, (-.5, 2.5), (-3.5, 2.5)), (17, 9, 4, (14.5, 9.5), (16.5, 9.5)), (2, -9, 3, (3, -3.5), (3, -6.5)))
    islek = [(f('crystal_garden'), -8, 1, None), (f('crystal_sanctum'), -5, 4, None), (f('skyship_yard'), 18, 10, None), (f('pine'), 17, 9, None),
             (f('dragon_nest'), 2, -9, None), (f('pine'), 4, -7, None)]
    s += _island(A, 12, 33, items + growk + islek, 0, 100, .5, cls='st-zoom', plots=PK, islets=IK)
    s += f'<g class="st-in-l"><g class="st-rock">{B.sky_ship(-420, -170, .7)}</g></g><g class="st-bob"><g class="st-rock">{B.sky_ship(430, -250, .5)}</g></g>'
    s += _dragon(0, -300, .8, '#3FA87A', 'st-flyby') + _dragon(0, -360, .4, '#C8344A', 'st-flyby2')
    s += _burst(-330, -220, '#FFD84A', .4) + _burst(340, -250, '#4FF3FF', 1.2) + _burst(-160, -300, '#FF8FB0', 2.0) + _burst(200, -200, '#9BE37A', 2.8)
    s += _sparks(0, -80, 16, 480, '#FFE98A', 51)
    s += _cloudsea(A, 390)
    out.append(s)
    return [f'<div class="tr-sc"><svg viewBox="{VB}" preserveAspectRatio="xMidYMid slice">{b}</svg></div>' for b in out]
