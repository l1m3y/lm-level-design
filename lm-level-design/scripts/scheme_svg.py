#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draw the scheme of a location as an SVG picture, print its numbers and check it.

Usage:
    python3 scheme_svg.py scheme.json scheme.svg        (on Windows: python instead of python3)

Needs only Python 3. The data format and its conventions are in references/scheme.md of this skill.
The script prints zone areas, sizes against the camera frame and path lengths, and a WARNING for
everything in the data that cannot work: a route cut by a wall or a ledge, a room with no passage,
a lock that nothing opens, an event hidden behind a higher floor or a wall, two encounters in one screen.
"""
import collections
import html
import io
import json
import math
import sys

FLOORS = ["#efeadc", "#e2dccb", "#f5f1e6", "#d9d2bf"]      # zones are neutral: colour is kept for events
TERRAIN = {"cliff": "#8f887d", "mass": "#2f6d3c", "water": "#62a8de", "wall": "#4e3b2c",
           "building": "#a9876a", "path": "#d8c59a", "void": "#2a2622"}
WALLS = {"far": "#4e3b2c", "shared": "#8a705c", "near": "#d9cdbd"}
EVENTS = collections.OrderedDict([          # the kinds of events: colour and default name
    ("safe", ("#1f9d55", "Safe: start, checkpoint")), ("fight", ("#d62828", "Fight")),
    ("puzzle", ("#2b6fd6", "Mechanism, puzzle")), ("scene", ("#7a3fc4", "Scene")),
    ("reward", ("#c99400", "Reward")), ("exit", ("#444444", "Exit"))])
OBJECTS = ("lock", "door", "landmark", "oneway", "optional")
OPTIONAL = "#d9a300"                                  # an optional object: the player may skip it
LINKS = ["#b3541e", "#0c8599", "#c2255c"]             # optional objects that depend on each other share a colour
N4 = ((0, 1), (0, -1), (1, 0), (-1, 0))
CHAR_W = 0.66        # average width of a bold character, as a share of the font size
WALL_UP = 0.8        # height of a raised far wall in the isometric view, in cells


def esc(t):
    return html.escape(str(t), quote=True)


def wrap(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines or [""]


def mix(a, b, t):
    """Colour a with a share t of colour b."""
    return "#%02x%02x%02x" % tuple(int(round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t)) for i in (1, 3, 5))


def shade(col, f):
    r, g, b = int(col[1:3], 16), int(col[3:5], 16), int(col[5:7], 16)
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def main(src, dst):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    d = json.load(io.open(src, encoding="utf-8"))
    rows = d["grid"]
    H, W = len(rows), max(len(r) for r in rows)
    g = [list(r.ljust(W)) for r in rows]
    zones, terrain = d.get("zones", {}), d.get("terrain", {})
    iso = d.get("view", "top") in ("isometric", "iso")
    ratio = float(d.get("iso", {}).get("ratio", 0.5))
    mirror = bool(d.get("iso", {}).get("mirror", False))
    indoor = d.get("borders", "open") == "walls"
    opened = set(frozenset(p) for p in d.get("open", []))
    closed = set(frozenset(p) for p in d.get("closed", []))
    scale = d.get("scale")
    strings = {"path": "Player path", "legend": "Legend", "terrain": "Terrain and boundaries", "zones": "Zone names cut short",
               "wall": "Wall", "wall_far": "Far wall, faces the camera", "wall_near": "Camera-side wall, cut away",
               "ledge": "Ledge: a drop between two heights", "lock": "Lock, with the number of the event that opens it",
               "landmark": "Landmark", "oneway": "One-way drop", "camera": "Camera frame", "cells": "cells",
               "optional": "Optional object", "wall_shadow": "Floor hidden behind a standing camera-side wall"}
    given = dict(d.get("strings", {}))
    strings.update(given)
    names = d.get("legend", {})
    warnings = []

    def units(v):
        return "%g %s" % (round(v * scale["cell"], 2), scale.get("unit", "")) if scale else "%g" % v

    def zname(ch):
        v = zones[ch]
        return v.get("name", ch) if isinstance(v, dict) else v

    def zlevel(ch):
        v = zones[ch]
        return float(v.get("level", 0)) if isinstance(v, dict) else 0.0

    unknown = sorted({ch for r in g for ch in r if ch != " " and ch not in zones and ch not in terrain})
    if unknown:
        sys.exit("Grid characters with no entry in zones or terrain: " + " ".join(unknown))
    for ch, t in terrain.items():
        if t.get("kind") not in TERRAIN:
            sys.exit("Terrain %r has unknown kind %r. Kinds: %s" % (ch, t.get("kind"), ", ".join(TERRAIN)))
    objects, paths = d.get("objects", []), d.get("paths", [])
    obj_at = {}
    for o in objects:
        obj_at.setdefault((o["at"][1], o["at"][0]), o["kind"])
        if o["kind"] not in OBJECTS:
            warnings.append("object \"%s\" at [%d, %d] is not drawn. On the scheme an object is a lock, a door, a landmark, a one-way "
                            "drop or an optional object. Make it an event of a path, or leave it to the zone sheet" % (o["kind"], o["at"][0], o["at"][1]))
    doors = set(p for p, kd in obj_at.items() if kd in ("lock", "door"))
    drops = set(p for p, kd in obj_at.items() if kd == "oneway")
    step_cells = set((s["at"][1], s["at"][0]) for p in paths for s in p["steps"])
    for (r, c) in set(obj_at) | step_cells:
        if not (0 <= r < H and 0 <= c < W):
            sys.exit("Position [%d, %d] is outside the grid (%d columns, %d rows)" % (c, r, W, H))

    def inside(r, c):
        return 0 <= r < H and 0 <= c < W

    def kind(r, c):
        if not inside(r, c):
            return None
        ch = g[r][c]
        return "zone" if ch in zones else (terrain[ch]["kind"] if ch in terrain else None)

    def walk(r, c):
        return inside(r, c) and (kind(r, c) in ("zone", "path") or (r, c) in doors or (r, c) in step_cells)

    def components(test):
        seen, comps = set(), []
        for r in range(H):
            for c in range(W):
                if (r, c) in seen or not test(r, c):
                    continue
                ch, q, comp = g[r][c], [(r, c)], []
                seen.add((r, c))
                while q:
                    p = q.pop()
                    comp.append(p)
                    for dr, dc in N4:
                        nn = (p[0] + dr, p[1] + dc)
                        if inside(*nn) and nn not in seen and g[nn[0]][nn[1]] == ch:
                            seen.add(nn)
                            q.append(nn)
                comps.append((ch, comp))
        return comps

    # ---------------------------------------------------------------- heights, in cells
    hc = [[None] * W for _ in range(H)]
    for r in range(H):
        for c in range(W):
            ch = g[r][c]
            if ch in zones:
                hc[r][c] = zlevel(ch)
            elif ch in terrain and "level" in terrain[ch]:
                hc[r][c] = float(terrain[ch]["level"])
    step_up = {}                            # stairs: how much higher or lower the next cell may be
    for ch, comp in components(lambda r, c: kind(r, c) == "path" and hc[r][c] is None):
        cells = set(comp)
        near = [hc[r + dr][c + dc] for r, c in comp for dr, dc in N4 if kind(r + dr, c + dc) == "zone"]
        lo, hi = (min(near), max(near)) if near else (0.0, 0.0)
        dist = dict((p, 0) for p in comp if any(kind(p[0] + dr, p[1] + dc) == "zone" and abs(hc[p[0] + dr][p[1] + dc] - hi) < 1e-6
                                                for dr, dc in N4))
        q = collections.deque(dist)
        while q:
            p = q.popleft()
            for dr, dc in N4:
                n = (p[0] + dr, p[1] + dc)
                if n in cells and n not in dist:
                    dist[n] = dist[p] + 1
                    q.append(n)
        span = max(dist.values()) + 2.0 if dist else 2.0
        for p in comp:
            if hi - lo < 1e-6 or p not in dist:
                hc[p[0]][p[1]] = lo
            else:                           # a flight of steps from the upper zone down to the lower one
                hc[p[0]][p[1]] = hi - (hi - lo) * (dist[p] + 1) / span
                step_up[p] = (hi - lo) / span + 0.01
    for i in range(3):
        for r in range(H):
            for c in range(W):
                if hc[r][c] is None and g[r][c] != " ":
                    near = [hc[r + dr][c + dc] for dr, dc in N4
                            if inside(r + dr, c + dc) and hc[r + dr][c + dc] is not None and (i > 0 or walk(r + dr, c + dc))]
                    if near:
                        hc[r][c] = max(near)
    for r in range(H):
        for c in range(W):
            if hc[r][c] is None:
                hc[r][c] = 0.0
    rim = {}                                # a void is a pit: it lies below every floor, and its rim is the floor beside it
    pit = min([zlevel(ch) for ch in zones] or [0.0]) - 2.0
    for ch, comp in components(lambda r, c: kind(r, c) == "void"):
        beside = [hc[r + dr][c + dc] for r, c in comp for dr, dc in N4 if walk(r + dr, c + dc)]
        for q in comp:
            rim[q] = max(beside) if beside else 0.0
            hc[q[0]][q[1]] = pit

    # ---------------------------------------------------------------- boundaries and movement
    def is_wall(a, b):
        """A wall on the edge between two neighbouring zone cells."""
        cha, chb = g[a[0]][a[1]], g[b[0]][b[1]]
        if cha == chb or a in doors or b in doors or kind(*a) != "zone" or kind(*b) != "zone":
            return False
        pair = frozenset((cha, chb))
        return pair in closed or (indoor and pair not in opened)

    def passable(a, b):
        if not (walk(*a) and walk(*b)):
            return False
        if a not in drops and b not in drops:
            if abs(hc[a[0]][a[1]] - hc[b[0]][b[1]]) > max(step_up.get(a, 0.01), step_up.get(b, 0.01)):
                return False                # a ledge: only stairs lead from one height to another
        return not is_wall(a, b)

    def edge(x, n):
        """What is drawn on the edge of cell x toward its neighbour n: "outer", "shared" or None."""
        if kind(*x) not in ("zone", "void"):
            return None
        if not inside(*n) or g[n[0]][n[1]] == " ":
            return "outer" if indoor else None          # the walls of a room go round its pit too
        if kind(*x) == "void":                          # a pit is open only to the floor at its rim: a lower room is behind a wall
            return "outer" if indoor and walk(*n) and hc[n[0]][n[1]] < rim[x] - 1e-6 else None
        if kind(*n) != "zone" or abs(hc[x[0]][x[1]] - hc[n[0]][n[1]]) > 1e-6:
            return None
        return "shared" if is_wall(x, n) else None

    # The floor behind a standing camera-side wall is hidden until the wall is cut away. A ray from a cell toward
    # the camera (+column +row) rises by `rise` cells of height for each cell it crosses.
    rise = 1.4142 * ratio / math.sqrt(max(1e-6, 1.0 - ratio * ratio))
    wall_h = float(d.get("walls", {}).get("height", 0) or 0)
    shadow = set()
    if iso and wall_h > 0:
        def wall_base(a, b):
            for x, n in ((a, b), (b, a)):
                if inside(*x) and g[x[0]][x[1]] != " " and edge(x, n):
                    return rim.get(x, hc[x[0]][x[1]])
            return None

        for r in range(H):
            for c in range(W):
                k = 0
                while walk(r, c) and (r, c) not in shadow and inside(r + k, c + k):
                    a = (r + k, c + k)
                    for n in ((a[0] + 1, a[1]), (a[0], a[1] + 1)):
                        base = wall_base(a, n)
                        if base is not None and base + wall_h >= hc[r][c] + (k + 0.5) * rise:
                            shadow.add((r, c))
                    k += 1

    def bfs(a, b):
        q, prev = collections.deque([a]), {a: None}
        while q:
            p = q.popleft()
            if p == b:
                break
            for dr, dc in N4:
                n = (p[0] + dr, p[1] + dc)
                if n not in prev and passable(p, n):
                    prev[n] = p
                    q.append(n)
        if b not in prev:
            return None
        out, p = [], b
        while p:
            out.append(p)
            p = prev[p]
        return out[::-1]

    wallc = {}                              # wall cells in the isometric view: far, near or shared
    if iso:
        for r in range(H):
            for c in range(W):
                if kind(r, c) in ("wall", "building") and (r, c) not in doors:
                    up = walk(r, c - 1) or walk(r - 1, c)
                    down = walk(r, c + 1) or walk(r + 1, c)
                    wallc[(r, c)] = "shared" if up and down else "far" if down else "near" if up else None
        for _ in range(2):
            for (r, c), v in list(wallc.items()):
                if v is None:
                    nb = [wallc.get((r + dr, c + dc)) for dr, dc in N4]
                    if "far" in nb and "near" not in nb:
                        wallc[(r, c)] = "far"
                    elif "near" in nb and "far" not in nb:
                        wallc[(r, c)] = "near"
        for p, v in wallc.items():
            if v is None:
                wallc[p] = "shared"

    def top(r, c):
        if not inside(r, c) or g[r][c] == " ":
            return None
        return hc[r][c] + (WALL_UP if wallc.get((r, c)) == "far" else 0.0)

    # ---------------------------------------------------------------- geometry
    zcol = dict(d.get("colors", {}))
    for i, z in enumerate(zones):
        zcol.setdefault(z, FLOORS[i % len(FLOORS)])
    if iso:
        S = float(d.get("cell") or max(10.0, min(30.0, 1050.0 / ((W + H) * 0.7071))))
        k, lift = S * 0.7071, S * math.sqrt(max(0.0, 1.0 - ratio * ratio))
        ang = math.degrees(math.atan(ratio))

        def P(c, r, h=0.0):
            if mirror:
                c, r = r, c
            return ((c - r) * k, (c + r) * k * ratio - h * lift)

        def inv(x, y, h=0.0):
            u, v = x / k, (y + h * lift) / (k * ratio)
            c, r = (u + v) / 2.0, (v - u) / 2.0
            return (r, c) if mirror else (c, r)
    else:
        S = float(d.get("cell") or max(10, min(28, 1000 // W)))
        ang = 0.0

        def P(c, r, h=0.0):
            return (c * S, r * S)

        def inv(x, y, h=0.0):
            return (x / S, y / S)

    def center(r, c):
        return P(c + 0.5, r + 0.5, hc[r][c])

    def cell_col(r, c):
        ch, kd = g[r][c], kind(r, c)
        if kd == "zone":
            return mix(zcol[ch], "#000000", 0.16) if (r, c) in shadow else zcol[ch]
        if (r, c) in doors:
            return TERRAIN["path"]
        if kd in ("wall", "building") and iso:
            return WALLS[wallc[(r, c)]]
        return TERRAIN.get(kd)

    def poly(pts, fill, stroke=None, sw=0.6, extra=""):
        return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"%s/>' % (
            " ".join("%.1f,%.1f" % p for p in pts), fill, stroke or fill, sw, extra)

    def seg(p1, p2, col="#3a3a3a", sw=1.2, op=0.55, dash=""):
        return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-opacity="%.2f" stroke-width="%.1f"%s/>' % (
            p1[0], p1[1], p2[0], p2[1], col, op, sw, ' stroke-dasharray="%s"' % dash if dash else "")

    out, extent, drawn = [], [], set()
    cell_end = {}

    def texture(r, c):
        kd = kind(r, c)
        x, y = P(c + 0.5, r + 0.5, top(r, c))
        if kd == "mass":
            rx = S * 0.3
            out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#3f8a4c"/>' % (x, y, rx, rx * (ratio * 1.3 if iso else 1.0)))
        elif kd == "cliff":
            out.append('<path d="M%.1f %.1f l%.1f %.1f l%.1f %.1f" fill="none" stroke="#6f695f" stroke-width="1.4"/>'
                       % (x - S * 0.28, y + S * 0.2, S * 0.28, -S * 0.42, S * 0.28, S * 0.42))
        elif kd == "water":
            out.append('<path d="M%.1f %.1f q%.1f %.1f %.1f 0 t%.1f 0" fill="none" stroke="#e8f4ff" stroke-width="1.3"/>'
                       % (x - S * 0.4, y, S * 0.2, -S * 0.22, S * 0.4, S * 0.4))

    # ---------------------------------------------------------------- cells, walls, ledges
    if iso:
        order = sorted(((r, c) for r in range(H) for c in range(W) if g[r][c] != " "), key=lambda p: (p[0] + p[1], p[0]))
        for r, c in order:
            col = cell_col(r, c)
            if not col:
                continue
            h = top(r, c)
            A, B, Cc, D = P(c, r, h), P(c + 1, r, h), P(c + 1, r + 1, h), P(c, r + 1, h)
            extent.extend([A, B, Cc, D])
            # walls on the two far edges of the cell stand behind its floor
            for n, e1, e2, f in (((r, c - 1), (c, r), (c, r + 1), 0.82), ((r - 1, c), (c, r), (c + 1, r), 1.0)):
                t = edge((r, c), n)
                if t:
                    up = (WALL_UP if t == "outer" else WALL_UP * 0.45) + rim.get((r, c), h) - h
                    q = [P(e1[0], e1[1], h), P(e2[0], e2[1], h), P(e2[0], e2[1], h + up), P(e1[0], e1[1], h + up)]
                    out.append(poly(q, shade(WALLS["far" if t == "outer" else "shared"], f), "#2b2018", 0.8))
                    extent.extend(q)
                    drawn.add("far")
            for (nr, ncc), e1, e2, f in (((r + 1, c), (c, r + 1), (c + 1, r + 1), 0.82), ((r, c + 1), (c + 1, r + 1), (c + 1, r), 0.68)):
                hn = top(nr, ncc)
                hn = 0.0 if hn is None else hn
                if h > hn + 1e-6:
                    q = [P(e1[0], e1[1], h), P(e2[0], e2[1], h), P(e2[0], e2[1], hn), P(e1[0], e1[1], hn)]
                    out.append(poly(q, ("#6a5340" if f > 0.75 else "#5a4534") if wallc.get((r, c)) == "far" else shade(col, f)))
                    extent.extend(q)
            near = wallc.get((r, c)) == "near"
            out.append(poly([A, B, Cc, D], "#3f2f23" if wallc.get((r, c)) == "far" else col,
                            "#9c8b77" if near else None, 0.8 if near else 0.6, ' stroke-dasharray="3 3"' if near else ""))
            cell_end[(r, c)] = len(out)     # what lies on this floor is drawn right after it, under everything nearer
            for (nr, ncc), e1, e2 in (((r, c - 1), A, D), ((r - 1, c), A, B)):
                if inside(nr, ncc) and g[nr][ncc] not in (" ", g[r][c]) and abs((top(nr, ncc) or 0) - h) < 1e-6:
                    out.append(seg(e1, e2, sw=1.0, op=0.5))
            # a wall on a near edge is on the camera side: the game cuts it away, the picture keeps a dashed line
            hr = rim.get((r, c), h)
            for n, e1, e2 in (((r, c + 1), P(c + 1, r, hr), P(c + 1, r + 1, hr)), ((r + 1, c), P(c, r + 1, hr), P(c + 1, r + 1, hr))):
                if edge((r, c), n) == "outer":
                    out.append(seg(e1, e2, "#5b4636", 2.4, 0.95, "5 3"))
                    drawn.add("near")
            texture(r, c)
    else:
        for r in range(H):
            c = 0
            while c < W:
                ch, c2 = g[r][c], c
                while c2 < W and g[r][c2] == ch and ((r, c2) in doors) == ((r, c) in doors):
                    c2 += 1
                col = cell_col(r, c) if ch != " " else None
                if col:
                    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (c * S, r * S, (c2 - c) * S + 0.5, S + 0.5, col))
                c = c2
        lines = []
        for r in range(H):
            for c in range(W):
                if g[r][c] == " ":
                    continue
                texture(r, c)
                extent.extend([P(c, r), P(c + 1, r + 1)])
                for n, e1, e2 in (((r, c + 1), P(c + 1, r), P(c + 1, r + 1)), ((r + 1, c), P(c, r + 1), P(c + 1, r + 1)),
                                  ((r, c - 1), P(c, r), P(c, r + 1)), ((r - 1, c), P(c, r), P(c + 1, r))):
                    if edge((r, c), n):
                        lines.append(seg(e1, e2, WALLS["far"], 4.0, 1.0))
                        drawn.add("wall")
                    elif n[0] >= r and n[1] >= c and inside(*n) and g[n[0]][n[1]] != " ":
                        if abs(hc[n[0]][n[1]] - hc[r][c]) > 1e-6 and kind(r, c) != "path" and kind(*n) != "path":
                            lines.append(seg(e1, e2, "#1d1d1d", 2.6, 0.9, "6 3"))
                            drawn.add("ledge")
                        elif g[n[0]][n[1]] != g[r][c]:
                            out.append(seg(e1, e2))
        out += lines
        out.append('<rect x="0" y="0" width="%.1f" height="%.1f" fill="none" stroke="#333" stroke-width="1.5"/>' % (W * S, H * S))
    area_at = len(out)                      # the areas of events go under the path lines

    # ---------------------------------------------------------------- paths
    steps_all, lengths, soft, routes = [], [], [], {}

    def dashed(pi):                         # every path but the main one is dashed, unless the data says otherwise
        p = paths[pi]
        return p.get("style", "dashed" if pi > 0 and not p.get("continues") else "solid") == "dashed"
    prefix, count, sides = "", 0, 0
    for pi, p in enumerate(paths):
        if pi > 0 and not p.get("continues"):
            prefix, count, sides = "ABCDEFGHJKLMNPQRSTUVWXYZ"[sides % 24], 0, sides + 1
        dash = ' stroke-dasharray="9 6"' if dashed(pi) else ""
        pts = [(s["at"][1], s["at"][0]) for s in p["steps"]]
        total = 0
        for i in range(len(pts) - 1):
            route = bfs(pts[i], pts[i + 1])
            if route is None:
                warnings.append("%s: no way from [%d, %d] to [%d, %d]. A wall, a ledge or a gap is in the way: add a door, "
                                "a lock or stairs there, or correct the grid" % (p.get("name", "path"), pts[i][1], pts[i][0], pts[i + 1][1], pts[i + 1][0]))
                a, b = center(*pts[i]), center(*pts[i + 1])
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ff0033" stroke-width="3" stroke-dasharray="3 5"/>' % (a + b))
                continue
            total += len(route) - 1
            routes.setdefault(pi, []).extend(route)
            for r, c in route:
                x, y = center(r, c)
                soft.append((x - S * 0.45, y - S * 0.35, x + S * 0.45, y + S * 0.35))
            out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linejoin="round" '
                       'stroke-linecap="round" stroke-opacity="0.85"%s/>'
                       % (" ".join("%.1f,%.1f" % center(r, c) for r, c in route), p.get("color") or "#2b2b2b", dash))
        lengths.append((p.get("name", "path %d" % (pi + 1)), total))
        for s, pt in zip(p["steps"], pts):
            if s.get("text"):               # a step without text only bends the route
                count += 1
                num = prefix + str(count)
                if s.get("kind") not in EVENTS:
                    warnings.append("event %s has no kind. Kinds: %s" % (num, ", ".join(EVENTS)))
                steps_all.append((num, s["text"], pt, pi, s.get("kind"), s))
    fights = {}                             # the cells of each fight area
    for num, _, pt, _pi, kd, st in steps_all:
        if st.get("area"):
            c0, r0, c1, r1 = st["area"]
            block = [(r, c) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)]
            off = [q for q in block if not walk(*q)]
            if off:
                warnings.append("the area of event %s leaves the floor at [%d, %d]: an area lies on walkable cells" % (num, off[0][1], off[0][0]))
            elif max(hc[r][c] for r, c in block) - min(hc[r][c] for r, c in block) > 1e-6:
                warnings.append("the area of event %s covers two heights: keep it on one floor" % num)
            if pt not in block:
                warnings.append("event %s stands at [%d, %d], outside its own area: \"at\" is where the player enters the area" % (num, pt[1], pt[0]))
            if kd == "fight":
                fights[num] = set(block)
    for num, _, pt, _pi, kd, st in steps_all:
        if kd == "safe":
            a = st.get("area")
            mine = set((r, c) for r in range(a[1], a[3] + 1) for c in range(a[0], a[2] + 1)) if a else set([pt])
            for f, block in fights.items():
                if mine & block:
                    warnings.append("safe event %s lies inside the area of fight %s: move it, or make the area the floor the fight really takes" % (num, f))

    # A higher floor on the camera side hides the floor behind it. The camera looks along +column +row, and a
    # ray from a cell toward the camera rises by `rise` cells of height for each cell it crosses.
    hidden = {}                             # hidden walkable cell -> the cell that hides it
    if iso:
        for r in range(H):
            for c in range(W):
                if not walk(r, c):
                    continue
                n = 1
                while inside(r + n, c + n):
                    q = (r + n, c + n)
                    same_stairs = kind(r, c) == "path" and g[q[0]][q[1]] == g[r][c]      # the steps of one flight do not hide each other
                    if walk(*q) and not same_stairs and hc[q[0]][q[1]] >= hc[r][c] + (n - 0.5) * rise:
                        hidden[(r, c)] = q
                        break
                    n += 1

    def hider(cells):
        """The share of these cells that is hidden, and the name of what hides most of them."""
        hid = [hidden[q] for q in cells if q in hidden]
        if not hid:
            return 0.0, ""
        ch = collections.Counter(g[q[0]][q[1]] for q in hid).most_common(1)[0][0]
        return len(hid) / float(len(cells)), (zname(ch) if ch in zones else terrain.get(ch, {}).get("name", ch))

    for ch in zones:
        mine = [(r, c) for r in range(H) for c in range(W) if g[r][c] == ch]
        share, name = hider(mine)
        if share >= 0.1:
            warnings.append("zone \"%s\": %d%% of its floor is hidden from the camera by the higher floor of \"%s\" on its camera side. By default "
                            "a higher floor lies farther from the camera (I2): move one of them, or name the exception" % (zname(ch), round(100 * share), name))
    for pi, cells_ in routes.items():
        by = collections.OrderedDict()      # what hides the path -> the hidden cells
        for q in cells_:
            if q in hidden:
                by.setdefault(hider([q])[1], []).append(q)
        for name, hid in by.items():
            warnings.append("%s: %d cells of it are hidden from the camera by the higher floor of \"%s\", first at [%d, %d]. A way down leads "
                            "toward the camera" % (paths[pi].get("name", "path"), len(set(hid)), name, hid[0][1], hid[0][0]))
    for num, _, pt, _pi, kd, st in steps_all:
        a = st.get("area")
        cells_ = [(r, c) for r in range(a[1], a[3] + 1) for c in range(a[0], a[2] + 1)] if a else [pt]
        share, name = hider(cells_)
        if share:
            warnings.append("event %s: %d%% of it is hidden from the camera by the higher floor of \"%s\", which stands on the camera side. "
                            "Put the higher floor on the far side, or move the event out of its shadow" % (num, round(100 * share), name))
    for o in objects:
        q = (o["at"][1], o["at"][0])
        if o["kind"] in ("lock", "optional", "landmark") and q in hidden:
            warnings.append("the %s at [%d, %d] is hidden from the camera by the higher floor of \"%s\"" % (o["kind"], o["at"][0], o["at"][1], hider([q])[1]))
        if o["kind"] in ("optional", "landmark") and q in shadow:
            warnings.append("the %s \"%s\" at [%d, %d] stands in the shadow of a camera-side wall: the wall hides it until it is cut away. "
                            "Move it out of the shaded strip" % (o["kind"], o.get("label", ""), o["at"][0], o["at"][1]))
    for i, (num, _, pt, _pi, kd, st) in enumerate(steps_all):
        if pt in shadow and (i == 0 or not st.get("area")):
            warnings.append("%s at [%d, %d] stands in the shadow of a camera-side wall: the wall hides it until it is cut away. Move it out "
                            "of the shaded strip" % ("the start" if i == 0 else "event %s" % num, pt[1], pt[0]))

    # ---------------------------------------------------------------- events, locks, landmarks
    # An event is a number in the colour of its kind. An encounter takes a rectangle of the floor, a point
    # event takes one cell. A lock carries the number of the event that opens it. Nothing else is drawn.
    def ecol(kd):
        return EVENTS[kd][0] if kd in EVENTS else "#777777"

    def hit(b, others):
        return any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in others)

    def diamond(x, y):
        return ('<rect x="%.1f" y="%.1f" width="11" height="11" fill="#3d405b" stroke="#fff" stroke-width="1.6" '
                'transform="rotate(45 %.1f %.1f)"/>' % (x - 5.5, y - 5.5, x, y))

    def lockbox(x, y, n, tip=""):
        t = "<title>%s</title>" % esc(tip) if tip else ""
        return ('<rect x="%.1f" y="%.1f" width="18" height="16" rx="3" fill="#111" stroke="#fff" stroke-width="1.6">%s</rect>'
                '<text x="%.1f" y="%.1f" font-size="10.5" font-weight="700" text-anchor="middle" fill="#fff">%s</text>'
                % (x - 9, y - 8, t, x, y + 3.8, esc(n) if n else "–"))

    boxes, areas, things, numbers, tinted = [], [], [], [], []
    looks, groups = collections.OrderedDict(), []     # optional objects: (label, link) -> (colour, shape)
    for o in objects:
        if o["kind"] == "optional":
            link, key = o.get("link"), (o.get("label") or strings["optional"], o.get("link"))
            if link is not None and link not in groups:
                groups.append(link)
            if key not in looks:
                looks[key] = (OPTIONAL, 0) if link is None else (LINKS[groups.index(link) % len(LINKS)],
                                                                 sum(1 for k in looks if k[1] == link) % 3)
    for link in groups:
        if sum(1 for o in objects if o["kind"] == "optional" and o.get("link") == link) < 2:
            warnings.append("the link \"%s\" joins one object only: give the same link to the object it depends on" % link)

    def mark(x, y, col, shape, tip=""):
        """An optional object away from a cell: a box, a circle or a triangle."""
        t = "<title>%s</title>" % esc(tip) if tip else ""
        if shape == 1:
            return '<circle cx="%.1f" cy="%.1f" r="6.5" fill="%s" stroke="#ffffff" stroke-width="1.8">%s</circle>' % (x, y, col, t)
        if shape == 2:
            return ('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="#ffffff" stroke-width="1.8">%s</polygon>'
                    % (x - 7.5, y + 6, x + 7.5, y + 6, x, y - 7.5, col, t))
        return '<rect x="%.1f" y="%.1f" width="16" height="13" rx="2" fill="%s">%s</rect>' % (x - 8, y - 6.5, col, t)
    marked = set(st[2] for st in steps_all)
    opener = {}
    for st in steps_all:
        for q in st[5].get("opens", []):
            m = (q[1], q[0])
            if obj_at.get(m) != "lock":
                warnings.append("event %s: \"opens\" names [%d, %d], but no lock stands there" % (st[0], q[0], q[1]))
            opener[m] = st[0]
    for num, _, pt, pi, kd, st in steps_all:
        col, h = ecol(kd), hc[pt[0]][pt[1]]
        x, y = center(*pt)
        if st.get("area"):
            c0, r0, c1, r1 = st["area"]
            q = [P(c0, r0, h), P(c1 + 1, r0, h), P(c1 + 1, r1 + 1, h), P(c0, r1 + 1, h)]
            if iso:                         # cell by cell, so that a nearer and higher floor covers the area as it covers the floor
                for rr in range(r0, r1 + 1):
                    for cc in range(c0, c1 + 1):
                        hh = hc[rr][cc] if inside(rr, cc) else h
                        A, B, Cc, D = P(cc, rr, hh), P(cc + 1, rr, hh), P(cc + 1, rr + 1, hh), P(cc, rr + 1, hh)
                        frag = poly([A, B, Cc, D], mix(cell_col(rr, cc) or "#ffffff", col, 0.24) if inside(rr, cc) else col)
                        for on, e1, e2 in ((rr == r0, A, B), (rr == r1, D, Cc), (cc == c0, A, D), (cc == c1, B, Cc)):
                            if on:
                                frag += seg(e1, e2, col, 2.0, 1.0)
                        areas.append((0, (rr, cc), frag))
            else:
                areas.append((0, None, '<polygon points="%s" fill="%s" fill-opacity="0.24" stroke="%s" stroke-width="2" stroke-linejoin="round"/>'
                                 % (" ".join("%.1f,%.1f" % p for p in q), col, col)))
            extent.extend(q)
            for rr in range(r0, r1 + 1):
                for cc in range(c0, c1 + 1):
                    ax, ay = P(cc + 0.5, rr + 0.5, h)
                    tinted.append((ax - S * 0.45, ay - S * 0.35, ax + S * 0.45, ay + S * 0.35))
        else:
            q = [P(pt[1], pt[0], h), P(pt[1] + 1, pt[0], h), P(pt[1] + 1, pt[0] + 1, h), P(pt[1], pt[0] + 1, h)]
            areas.append((1, pt, '<polygon points="%s" fill="%s" fill-opacity="0.9" stroke="#ffffff" stroke-width="1.5" stroke-linejoin="round"/>'
                             % (" ".join("%.1f,%.1f" % p for p in q), col)))
            cellbox = (x - S * 0.5, y - S * 0.4, x + S * 0.5, y + S * 0.4)
            y -= S * (0.8 if iso else 1.0)
        tw = len(num) * 17 * 0.62
        for dx, dy in ((0, 0), (14, 0), (-14, 0), (0, -14), (14, -12), (-14, -12)):   # keep numbers off each other
            b = (x + dx - tw / 2 - 2, y + dy - 10, x + dx + tw / 2 + 2, y + dy + 10)
            if not hit(b, boxes):
                x, y = x + dx, y + dy
                break
        numbers.append('<text x="%.1f" y="%.1f" font-size="17" font-weight="800" text-anchor="middle" dominant-baseline="central" '
                       'fill="%s" stroke="#ffffff" stroke-width="4" stroke-opacity="0.95" paint-order="stroke">%s</text>'
                       % (x, y, shade(col, 0.72), esc(num)))
        boxes.append((x - tw / 2 - 3, y - 11, x + tw / 2 + 3, y + 11))
        if not st.get("area"):
            boxes.append(cellbox)
    for o in objects:
        cell = (o["at"][1], o["at"][0])
        x, y = center(*cell)
        if o["kind"] == "lock":
            if cell not in opener and cell not in marked:
                warnings.append("the lock at [%d, %d] is opened by nothing: name it in the \"opens\" of an event" % (o["at"][0], o["at"][1]))
            things.append(lockbox(x, y, opener.get(cell, ""), o.get("label", "")))
        elif o["kind"] == "landmark":
            things.append(diamond(x, y))
        elif o["kind"] == "optional":
            col, shape = looks[(o.get("label") or strings["optional"], o.get("link"))]
            if shape:
                things.append(mark(x, y, col, shape, o.get("label", "")))
            else:                           # the first shape is the cell itself, filled
                h = hc[cell[0]][cell[1]]
                q = [P(cell[1], cell[0], h), P(cell[1] + 1, cell[0], h), P(cell[1] + 1, cell[0] + 1, h), P(cell[1], cell[0] + 1, h)]
                areas.append((1, cell, '<polygon points="%s" fill="%s" stroke="#ffffff" stroke-width="1.5" stroke-linejoin="round"><title>%s</title></polygon>'
                                 % (" ".join("%.1f,%.1f" % p for p in q), col, esc(o.get("label", "")))))
                boxes.append((x - S * 0.5, y - S * 0.4, x + S * 0.5, y + S * 0.4))
                continue
        elif o["kind"] == "oneway":
            things.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#111" stroke="#fff" stroke-width="1.5"/>'
                          % (x - 7, y - 5, x + 7, y - 5, x, y + 7))
        else:
            continue
        boxes.append((x - 10, y - 10, x + 10, y + 10))
    at_index = collections.defaultdict(list)            # the tint of an area lies under the things that stand in it
    for layer, cell, frag in areas:
        at_index[cell_end.get(cell, area_at) if iso else area_at].append((layer, frag))
    for idx in sorted(at_index, reverse=True):
        out[idx:idx] = [frag for _, frag in sorted(at_index[idx], key=lambda t: t[0])]

    # ---------------------------------------------------------------- zone names
    def text(x, y, t, size, rot=0.0):
        tr = ' transform="rotate(%.1f %.1f %.1f)"' % (rot, x, y) if rot else ""
        return ('<text x="%.1f" y="%.1f" font-size="%d" font-weight="700" text-anchor="middle" dominant-baseline="central" '
                'fill="#5a554b" stroke="#ffffff" stroke-width="3.5" stroke-opacity="0.9" paint-order="stroke"%s>%s</text>'
                % (x, y, size, tr, esc(t)))

    labels, cutnames = [], {}

    def place(comp, name, sizes, h, must_fit=True):
        cells = set(comp)
        rs, cs = [p[0] for p in comp], [p[1] for p in comp]
        er, ec = max(rs) - min(rs) + 1, max(cs) - min(cs) + 1
        mr, mc = sum(rs) / float(len(rs)), sum(cs) / float(len(cs))
        near = sorted(comp, key=lambda p: (p[0] - mr) ** 2 + (p[1] - mc) ** 2)[:80]
        if iso:
            axis = ang if (ec >= er) != mirror else -ang
            rots = [0.0, axis] if min(er, ec) >= 7 else [axis, 0.0]
        else:
            rots = [0.0, 90.0] if er > ec else [0.0]
        for strict in (2, 1, 0):            # first on empty floor, then clear of path lines, then anywhere free
            for size in sizes:
                tw, th = len(name) * size * CHAR_W, size + 4
                for rot in rots:
                    a = math.radians(rot)
                    bw, bh = tw * abs(math.cos(a)) + th * abs(math.sin(a)), tw * abs(math.sin(a)) + th * abs(math.cos(a))
                    ex, ey = math.cos(a) * tw * 0.42, math.sin(a) * tw * 0.42
                    for r, c in near:
                        if strict == 2 and iso and ((r - 1, c) not in cells or (r, c - 1) not in cells):
                            continue
                        x, y = center(r, c)
                        ends = [inv(x - ex, y - ey, h), inv(x + ex, y + ey, h)]
                        if must_fit and any((int(math.floor(q[1])), int(math.floor(q[0]))) not in cells for q in ends):
                            continue
                        b = (x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2)
                        if not hit(b, boxes) and not (strict and hit(b, soft)) and not (strict == 2 and hit(b, tinted)):
                            boxes.append(b)
                            labels.append(text(x, y, name, size, rot))
                            return True
        return False

    zcomps = collections.defaultdict(list)
    for ch, comp in components(lambda r, c: kind(r, c) == "zone"):
        zcomps[ch].append(comp)
    for ch in zones:
        if ch not in zcomps:
            continue
        comp, name = max(zcomps[ch], key=len), zname(ch)
        if place(comp, name, (13, 11, 10), zlevel(ch)):
            continue
        # the name does not fit: its first word or a cut name on the map, the full name in the panel
        tries = ([name.split()[0]] if " " in name else []) + [name[:n] + "…" for n in range(len(name) - 1, 2, -1)]
        for t in tries:
            if place(comp, t, (10,), zlevel(ch)):
                cutnames[ch] = t
                break
        else:
            cutnames[ch] = name[:3] + "…"
            place(comp, cutnames[ch], (10,), zlevel(ch), must_fit=False)
    if not iso:
        for ch, comp in components(lambda r, c: kind(r, c) == "path"):
            if terrain[ch].get("name") and len(comp) >= 4:
                place(comp, terrain[ch]["name"], (11, 10), 0.0)
    out += labels + things + numbers

    # ---------------------------------------------------------------- camera frame, at the scale of the map
    cam = d.get("camera")
    if cam:
        cw, chh = float(cam["width"]) * S, float(cam["height"]) * S
        fx = min(q[0] for q in extent)
        fy = max(max(q[1] for q in extent), max([b[3] for b in boxes] or [0])) + 46
        grid = []
        if iso:
            n = int((cw + chh / ratio) / (S * 0.7071)) + 2
            for i in range(-n, n + 1):
                x1 = fx + cw / 2 + i * 2 * S * 0.7071
                grid.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1 - chh / ratio, fy - chh, x1 + chh / ratio, fy + chh))
                grid.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1 + chh / ratio, fy - chh, x1 - chh / ratio, fy + chh))
        else:
            for i in range(1, int(cam["width"]) + 1):
                grid.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (fx + i * S, fy, fx + i * S, fy + chh))
            for i in range(1, int(cam["height"]) + 1):
                grid.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (fx, fy + i * S, fx + cw, fy + i * S))
        out.append('<clipPath id="camclip"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f"/></clipPath>' % (fx, fy, cw, chh))
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#f6f6f4"/>' % (fx, fy, cw, chh))
        out.append('<g clip-path="url(#camclip)" stroke="#cfcfc8" stroke-width="1">%s</g>' % "".join(grid))
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#222" stroke-width="2" stroke-dasharray="8 5"/>' % (fx, fy, cw, chh))
        out.append('<circle cx="%.1f" cy="%.1f" r="5" fill="#222" stroke="#fff" stroke-width="1.5"/>' % (fx + cw / 2, fy + chh / 2))
        size = ("%s × %s" % (units(float(cam["width"])), units(float(cam["height"]))) if scale
                else "%g × %g %s" % (float(cam["width"]), float(cam["height"]), strings["cells"]))
        out.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="700" fill="#222">%s: %s</text>' % (fx, fy - 8, esc(strings["camera"]), esc(size)))
        extent.extend([(fx, fy - 22), (fx + cw, fy + chh)])
    else:
        warnings.append("no \"camera\" in the data: the camera frame is not drawn")

    # ---------------------------------------------------------------- side panel
    side, px, y = [], 0, 6

    def head(t, yy):
        side.append('<text x="%d" y="%d" font-size="14" font-weight="700" fill="#222">%s</text>' % (px, yy, esc(t)))
        return yy + 20

    def swatch(x0, yy, col, dash=False):
        return '<rect x="%d" y="%d" width="18" height="14" fill="%s" stroke="#333" stroke-width="0.8"%s/>' % (
            x0, yy - 12, col, ' stroke-dasharray="3 2"' if dash else "")

    def tint(x0, yy, col, w=18, h=14):
        return '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s" fill-opacity="0.24" stroke="%s" stroke-width="1.6"/>' % (
            x0, yy - h + 2, w, h, col, col)

    def rows_of(items, yy):
        for sw, nm in items:
            side.append(sw(px, yy))
            side.append('<text x="%d" y="%d" font-size="12" fill="#222">%s</text>' % (px + 26, yy, esc(nm)))
            yy += 21
        return yy + 10

    if paths:
        y = head(strings["path"], y)
    for pi, p in enumerate(paths):
        dash = ' stroke-dasharray="9 6"' if dashed(pi) else ""
        side.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#2b2b2b" stroke-width="3"%s/>'
                    '<text x="%d" y="%d" font-size="12" font-style="italic" fill="#444">%s</text>'
                    % (px, y - 4, px + 30, y - 4, dash, px + 38, y, esc(p.get("name", ""))))
        y += 22
        for num, t, _, pj, kd, _st in steps_all:
            if pj != pi:
                continue
            side.append(tint(px, y + 3, ecol(kd), 22, 18))
            side.append('<text x="%d" y="%d" font-size="11.5" font-weight="800" text-anchor="middle" fill="%s">%s</text>'
                        % (px + 11, y, shade(ecol(kd), 0.72), esc(num)))
            for line in wrap(t, 52):
                side.append('<text x="%d" y="%d" font-size="12.5" fill="#222">%s</text>' % (px + 30, y, esc(line)))
                y += 16
            y += 8
    if paths:
        y += 10
    used = [kd for kd in EVENTS if any(st[4] == kd for st in steps_all)]
    legend = [((lambda x0, yy, kd=kd: tint(x0, yy, ecol(kd))), names.get(kd) or EVENTS[kd][1]) for kd in used]
    kinds = set(o["kind"] for o in objects)
    loose = [name for (name, link) in looks if link is None]
    if loose:
        legend.append(((lambda x0, yy: mark(x0 + 9, yy - 5, OPTIONAL, 0)), ", ".join(loose)))
    for (name, link), (col, shape) in looks.items():
        if link is not None:
            legend.append(((lambda x0, yy, col=col, shape=shape: mark(x0 + 9, yy - 5, col, shape)), name))
    if "lock" in kinds:
        legend.append(((lambda x0, yy: lockbox(x0 + 9, yy - 5, "5")), strings["lock"]))
    if "landmark" in kinds:
        legend.append(((lambda x0, yy: diamond(x0 + 9, yy - 4)), strings["landmark"]))
    if "oneway" in kinds:
        legend.append(((lambda x0, yy: '<polygon points="%d,%d %d,%d %d,%d" fill="#111"/>' % (x0 + 2, yy - 10, x0 + 16, yy - 10, x0 + 9, yy + 2)), strings["oneway"]))
    if legend:
        y = head(strings["legend"], y)
        y = rows_of(legend, y)
    items = []
    for key, name in (("far", "wall_far"), ("near", "wall_near"), ("wall", "wall")):
        if key in drawn or key in wallc.values():
            items.append(((lambda x0, yy, key=key: swatch(x0, yy, WALLS.get(key, WALLS["far"]), key == "near")), strings[name]))
    if "ledge" in drawn:
        items.append(((lambda x0, yy: '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#1d1d1d" stroke-width="2.6" stroke-dasharray="6 3"/>'
                       % (x0, yy - 5, x0 + 18, yy - 5)), strings["ledge"]))
    if shadow:
        items.append(((lambda x0, yy: swatch(x0, yy, mix(FLOORS[0], "#000000", 0.16))), strings["wall_shadow"]))
    for ch in terrain:
        kd = terrain[ch]["kind"]
        if TERRAIN[kd] and any(ch in r for r in g) and not (iso and kd in ("wall", "building")):
            items.append(((lambda x0, yy, col=TERRAIN[kd]: swatch(x0, yy, col)), terrain[ch].get("name", ch)))
    if items:
        y = head(strings["terrain"], y)
        y = rows_of(items, y)
    if cutnames:
        y = head(strings["zones"], y)
        for ch, t in cutnames.items():
            side.append('<text x="%d" y="%d" font-size="12" fill="#222">%s = %s</text>' % (px, y, esc(t), esc(zname(ch))))
            y += 19

    # the headings of the picture follow the language of the data
    texts = [d.get("title", "")] + [zname(ch) for ch in zones] + [st[1] for st in steps_all]
    if any(ord(ch) > 127 and ch.isalpha() for t in texts for ch in t):
        walls_drawn = set(drawn) | set(wallc.values())
        need = [key for key, on in (("path", paths), ("legend", legend), ("terrain", items), ("camera", cam), ("zones", cutnames),
                                    ("lock", "lock" in kinds), ("landmark", "landmark" in kinds), ("oneway", "oneway" in kinds),
                                    ("wall_far", "far" in walls_drawn), ("wall_near", "near" in walls_drawn), ("wall", "wall" in walls_drawn),
                                    ("ledge", "ledge" in drawn), ("cells", cam and not scale), ("wall_shadow", shadow)) if on and key not in given]
        left = ['strings.%s ("%s")' % (key, strings[key]) for key in need] + ['legend.%s ("%s")' % (kd, EVENTS[kd][1]) for kd in used if kd not in names]
        if left:
            warnings.append("the texts of the data are not in English, but these headings of the picture still are: %s. "
                            "Give them in \"strings\" and \"legend\", in the language of the data" % ", ".join(left))

    # ---------------------------------------------------------------- page
    notes = d.get("notes", [])
    head_h = 44 + 16 * (1 + len(notes))
    allb = [(x, yy, x, yy) for x, yy in extent] + boxes
    minx, miny = min(b[0] for b in allb), min(b[1] for b in allb)
    maxx, maxy = max(b[2] for b in allb), max(b[3] for b in allb)
    dx, dy = 20 - minx, head_h - miny
    panel_x = maxx + dx + 28
    Wpx, Hpx = int(panel_x + 430), int(max(maxy + dy + 24, head_h + y + 16))
    page = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
            'font-family="Segoe UI, Arial, sans-serif">' % (Wpx, Hpx, Wpx, Hpx),
            '<rect width="%d" height="%d" fill="#ffffff"/>' % (Wpx, Hpx),
            '<text x="20" y="30" font-size="20" font-weight="700" fill="#222">%s</text>' % esc(d.get("title", "Scheme"))]
    for i, note in enumerate(notes):
        page.append('<text x="20" y="%d" font-size="12" fill="#666">%s</text>' % (50 + i * 16, esc(note)))
    page.append('<g transform="translate(%.1f %.1f)">' % (dx, dy))
    page += out
    page.append('</g><g transform="translate(%.1f %.1f)">' % (panel_x, head_h))
    page += side
    page.append('</g></svg>')
    io.open(dst, "w", encoding="utf-8").write("\n".join(page))

    # ---------------------------------------------------------------- numbers and checks
    count = collections.Counter(ch for r in g for ch in r)
    walkable = sum(1 for r in range(H) for c in range(W) if walk(r, c))
    cells = sum(v for ch, v in count.items() if ch != " ")
    print("Map: %d x %d cells, %d inside the map, %d walkable (%.0f%%)" % (W, H, cells, walkable, 100.0 * walkable / max(cells, 1)))
    def screens(c0, r0, c1, r1):
        """The size of a block of cells against the camera frame."""
        if not cam:
            return ""
        w, h = c1 - c0 + 1.0, r1 - r0 + 1.0
        if iso:
            w, h = (w + h) * 0.7071, (w + h) * 0.7071 * ratio
        return "%.1f x %.1f screens" % (w / float(cam["width"]), h / float(cam["height"]))

    print("Zones (cells, share of walkable, share of map, height, size on screen):")
    for ch in zones:
        parts = zcomps.get(ch, [])
        box = [f(q[i] for comp in parts for q in comp) for f, i in ((min, 1), (min, 0), (max, 1), (max, 0))] if parts else None
        print("  %-28s %5d  %5.1f%%  %5.1f%%  %s  %s" % (zname(ch), count[ch], 100.0 * count[ch] / max(walkable, 1),
                                                       100.0 * count[ch] / max(cells, 1), units(zlevel(ch)), screens(*box) if box else ""))
        if len(parts) != 1:
            warnings.append("zone \"%s\" %s" % (zname(ch), "is not on the grid" if not parts else "lies in %d separate pieces" % len(parts)))
        elif len(zones) > 1 and not any(passable(x, (x[0] + dr, x[1] + dc)) and g[x[0] + dr][x[1] + dc] != ch
                                        for x in parts[0] for dr, dc in N4 if inside(x[0] + dr, x[1] + dc)):
            warnings.append("zone \"%s\" has no passage: every side is a wall or a ledge. Mark a door, a lock or stairs" % zname(ch))
    if hidden:
        print("Hidden from the camera by a higher floor on the camera side (cells, share of the zone, behind what):")
        for ch in zones:
            mine = [q for comp in zcomps.get(ch, []) for q in comp]
            share, name = hider(mine)
            if share:
                print("  %-28s %5d  %5.1f%%  %s" % (zname(ch), round(share * len(mine)), 100.0 * share, name))
    print("Terrain (cells, share of map):")
    for ch in terrain:
        if count[ch]:
            print("  %-28s %5d  %5.1f%%" % (terrain[ch].get("name", ch), count[ch], 100.0 * count[ch] / max(cells, 1)))
    if shadow:
        print("In the shadow of standing camera-side walls (cells, share of the zone):")
        for ch in zones:
            mine = [q for comp in zcomps.get(ch, []) for q in comp]
            n = sum(1 for q in mine if q in shadow)
            if n:
                print("  %-28s %5d  %5.1f%%" % (zname(ch), n, 100.0 * n / len(mine)))
            if 4 * n >= len(mine):
                warnings.append("zone \"%s\": %d%% of its floor lies behind a standing camera-side wall. Nothing that stands there is seen, "
                                "furnishing included. Make the zone deeper, or keep that wall low" % (zname(ch), round(100.0 * n / len(mine))))

    def corners(st):
        c0, r0, c1, r1 = st[5]["area"]
        h = hc[st[2][0]][st[2][1]]
        return [P(c0, r0, h), P(c1 + 1, r0, h), P(c1 + 1, r1 + 1, h), P(c0, r1 + 1, h)]

    if cam:                                 # one screen holds one encounter and what belongs to it
        fw, fh = float(cam["width"]) * S, float(cam["height"]) * S
        enc = [st for st in steps_all if st[5].get("area") and st[4] in ("fight", "puzzle", "scene")]
        for i, a in enumerate(enc):
            for b in enc[i + 1:]:
                pts = corners(a) + corners(b)
                if (max(q[0] for q in pts) - min(q[0] for q in pts) <= fw * 0.75 and
                        max(q[1] for q in pts) - min(q[1] for q in pts) <= fh * 0.75):      # together, with room to spare
                    warnings.append("events %s and %s stand in one screen together. By default one screen holds one encounter and what "
                                    "belongs to it: move them apart, or say why they share a screen" % (a[0], b[0]))
        opt = [o for o in objects if o["kind"] == "optional" and o.get("label")]
        for i, a in enumerate(opt):
            for b in opt[i + 1:]:
                pa, pb = center(a["at"][1], a["at"][0]), center(b["at"][1], b["at"][0])
                if a["label"] == b["label"] and abs(pa[0] - pb[0]) <= fw / 2 and abs(pa[1] - pb[1]) <= fh / 2:
                    warnings.append("two optional objects \"%s\" at [%d, %d] and [%d, %d] are seen together. Spread them along the route "
                                    "(rule 13), or say why they stand together" % (a["label"], a["at"][0], a["at"][1], b["at"][0], b["at"][1]))
    with_area = [st for st in steps_all if st[5].get("area")]
    if with_area:
        print("Areas of events (cells, size on screen):")
        for st in with_area:
            c0, r0, c1, r1 = st[5]["area"]
            print("  %-28s %2d x %-2d  %s" % ((st[0] + " " + st[1])[:28], c1 - c0 + 1, r1 - r0 + 1, screens(c0, r0, c1, r1)))
    print("Paths (length):")
    for name, total in lengths:
        print("  %-28s %5d cells%s" % (name, total, " = " + units(total) if scale else ""))
    for w in warnings:
        print("WARNING: " + w)
    print("Written: " + dst)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
