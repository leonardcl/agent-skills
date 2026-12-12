#!/usr/bin/env python3
"""Check and draw a home or a room described in one JSON file, with the Python standard library only.

  floor_plan.py MODEL OUTDIR     a new OUTDIR with a scaled plan and a fit drawing of each level (SVG),
                                 schedule.md, fit.md and scene.json (geometry in metres for a 3D tool)
  floor_plan.py --check MODEL    every rule, worst first; exit 1 on any FAIL
  floor_plan.py --items          furniture catalogue: size and the clear space each item needs
  floor_plan.py --selftest       plants faults and asserts each one is caught

Format: references/plan-format.md. The numbers behind the rules: references/standards.md.
Exit codes: 0 done, 1 a FAIL from --check, 2 an input or output error. Nothing leaves the machine."""
import argparse, datetime, html, json, math, pathlib, re, sys
from collections import defaultdict, deque

CELL = 0.05

# type: (width, depth, height, clear space, tags). Local frame: width on x, back at -y, front at +y.
# clear space: side -> (smallest, recommended) metres; "sides": ("one"|"both", smallest, recommended).
# tags: flat (walk on it), up (above head height or on a wall), soft (may stand in another item's clear space),
# on (sits on a counter), under (may stand under one), out (outside).
BED = ("sides", "front")
ITEMS = {
 "bed_single": (1.0, 2.05, .5, {"sides": ("one", .45, .75)}, ""), "bed_double": (1.6, 2.1, .5, {"sides": ("both", .45, .75), "front": (.45, .75)}, ""),
 "bed_king": (1.8, 2.1, .5, {"sides": ("both", .45, .75), "front": (.45, .75)}, ""), "bunk": (1.0, 2.05, 1.7, {"sides": ("one", .45, .75)}, ""),
 "crib": (.7, 1.3, .9, {"front": (.45, .75)}, ""), "nightstand": (.45, .4, .5, {}, "soft"), "wardrobe": (1.8, .6, 2.2, {"front": (.6, .75)}, ""),
 "dresser": (1.0, .45, .8, {"front": (.6, .75)}, ""), "desk": (1.2, .6, .75, {"front": (.6, .9)}, ""), "bookshelf": (.9, .3, 1.9, {"front": (.45, .75)}, ""),
 "cabinet": (1.2, .4, .85, {"front": (.45, .75)}, ""), "tall_cabinet": (.6, .6, 2.2, {"front": (.6, .75)}, ""), "shoe_cabinet": (1.0, .35, 1.0, {"front": (.45, .75)}, ""),
 "bench": (1.1, .4, .45, {}, "soft"), "sofa2": (1.6, .88, .78, {"front": (.3, .4)}, ""), "sofa3": (2.1, .9, .78, {"front": (.3, .4)}, ""),
 "sofa_l": (2.6, 1.6, .78, {"front": (.3, .4)}, ""), "armchair": (.8, .82, .8, {"front": (.3, .4)}, "soft"), "coffee_table": (1.1, .6, .38, {}, "soft"),
 "side_table": (.45, .45, .5, {}, "soft"), "tv": (1.8, .4, .5, {}, ""), "rug": (2.4, 1.7, .012, {}, "flat"),
 "dining2": (.8, .7, .75, {"seats": (.6, .81)}, ""), "dining4": (1.3, .8, .75, {"seats": (.6, .81)}, ""), "dining6": (1.8, .9, .75, {"seats": (.6, .81)}, ""),
 "dining8": (2.3, 1.0, .75, {"seats": (.6, .81)}, ""), "dining_round": (1.1, 1.1, .75, {"seats": (.6, .81)}, ""), "stool": (.38, .38, .65, {}, "soft"),
 "counter": (2.0, .6, .9, {"front": (.9, 1.07)}, ""), "island": (1.8, .9, .9, {"front": (.9, 1.07)}, ""), "sink": (.8, .6, .9, {}, "on"), "hob": (.6, .6, .9, {}, "on"),
 "fridge": (.7, .7, 1.8, {"front": (.75, 1.07)}, ""), "oven_tall": (.6, .6, 2.2, {"front": (.75, 1.07)}, ""), "wall_cabinet": (1.6, .35, .7, {}, "up"), "hood": (.6, .5, .3, {}, "up"),
 "toilet": (.38, .68, .78, {"front": (.53, .76), "sides": ("both", .19, .26)}, ""), "squat": (.45, .6, .25, {"front": (.45, .6)}, ""), "basin": (.5, .42, .85, {"front": (.53, .76)}, ""),
 "vanity": (.9, .48, .85, {"front": (.53, .76)}, ""), "vanity2": (1.4, .5, .85, {"front": (.53, .76)}, ""), "shower": (.9, .9, 2.0, {"front": (.53, .76)}, "soft"),
 "bathtub": (1.6, .72, .55, {"front": (.53, .76)}, ""), "washer": (.6, .6, .85, {"front": (.6, .9)}, "under"), "dishwasher": (.6, .6, .85, {"front": (.6, .9)}, "under"), "oven": (.6, .58, .6, {"front": (.6, .9)}, "under"), "screen": (2.0, .05, 2.2, {}, ""), "laundry": (1.3, .62, .85, {"front": (.6, .9)}, ""),
 "piano": (1.5, .6, 1.2, {"front": (.6, .9)}, ""), "plant": (.4, .4, .9, {}, "soft"), "plant_tall": (.55, .55, 1.7, {}, "soft"), "floor_lamp": (.38, .38, 1.55, {}, "soft"),
 "pendant": (.4, .4, .3, {}, "up"), "ceiling_light": (.5, .5, .08, {}, "up"), "art": (.8, .04, .6, {}, "up"), "mirror": (.6, .04, .9, {}, "up"), "shelf_wall": (1.0, .24, .04, {}, "up"),
 "ac": (.85, .22, .3, {}, "up"), "curtain": (1.8, .1, 2.4, {}, "up"), "box": (1.0, 1.0, 1.0, {}, ""), "prayer_mat": (.7, 1.2, .012, {}, "flat"), "stairs": (.9, 3.0, 2.8, {}, ""),
 "car": (1.8, 4.5, 1.5, {}, "out"), "motorbike": (.75, 1.95, 1.1, {}, "out"), "bicycle": (.55, 1.75, 1.05, {}, "out"), "tree": (2.6, 2.6, 4.5, {}, "out"), "palm": (2.0, 2.0, 4.0, {}, "out"),
 "shrub": (.8, .8, .7, {}, "out"), "hedge": (2.0, .5, 1.1, {}, "out"), "fence": (2.0, .1, 1.5, {}, "out"), "gate": (3.0, .08, 1.5, {}, "out flat"), "outdoor_table": (1.2, .8, .74, {}, "out"),
 "lounger": (.7, 1.9, .4, {}, "out"), "pond": (2.0, 1.2, .05, {}, "out flat"), "stepping": (.6, .4, .04, {}, "out flat"), "water_tank": (1.0, 1.0, 1.3, {}, "out"), "ac_outdoor": (.8, .3, .6, {}, "out"),
 "washing_line": (1.8, .5, 1.6, {}, "out"), "post": (.2, .2, 2.8, {}, "out"),
}
Z_UP = {"wall_cabinet": 1.45, "hood": 1.55, "pendant": None, "ceiling_light": None, "art": 1.25, "mirror": 1.1, "shelf_wall": 1.4, "ac": None, "curtain": 0.0}
OUTDOOR = {"garden", "terrace", "carport", "balcony", "yard", "paving", "service_yard", "driveway"}
HABITABLE = {"living", "dining", "bedroom", "study", "kitchen", "family", "studio"}
PRIVATE = {"bedroom", "bath", "wc"}
WET = {"bath", "wc", "kitchen", "laundry", "wet_kitchen"}
FACE = {"down": 0, "left": 90, "up": 180, "right": 270}
COLOUR = {"facade": "#e8e2d6", "plinth": "#77716a", "frame": "#2f2d2b", "roof": "#70513f", "wall": "#f1ece3", "ceiling": "#f7f5f1", "wood": "#a67c52", "fabric": "#76806f",
          "metal": "#3b3a38", "counter": "#d6d0c5", "cabinet": "#e4ddd0", "accent": "#a8502f", "door": "#8a6644", "linen": "#efe9de"}


class Bad(Exception):
    """The file cannot be understood at all."""


# ---------------------------------------------------------------- plane geometry (x right, y down the plan)
def r3(p): return (round(p[0], 3), round(p[1], 3))
def edges(poly): return [(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))]
def signed(poly): return sum(a[0] * b[1] - b[0] * a[1] for a, b in edges(poly)) / 2
def area(poly): return abs(signed(poly))
def bbox(poly): xs, ys = [p[0] for p in poly], [p[1] for p in poly]; return min(xs), min(ys), max(xs), max(ys)
def rect_poly(r): x, y, w, d = r; return [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]


def inside(p, poly):
    x, y = p; c = False
    for (x1, y1), (x2, y2) in edges(poly):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c


def seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def inset(poly, dist):
    """Move edge i inwards by dist[i]; poly has positive signed area, so inwards is (-uy, ux)."""
    lines = []
    for (a, b), d in zip(edges(poly), dist):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        lines.append(((a[0] - uy * d, a[1] + ux * d), (ux, uy)))
    out = []
    for i in range(len(lines)):
        (p, u), (q, v) = lines[i - 1], lines[i]; den = u[0] * v[1] - u[1] * v[0]
        if abs(den) < 1e-9: out.append(q); continue
        t = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / den
        out.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return out


def rot(v, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def local_rect(it, x0, y0, x1, y1):
    """Rectangle given in the item's own frame, as plan points."""
    return [tuple(a + b for a, b in zip(it["at"], rot(p, it["rot"]))) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]


def footprint(it):
    if it["type"] in ("tree", "palm"): return local_rect(it, -.2, -.2, .2, .2)  # you walk under the crown
    return local_rect(it, -it["w"] / 2, -it["d"] / 2, it["w"] / 2, it["d"] / 2)


def clip_area(sub, rect):
    """Area of polygon sub inside axis-aligned rect (x0, y0, x1, y1)."""
    for axis, lim, keep in ((0, rect[0], 1), (0, rect[2], -1), (1, rect[1], 1), (1, rect[3], -1)):
        out = []
        for a, b in edges(sub):
            ia, ib = (a[axis] - lim) * keep >= 0, (b[axis] - lim) * keep >= 0
            if ia != ib:
                t = (lim - a[axis]) / (b[axis] - a[axis]); cut = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            if ia: out.append(a)
            if ia != ib: out.append(cut)
        sub = out
        if len(sub) < 3: return 0.0
    return area(sub)


# ---------------------------------------------------------------- loading
def load(path):
    try: home = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except ValueError as e: raise Bad("not valid JSON: %s" % e)
    return prepare(home)


def prepare(home):
    home["style"] = {**COLOUR, **home.get("style", {})}
    w = home.setdefault("walls", {}); w.setdefault("ext", .15); w.setdefault("int", .12)
    site = home.setdefault("site", {})
    site["north"] = float(site.get("north", 0))
    if "lot" in site: site["lot_poly"] = rect_poly(site["lot"]) if isinstance(site["lot"][0], (int, float)) else [tuple(p) for p in site["lot"]]
    if not home.get("levels"): raise Bad("no levels")
    seen = set()
    for n, lv in enumerate(home["levels"]):
        lv.setdefault("name", "Level %d" % (n + 1)); lv.setdefault("height", 2.8); lv.setdefault("slab", .2); lv.setdefault("id", "L%d" % (n + 1))
        if "z" not in lv: lv["z"] = 0.0 if n == 0 else home["levels"][n - 1]["z"] + home["levels"][n - 1]["height"] + lv["slab"]
        for k in ("rooms", "doors", "windows", "items", "open"): lv.setdefault(k, [])
        for r in lv["rooms"]:
            if "id" not in r: raise Bad("a room on %s has no id" % lv["name"])
            if r["id"] in seen: raise Bad("room id %r is used twice" % r["id"])
            seen.add(r["id"]); r.setdefault("name", r["id"]); r.setdefault("use", "other")
            if "rect" in r: r["poly"] = rect_poly(r["rect"])
            if len(r.get("poly", [])) < 3: raise Bad("room %s needs rect or poly" % r["id"])
            r["poly"] = [r3(p) for p in r["poly"]]
            if signed(r["poly"]) < 0: r["poly"].reverse()
            r["out"] = r["use"] in OUTDOOR; r["void"] = r["use"] == "void"
        build_walls(home, lv)
        for kind in ("doors", "windows"):
            for o in lv[kind]: place_opening(lv, o, kind)
        for it in lv["items"]: place_item(lv, it)
    for kind, letter in (("doors", "D"), ("windows", "W")):
        for i, o in enumerate((o for lv in home["levels"] for o in lv[kind]), 1): o["mark"] = "%s%d" % (letter, i)
    return home


def build_walls(home, lv):
    rooms = [r for r in lv["rooms"] if not r["out"]]; pts = {p for r in rooms for p in r["poly"]}; by = {r["id"]: r for r in lv["rooms"]}
    raw = defaultdict(list)
    for r in rooms:
        for a, b in edges(r["poly"]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < .01: raise Bad("room %s has two corners at the same point" % r["id"])
            on = sorted((((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L, p) for p in pts if seg_dist(p, a, b) < .004)
            cut = [p for _, p in on]
            for p, q in zip(cut, cut[1:]):
                if p != q: raw[tuple(sorted((p, q)))].append(r["id"])
    opened = {frozenset(x) for x in lv["open"]}; lv["walls"] = []
    for (a, b), ids in sorted(raw.items()):
        kind = "ext" if len(ids) == 1 else "int"
        if kind == "int":
            voids = [by[i]["void"] for i in ids]
            if frozenset(ids) in opened or all(voids): kind = "none"
            elif any(voids) and not any(by[i].get("walls") for i in ids if by[i]["void"]): kind = "rail"
        L = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-u[1], u[0])
        m = ((a[0] + b[0]) / 2 + n[0] * .03, (a[1] + b[1]) / 2 + n[1] * .03)
        pos = next((i for i in ids if inside(m, by[i]["poly"])), None); neg = next((i for i in ids if i != pos), None)
        th = {"ext": home["walls"]["ext"], "int": home["walls"]["int"], "rail": .05, "none": 0}[kind]
        lv["walls"].append({"a": a, "b": b, "len": L, "u": u, "n": n, "kind": kind, "th": th, "rooms": ids, "pos": pos, "neg": neg, "holes": []})
    for r in lv["rooms"]:
        if r["out"]: r["clear"] = r["poly"]; continue
        d = []
        for a, b in edges(r["poly"]):
            d.append(max([0] + [s["th"] / 2 for s in lv["walls"] if r["id"] in s["rooms"] and s["kind"] in ("ext", "int") and seg_dist(s["a"], a, b) < .01 and seg_dist(s["b"], a, b) < .01]))
        r["clear"] = inset(r["poly"], d)


def place_opening(lv, o, kind):
    if "at" not in o: raise Bad("a %s on %s has no at" % (kind[:-1], lv["name"]))
    o["kind"] = kind[:-1]; door = kind == "doors"
    o.setdefault("type", "swing" if door else "casement"); o.setdefault("w", .8 if door else 1.2)
    o.setdefault("h", 2.1 if door else 1.3); o.setdefault("sill", 0 if door else .9)
    best = min(((seg_dist(o["at"], s["a"], s["b"]), i) for i, s in enumerate(lv["walls"]) if s["kind"] in ("ext", "int", "rail")), default=(9, -1))
    if best[0] > .16:
        o["wall"] = None; return
    s = lv["walls"][best[1]]; o["wall"] = best[1]
    t = (o["at"][0] - s["a"][0]) * s["u"][0] + (o["at"][1] - s["a"][1]) * s["u"][1]; o["t"] = t
    o["c"] = (s["a"][0] + s["u"][0] * t, s["a"][1] + s["u"][1] * t)
    o["fits"] = t - o["w"] / 2 >= -.001 and t + o["w"] / 2 <= s["len"] + .001
    s["holes"].append(o)
    out = None
    if s["kind"] == "ext":
        side = 1 if s["pos"] is None else -1; p = (o["c"][0] + s["n"][0] * side * .3, o["c"][1] + s["n"][1] * side * .3)
        out = next((r["id"] for r in lv["rooms"] if r["out"] and inside(p, r["poly"])), "outside")
    o["rooms"] = [x for x in (s["pos"], s["neg"]) if x] + ([out] if out else [])
    if door and o["type"] in ("swing", "double"):
        into = o.get("into") or next((x for x in o["rooms"] if x not in ("outside",)), None); o["into"] = into
        o["side"] = 1 if into == s["pos"] or (into != s["neg"] and s["pos"] is None) else -1
        key = 0 if abs(s["u"][0]) > abs(s["u"][1]) else 1; low = s["u"][key] > 0
        want = o.get("hinge") or ("left" if key == 0 else "top"); o["hinge"] = want
        first = want in ("left", "top"); o["hinge_sign"] = (-1 if first else 1) * (1 if low else -1)


def place_item(lv, it):
    if it.get("type") not in ITEMS: raise Bad("unknown item type %r (home.py items lists them; use box for anything else)" % it.get("type"))
    W, D, H, zones, tags = ITEMS[it["type"]]
    it.setdefault("w", W); it.setdefault("d", D); it.setdefault("h", H); it["tags"] = tags.split()
    if "room" in it and "wall" in it and "at" not in it:
        r = next((r for r in lv["rooms"] if r["id"] == it["room"]), None)
        if not r: raise Bad("item %s names room %r, which is not on %s" % (it["type"], it["room"], lv["name"]))
        x0, y0, x1, y1 = bbox(r["clear"]); wall = it["wall"]; gap = it.get("gap", 0); hor = wall in ("top", "bottom")
        if wall not in ("top", "bottom", "left", "right"): raise Bad("item %s: wall must be top, bottom, left or right" % it["type"])
        span = (x1 - x0) if hor else (y1 - y0); al = it.get("along", "center"); half = it["w"] / 2
        t = {"start": half, "center": span / 2, "end": span - half}.get(al) if isinstance(al, str) else (al if al >= 0 else span + al)
        if t is None: raise Bad("item %s: along must be start, center, end or a number" % it["type"])
        back = it["d"] / 2 + gap
        it["at"] = {"top": (x0 + t, y0 + back), "bottom": (x0 + t, y1 - back), "left": (x0 + back, y0 + t), "right": (x1 - back, y0 + t)}[wall]
        it["rot"] = {"top": 0, "bottom": 180, "left": 270, "right": 90}[wall]
    if "at" not in it: raise Bad("item %s on %s needs at, or room and wall" % (it["type"], lv["name"]))
    it["at"] = r3(it["at"])
    if "rot" not in it: it["rot"] = FACE.get(it.get("face", "down"), 0)
    if it["type"] == "stairs":
        steps = it.setdefault("steps", max(3, math.ceil((lv["height"] + .2) / .18))); it.setdefault("rise", lv["height"] + .2)
        it["riser"] = it["rise"] / steps; it["going"] = it["d"] / max(1, steps - 1); it["h"] = it["rise"]
    z = it.get("z")
    if z is None:
        z = Z_UP.get(it["type"], 0.0)
        if z is None: z = lv["height"] - it["h"] - ({"pendant": .9, "ac": .25}.get(it["type"], 0))
    it["z"] = z; it["floor"] = not ({"flat", "up", "on"} & set(it["tags"])) and z < 1.9 and it["h"] > .1
    it["zones"] = zones; it["host"] = next((r["id"] for r in lv["rooms"] if inside(it["at"], r["poly"])), None)


# ---------------------------------------------------------------- sun
def sun(lat, lon, tz, day, hour):
    """Azimuth (clockwise from north) and height of the sun in degrees. day = day of year."""
    g = 2 * math.pi / 365 * (day - 1 + (hour - 12) / 24)
    eq = 229.18 * (.000075 + .001868 * math.cos(g) - .032077 * math.sin(g) - .014615 * math.cos(2 * g) - .040849 * math.sin(2 * g))
    dec = .006918 - .399912 * math.cos(g) + .070257 * math.sin(g) - .006758 * math.cos(2 * g) + .000907 * math.sin(2 * g) - .002697 * math.cos(3 * g) + .00148 * math.sin(3 * g)
    ha = math.radians((hour * 60 + eq + 4 * lon - 60 * tz) / 4 - 180); la = math.radians(lat)
    sh = math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(ha); el = math.asin(max(-1, min(1, sh)))
    az = math.atan2(-math.cos(dec) * math.sin(ha), math.sin(dec) * math.cos(la) - math.cos(dec) * math.sin(la) * math.cos(ha))
    return math.degrees(az) % 360, math.degrees(el)


def bearing(home, v):
    """Compass bearing of a plan direction; plan up points to site.north."""
    return (math.degrees(math.atan2(v[0], -v[1])) + home["site"]["north"]) % 360


def outward(s): return s["n"] if s["pos"] is None else (-s["n"][0], -s["n"][1])
def compass(b): return ("N", "NE", "E", "SE", "S", "SW", "W", "NW")[int((b + 22.5) // 45) % 8]


def roof_list(home):
    """The roofs with their outer rectangle (overhangs included) and eaves height."""
    top = home["levels"][-1]; res = []
    for r in home.get("roofs") or []:
        x, y, w, d = r["rect"]; o = r.get("overhang", .6); o = {k: o for k in ("top", "bottom", "left", "right")} if not isinstance(o, dict) else o
        res.append((r, (x - o.get("left", 0), y - o.get("top", 0), x + w + o.get("right", 0), y + d + o.get("bottom", 0)), r.get("z", top["z"] + top["height"])))
    return res


def sun_hours(home, lv, s, o):
    """Hours of direct sun on the middle of an opening between 08:00 and 16:00: (Mar, Jun, Dec). The home's own walls, roof edges
    and the given neighbours block it; trees and curtains do not."""
    st = home["site"]
    if "lat" not in st: return None
    tz = st.get("tz", round(st.get("lon", 0) / 15)); d = outward(s); z0 = lv["z"] + o["sill"] + o["h"] / 2; res = []
    solid = [(r["poly"], bbox(r["poly"]), l["z"] - l["slab"], l["z"] + l["height"]) for l in home["levels"] for r in l["rooms"] if not r["out"]] + [(rect_poly(n["rect"]), bbox(rect_poly(n["rect"])), 0, n["h"]) for n in st.get("neighbours", [])]
    top = max(q[3] for q in solid); roofs = roof_list(home); start = (o["c"][0] + d[0] * (s["th"] / 2 + .05), o["c"][1] + d[1] * (s["th"] / 2 + .05))
    for day in (80, 172, 355):
        h = 0
        for k in range(32):
            az, el = sun(st["lat"], st.get("lon", 0), tz, day, 8.125 + k / 4); b = math.radians(az - st["north"]); v = (math.sin(b), -math.cos(b))
            if el < 3 or (v[0] * d[0] + v[1] * d[1]) * math.cos(math.radians(el)) < .09: continue  # below the horizon, or sliding along the glass
            t, rise = .1, math.tan(math.radians(el)); free = True
            if o.get("shade") and o["h"] / 2 + .14 < rise * o["shade"] / max(.05, v[0] * d[0] + v[1] * d[1]): free = False
            while free and t < 30 and z0 + t * rise < top + .5:
                q = (start[0] + v[0] * t, start[1] + v[1] * t); z = z0 + t * rise
                if any(lo <= z <= hi and bb[0] <= q[0] <= bb[2] and bb[1] <= q[1] <= bb[3] and inside(q, poly) for poly, bb, lo, hi in solid): free = False
                if any(z - .2 * rise - .02 <= ez <= z and x0 <= q[0] <= x1 and y0 <= q[1] <= y1 for _, (x0, y0, x1, y1), ez in roofs): free = False
                t += .2
            h += .25 if free else 0
        res.append(h)
    return res


# ---------------------------------------------------------------- walking grid
class Grid:
    def __init__(self, home, lv):
        polys = [r["poly"] for r in lv["rooms"]]; bs = [bbox(p) for p in polys]
        self.x0, self.y0 = min(b[0] for b in bs) - .3037, min(b[1] for b in bs) - .3061  # off-grid, so no cell centre sits on a wall face
        self.W = int((max(b[2] for b in bs) + .3 - self.x0) / CELL) + 1; self.H = int((max(b[3] for b in bs) + .3 - self.y0) / CELL) + 1
        self.wall = bytearray(b"\1" * (self.W * self.H)); self.lv = lv
        for r in lv["rooms"]:
            if not r["void"]: self.paint(r["clear"], self.wall, 0)
        for s in lv["walls"]:
            if s["kind"] == "none":  # an open side; the clear outline may stand back from it when the rest of that side is wall
                e = home["walls"]["ext"] / 2 + .03; m = min(.1, s["len"] / 4)
                self.paint([(s["a"][0] + s["u"][0] * t + s["n"][0] * v, s["a"][1] + s["u"][1] * t + s["n"][1] * v) for t, v in ((m, -e), (s["len"] - m, -e), (s["len"] - m, e), (m, e))], self.wall, 0)
            for o in s["holes"]:
                if o["kind"] == "door": self.paint(self.opening(s, o), self.wall, 0)
        self.item = [None] * (self.W * self.H)
        for it in lv["items"]:
            if it["floor"]:
                for i in self.cells(footprint(it)): self.item[i] = it
        self.chair = bytearray(self.W * self.H)
        for it in lv["items"]:
            for poly in chair_polys(it):
                for i in self.cells(poly): self.chair[i] = 1

    def opening(self, s, o):
        h, w, t = s["th"] / 2 + .08, o["w"] / 2, o["c"]
        return [(t[0] + s["u"][0] * x + s["n"][0] * y, t[1] + s["u"][1] * x + s["n"][1] * y) for x, y in ((-w, -h), (w, -h), (w, h), (-w, h))]

    def cells(self, poly):
        a, b, c, d = bbox(poly); out = []
        for j in range(max(0, int((b - self.y0) / CELL)), min(self.H, int((d - self.y0) / CELL) + 2)):
            for i in range(max(0, int((a - self.x0) / CELL)), min(self.W, int((c - self.x0) / CELL) + 2)):
                if inside((self.x0 + (i + .5) * CELL, self.y0 + (j + .5) * CELL), poly): out.append(j * self.W + i)
        return out

    def paint(self, poly, arr, v):
        for i in self.cells(poly): arr[i] = v

    def at(self, p):
        i, j = int((p[0] - self.x0) / CELL), int((p[1] - self.y0) / CELL)
        return j * self.W + i if 0 <= i < self.W and 0 <= j < self.H else None

    def walkable(self, radius, chairs=True):
        W, H = self.W, self.H; blocked = bytearray(1 if self.wall[i] or (self.item[i] is not None and self.item[i]["type"] != "shower") or (chairs and self.chair[i]) else 0 for i in range(W * H)); out = bytearray(blocked)
        k = int(radius / CELL); disk = [(x, y) for x in range(-k, k + 1) for y in range(-k, k + 1) if math.hypot(x, y) * CELL < radius - .001]
        for j in range(H):
            for i in range(W):
                c = j * W + i
                if not blocked[c]: continue
                if 0 < i < W - 1 and 0 < j < H - 1 and blocked[c - 1] and blocked[c + 1] and blocked[c - W] and blocked[c + W]: continue
                for x, y in disk:
                    if 0 <= i + x < W and 0 <= j + y < H: out[(j + y) * W + i + x] = 1
        return out

    def flood(self, blocked, seeds):
        seen = bytearray(self.W * self.H); q = deque(s for s in seeds if s is not None and not blocked[s])
        for s in q: seen[s] = 1
        while q:
            c = q.popleft(); i = c % self.W
            for n in ((c - 1) if i else None, (c + 1) if i < self.W - 1 else None, c - self.W, c + self.W):
                if n is not None and 0 <= n < len(seen) and not seen[n] and not blocked[n]: seen[n] = 1; q.append(n)
        return seen

    def near(self, p, blocked, reach=.6):
        """Open cell closest to a point, for standing just inside a door."""
        best = None; k = int(reach / CELL); c = self.at(p)
        if c is None: return None
        i0, j0 = c % self.W, c // self.W
        for x in range(-k, k + 1):
            for y in range(-k, k + 1):
                i, j = i0 + x, j0 + y
                if 0 <= i < self.W and 0 <= j < self.H and not blocked[j * self.W + i]:
                    d = x * x + y * y
                    if best is None or d < best[0]: best = (d, j * self.W + i)
        return best and best[1]


def zone_rects(it):
    """Clear spaces of an item: (name, smallest, recommended, f(depth) -> plan rectangle, both/one group)."""
    w, d = it["w"] / 2, it["d"] / 2; out = []
    side = {"front": lambda k: local_rect(it, -w, d, w, d + k), "back": lambda k: local_rect(it, -w, -d - k, w, -d),
            "left": lambda k: local_rect(it, -w - k, -d, -w, d), "right": lambda k: local_rect(it, w, -d, w + k, d)}
    for name, v in it["zones"].items():
        if name == "front":
            if it["type"] == "sofa_l": side_f = lambda k: local_rect(it, -w, d - .7, w - .9, d - .7 + k)
            else: side_f = side["front"]
            out.append(("front", v[0], v[1], side_f, "all"))
        elif name == "sides":
            for s in ("left", "right"): out.append((s, v[1], v[2], side[s], v[0]))
        elif name == "seats":
            for s in it.get("seats", {"dining2": ["left", "right"], "dining_round": ["front", "back", "left", "right"]}.get(it["type"], ["front", "back"])): out.append((s, v[0], v[1], side[s], "all"))
    return out


def under(a, b):
    """One of the two stands under the other's worktop."""
    return any("under" in x["tags"] and y["type"] in ("counter", "island") for x, y in ((a, b), (b, a)))


def chair_polys(it):
    """Chairs drawn with a table or desk, pushed in."""
    if it["type"].startswith("dining"): at = [(x, y) for x, y, _ in chairs(it)]
    elif it["type"] == "desk": at = [(0, it["d"] / 2 + .12)]
    else: return []
    return [local_rect(it, x - .21, y - .21, x + .21, y + .21) for x, y in at]


def find_entry(home):
    """(level, door) of the front door: the one marked entry, else the first door to the outside."""
    lv = home["levels"][0]; out = {r["id"] for r in lv["rooms"] if r["out"]} | {"outside"}; c = [o for o in lv["doors"] if o["wall"] is not None and set(o["rooms"]) & out]
    return next(((lv, o) for o in c if o.get("entry")), (lv, c[0]) if c else None)


def level_seeds(home, n, g, blocked):
    """Where walking starts on a level: inside the front door, or at the top of the stairs."""
    lv = home["levels"][n]; res = []; entry = find_entry(home)
    if n == 0 and entry:
        o = entry[1]; s = lv["walls"][o["wall"]]; k = -1 if outward(s) == s["n"] else 1
        res.append(g.near((o["c"][0] + s["n"][0] * k * .45, o["c"][1] + s["n"][1] * k * .45), blocked))
    for it in home["levels"][n - 1]["items"] if n else []:
        to = next((r for r in lv["rooms"] if r["id"] == it.get("to")), None)
        if it["type"] == "stairs" and to: res.append(g.near(nearest_in(to, stair_top(it)), blocked, 1.2))
    return res


def clear_depth(g, it, rect, limit):
    """Free distance in front of one side of an item, in 5 cm steps. A bed side may lose a third of its length (at the head)."""
    k, tol = 0.0, .36 if it["type"] in ("bed_single", "bed_double", "bed_king", "bunk") else .04
    while k + CELL <= limit + 1e-6:
        strip = [c for c in g.cells(rect(k + CELL)) if c not in g._seen]; bad = 0
        for c in strip:
            o = g.item[c]
            if g.wall[c] or (o is not None and o is not it and "soft" not in o["tags"] and not under(it, o)): bad += 1
        if strip and bad / len(strip) > tol: break
        g._seen.update(strip); k += CELL
    return round(k, 2)


# ---------------------------------------------------------------- rules
def check(home):
    out = []
    def add(level, rule, where, text): out.append((level, rule, where, text))
    site, country, people = home["site"], home.get("country", ""), home.get("people", 0)
    levels = home["levels"]; indoor = 0.0; graph = defaultdict(set); entry = find_entry(home); names = {r["id"]: r["name"] for lv in levels for r in lv["rooms"]}
    use = {r["id"]: r["use"] for lv in levels for r in lv["rooms"]}; use["outside"] = "outside"
    for n, lv in enumerate(levels):
        L = lv["name"]; by = {r["id"]: r for r in lv["rooms"]}
        walled = [r for r in lv["rooms"] if not r["out"]]
        # shape
        for i, a in enumerate(lv["rooms"]):
            for b in lv["rooms"][i + 1:]:
                ov = overlap(a["poly"], b["poly"])
                if ov > .02: add("FAIL", "overlap", L, "%s and %s overlap by %.2f m2; shared walls need identical coordinates" % (a["name"], b["name"], ov))
        for r in walled:
            if not r["void"]: indoor += area(r["poly"])
            for s in lv["walls"]:
                if s["kind"] == "ext" and r["id"] in s["rooms"]:
                    m = ((s["a"][0] + s["b"][0]) / 2, (s["a"][1] + s["b"][1]) / 2); p = (m[0] + outward(s)[0] * .12, m[1] + outward(s)[1] * .12)
                    for o in walled:
                        if o is not r and (inside(p, o["poly"]) or (s["len"] > .2 and near_parallel(s, o))):
                            add("FAIL", "gap", L, "%s and %s leave a thin gap near (%.2f, %.2f); make the shared wall identical" % (r["name"], o["name"], *m)); break
        if "lot_poly" in site:
            lot = site["lot_poly"]; within = lambda p: inside(p, lot) or any(seg_dist(p, a, b) < .011 for a, b in edges(lot)); x0, y0, x1, y1 = bbox(lot); sb = site.get("setback", {}); told = set()
            for r in lv["rooms"]:
                if any(not within(p) for p in r["poly"]): add("FAIL", "lot", L, "%s goes past the lot line" % r["name"]); told.add(r["id"])
            for s in lv["walls"]:
                if s["kind"] != "ext" or s["rooms"][0] in told: continue
                d, k = outward(s), s["th"] / 2; face = [(p[0] + d[0] * k, p[1] + d[1] * k) for p in (s["a"], s["b"])]; nm = next(r["name"] for r in lv["rooms"] if r["id"] == s["rooms"][0])
                if any(not within(p) for p in face): add("FAIL", "lot", L, "the outer face of a wall of %s crosses the lot line; move the wall line in by half its thickness (%.3f m)" % (nm, k)); told.add(s["rooms"][0])
                for key, v in (("left", min(p[0] for p in face) - x0), ("top", min(p[1] for p in face) - y0), ("right", x1 - max(p[0] for p in face)), ("bottom", y1 - max(p[1] for p in face))):
                    if key in sb and v < sb[key] - .011 and (d[0] if key in ("left", "right") else d[1]) * (-1 if key in ("left", "top") else 1) > .5: add("FAIL", "setback", L, "%s: the outer wall face is %.2f m from the %s lot line, the setback is %.2f m" % (nm, v, key, sb[key]))
        # openings
        for o in lv["doors"] + lv["windows"]:
            w = "%s at (%.2f, %.2f)" % (o["kind"], *o["at"])
            if o["wall"] is None: add("FAIL", "opening", L, w + " is not on any wall"); continue
            s = lv["walls"][o["wall"]]
            if not o["fits"]: add("FAIL", "opening", L, "%s is %.2f m wide and does not fit its %.2f m wall" % (w, o["w"], s["len"]))
            for p in s["holes"]:
                if p is not o and id(p) > id(o) and abs(p["t"] - o["t"]) < (p["w"] + o["w"]) / 2 - .001 and p["sill"] < o["sill"] + o["h"] and o["sill"] < p["sill"] + p["h"]: add("FAIL", "opening", L, "%s overlaps another opening" % w)
            if o["sill"] + o["h"] > lv["height"] + .001: add("FAIL", "opening", L, "%s reaches %.2f m, the ceiling is %.2f m" % (w, o["sill"] + o["h"], lv["height"]))
            if o["kind"] == "window":
                if s["kind"] != "ext" and not o.get("internal"): add("FAIL", "opening", L, w + ' is on an inside wall; move it or mark "internal": true')
                if lv["z"] > .6 and o["sill"] < .89 and not o.get("fixed") and not o.get("rail"): add("WARN", "fall", L, "%s is %.1f m above ground with a sill of %.2f m; raise it to 0.90 m, fix it shut (\"fixed\": true), or add a rail (\"rail\": true)" % (w, lv["z"], o["sill"]))
                if s["kind"] == "ext" and "lot_poly" in site:
                    gap = lot_gap(site, o["c"], outward(s))
                    street = site.get("street")
                    if gap is not None and gap < 1.0 and not faces_street(outward(s), street): add("WARN", "lot-window", L, "%s faces the lot line at %.2f m; a neighbour's wall could close it" % (w, gap))
            elif o["type"] != "garage":
                if o["w"] < .7: add("FAIL", "door", L, "%s is %.2f m wide" % (w, o["w"]))
                elif o["w"] < .8 and not {use.get(x) for x in o["rooms"]} & {"bath", "wc", "storage", "laundry", "wardrobe"}: add("WARN", "door", L, "%s is %.2f m; 0.80 m clear is the access figure" % (w, o["w"]))
        for o in lv["doors"]:
            if o["wall"] is None: continue
            a = o["rooms"]
            if len(a) == 2: graph[a[0]].add(a[1]); graph[a[1]].add(a[0])
        for pair in lv["open"]:
            if len(pair) != 2 or any(x not in by for x in pair): add("FAIL", "open", L, "open pair %s names a room that is not on this level" % pair); continue
            if not any(s["kind"] == "none" and set(s["rooms"]) == set(pair) for s in lv["walls"]): add("FAIL", "open", L, "%s and %s do not share a wall" % tuple(pair))
            graph[pair[0]].add(pair[1]); graph[pair[1]].add(pair[0])
        if n == 0:
            for r in lv["rooms"]:
                if r["out"] and not r.get("enclosed"): graph[r["id"]].add("outside"); graph["outside"].add(r["id"])
        for it in lv["items"]:
            if it["type"] == "stairs":
                if it.get("to") in names and it["host"]: graph[it["host"]].add(it["to"]); graph[it["to"]].add(it["host"])
                stair_rules(home, n, it, add)
    # reach and privacy
    if entry is None: add("FAIL", "entry", levels[0]["name"], 'no door to the outside; mark the front door "entry": true')
    else:
        start = [x for x in entry[1]["rooms"] if x != "outside"][0]
        def walk(block):
            seen, q = {start}, deque([start])
            while q:
                c = q.popleft()
                if c != start and c in block: continue
                for k in graph[c]:
                    if k not in seen: seen.add(k); q.append(k)
            return seen
        free, decent = walk(set()), walk({i for i, u in use.items() if u in PRIVATE or u == "outside"})
        for lv in levels:
            for r in lv["rooms"]:
                if r["void"] or r["out"]: continue
                if r["id"] not in free: add("FAIL", "reach", lv["name"], "%s cannot be reached from the front door%s" % (r["name"], "" if lv is levels[0] else ' (stairs need "to": a room id upstairs)'))
                elif r["id"] not in decent and r["use"] not in {"bath", "wc", "wardrobe", "storage", "balcony"}: add("FAIL", "privacy", lv["name"], "%s is only reachable through a bedroom, a bathroom or the outside" % r["name"])
                elif r["id"] not in decent and r["use"] in {"bath", "wc"} and not any(x in {"bath", "wc"} for x in [use[i] for i in decent]): add("WARN", "privacy", lv["name"], "every bathroom is inside a bedroom; guests have none")
    # rooms, light, furniture
    tot_hall = 0.0; sleep = 0
    for n, lv in enumerate(levels):
        L = lv["name"]; by = {r["id"]: r for r in lv["rooms"]}; g = Grid(home, lv)
        if lv["height"] < 2.1: add("FAIL", "ceiling", L, "ceiling %.2f m; Korea's legal minimum is 2.10 m" % lv["height"])
        elif lv["height"] < 2.3: add("WARN", "ceiling", L, "ceiling %.2f m; the UK space standard asks 2.30 m" % lv["height"])
        elif country == "id" and lv["height"] < 2.8: add("WARN", "ceiling", L, "ceiling %.2f m; Kepmen 403/2002 is based on an average of 2.80 m" % lv["height"])
        group = groups(lv)
        for r in lv["rooms"]:
            if r["out"] or r["void"]: continue
            x0, y0, x1, y1 = bbox(r["clear"]); A = area(r["clear"]); nar = min(x1 - x0, y1 - y0)
            if r["use"] in ("hall", "corridor", "stairs", "entry"): tot_hall += area(r["poly"])
            if r["use"] in ("hall", "corridor"):
                if nar < .75: add("FAIL", "hall", L, "%s is %.2f m wide" % (r["name"], nar))
                elif nar < .9: add("WARN", "hall", L, "%s is %.2f m wide; 0.90 m is the access figure" % (r["name"], nar))
            if r["use"] == "bedroom":
                sleep += 1
                if A < 7.5 or nar < 2.15: add("WARN", "bedroom", L, "%s is %.1f m2 and %.2f m wide; the UK figure for one person is 7.5 m2 and 2.15 m" % (r["name"], A, nar))
                elif any(i["host"] == r["id"] and i["type"] in ("bed_double", "bed_king") for i in lv["items"]) and (A < 11.5 or nar < 2.55): add("NOTE", "bedroom", L, "%s is %.1f m2 and %.2f m wide; the UK figure for two people is 11.5 m2 and 2.55 m" % (r["name"], A, nar))
        for ids in group:
            rs = [by[i] for i in ids]
            if not any(r["use"] in HABITABLE for r in rs): continue
            A = sum(area(r["clear"]) for r in rs); glass = vent = 0.0; dirs = set()
            for s in lv["walls"]:
                if s["kind"] != "ext" or not set(s["rooms"]) & set(ids): continue
                for o in s["holes"]:
                    lit = o["kind"] == "window" or o.get("glass") or o["type"] in ("glass", "glass_slide")
                    if lit:
                        glass += o["w"] * o["h"]; vent += o["w"] * o["h"] * (0 if o.get("fixed") else o.get("vent", .5 if o["type"] in ("slide", "glass_slide", "sliding") else .9))
                        if not o.get("fixed"): dirs.add(compass(bearing(home, outward(s))))
            nm = " + ".join(r["name"] for r in rs)
            if country == "id" and "lat" in site:
                sunny = [sun_hours(home, lv, s, o) for s in lv["walls"] if s["kind"] == "ext" and set(s["rooms"]) & set(ids) for o in s["holes"] if o["kind"] == "window" or o["type"] in ("glass", "glass_slide")]
                if max((max(x) for x in sunny), default=0) < 1: add("NOTE", "sun", L, "%s gets less than one hour of direct sun in March, June and December; Kepmen 403/2002 is quoted as asking one hour a day" % nm)
            if glass < A / 10 - .005: add("FAIL" if country == "kr" else "WARN", "daylight", L, "%s has %.1f m2 of glass for %.1f m2 of floor (%.0f%%); 10%% is the target" % (nm, glass, A, 100 * glass / A))
            if vent < A / 20 - .005: add("FAIL" if country == "kr" else "WARN", "air", L, "%s can open %.1f m2 of window for %.1f m2 of floor (%.0f%%); 5%% is the target" % (nm, vent, A, 100 * vent / A))
            elif len(dirs) == 1: add("NOTE", "air", L, "%s opens to one side only (%s); no cross breeze of its own" % (nm, dirs.pop()))
        # walking
        tight, easy, bare = g.walkable(.30), g.walkable(.37), g.walkable(.30, chairs=False); comfy = {}
        for r in lv["rooms"]:
            if r["out"] or r["void"]: continue
            sd = []
            for o in lv["doors"]:
                if o["wall"] is None or r["id"] not in o["rooms"]: continue
                s = lv["walls"][o["wall"]]; k = 1 if s["pos"] == r["id"] else -1; sd.append(g.near((o["c"][0] + s["n"][0] * k * .5, o["c"][1] + s["n"][1] * k * .5), easy, .3))
            for s in lv["walls"]:
                if s["kind"] == "none" and r["id"] in s["rooms"]: sd.append(g.near(((s["a"][0] + s["b"][0]) / 2, (s["a"][1] + s["b"][1]) / 2), easy, .5))
            comfy[r["id"]] = g.flood(easy, sd)
        seeds = level_seeds(home, n, g, tight)
        reach = g.flood(tight, seeds) if seeds else None; sit = g.flood(bare, level_seeds(home, n, g, bare)) if seeds else None
        for r in lv["rooms"]:
            if r["void"] or r["out"] or reach is None: continue
            cells = g.cells(r["clear"])
            if cells and not any(reach[c] for c in cells): add("FAIL", "walk", L, "you cannot walk into %s: a 0.60 m wide path is blocked" % r["name"])
        for it in lv["items"]:
            t = it.get("name") or it["type"]; where = by[it["host"]]["name"] if it["host"] in by else None
            if where is None:
                if "out" not in it["tags"]: add("FAIL", "item", L, "%s at (%.2f, %.2f) is in no room" % (t, *it["at"]))
                continue
            if it["type"] == "stairs": continue
            if it["floor"]:
                cells = g.cells(footprint(it)); hit = sum(1 for c in cells if g.wall[c]); others = {id(o): o for o in (g.item[c] for c in cells) if o is not None and o is not it}
                if cells and hit / len(cells) > .03 and not by[it["host"]]["out"]: add("FAIL", "item", L, "%s in %s goes into a wall" % (t, where))
                for o in others.values():
                    if item_overlap(it, o) > .01 and not under(it, o) and not ("soft" in it["tags"] and "soft" in o["tags"] and it["type"] == "stool"): add("FAIL", "item", L, "%s in %s overlaps %s" % (t, where, o.get("name") or o["type"]))
            res = []; zs = zone_rects(it)
            for zn, lo, hi, rect, mode in zs:
                g._seen = set(g.cells(footprint(it))); k = clear_depth(g, it, rect, hi); res.append((zn, lo, hi, k, mode))
            if res:
                need = [x for x in res if x[4] == "all"]; sides = [x for x in res if x[4] in ("one", "both")]
                if sides: need += [max(sides, key=lambda x: x[3])] if sides[0][4] == "one" else sides
                for zn, lo, hi, k, _ in need:
                    if k < lo - .011: add("FAIL", "space", L, "%s in %s has %.2f m free at its %s; %.2f m is the smallest workable" % (t, where, k, zn, lo))
                    elif k < hi - .031: add("WARN", "space", L, "%s in %s has %.2f m free at its %s; %.2f m is recommended" % (t, where, k, zn, hi))
                if reach is not None and not by[it["host"]]["out"]:
                    near = [c for _, _, hi, rect, _ in zs for c in g.cells(rect(max(hi, .75)))]
                    ch = chair_polys(it); off = sum(1 for q in ch if not any(sit[c] for c in g.cells([tuple(m + (v - m) * 1.9 for v, m in zip(p, (sum(k[0] for k in q) / 4, sum(k[1] for k in q) / 4))) for p in q])))
                    if not any((sit if ch else reach)[c] for c in near): add("FAIL", "walk", L, "you cannot walk up to the %s in %s" % (t, where))
                    elif off: add("FAIL", "seat", L, "%d of %d seats at the %s in %s cannot be reached" % (off, len(ch), t, where))
                    elif not any(comfy[it["host"]][c] for c in near): add("WARN", "walk", L, "the way to the %s in %s is narrower than 0.75 m" % (t, where))
        # door swings
        sw = []
        for o in lv["doors"]:
            if o["wall"] is None or o["type"] not in ("swing", "double"): continue
            for poly in swing_polys(lv, o):
                cells = set(g.cells(poly)); hits = {id(x): x for x in (g.item[c] for c in cells) if x is not None}
                for x in hits.values():
                    if sum(1 for c in cells if g.item[c] is x) > 3 and "shower" != x["type"]: add("FAIL", "swing", L, "the door at (%.2f, %.2f) hits the %s" % (*o["at"], x.get("name") or x["type"]))
                for p, q in sw:
                    if p is not o and len(q & cells) > 12: add("WARN", "swing", L, "doors at (%.2f, %.2f) and (%.2f, %.2f) swing into each other" % (*p["at"], *o["at"]))
                sw.append((o, cells))
        # tall furniture against windows
        for o in lv["windows"]:
            if o["wall"] is None: continue
            s = lv["walls"][o["wall"]]; sg = 1 if outward(s) != s["n"] else -1
            strip = [(o["c"][0] + s["u"][0] * x + s["n"][0] * sg * y, o["c"][1] + s["u"][1] * x + s["n"][1] * sg * y) for x, y in ((-o["w"] / 2 + .05, s["th"] / 2 + .05), (o["w"] / 2 - .05, s["th"] / 2 + .05), (o["w"] / 2 - .05, s["th"] / 2 + .3), (-o["w"] / 2 + .05, s["th"] / 2 + .3))]
            for x in {id(g.item[c]): g.item[c] for c in g.cells(strip) if g.item[c] is not None}.values():
                if "soft" not in x["tags"] and x["z"] + x["h"] > o["sill"] + .35: add("WARN", "window", L, "%s stands in front of the window at (%.2f, %.2f)" % (x.get("name") or x["type"], *o["at"]))
        kitchen_rules(lv, by, group, add, L)
        if n == 0 and entry:
            o = entry[1]; s = lv["walls"][o["wall"]]; p = (o["c"][0] - outward(s)[0] * .3, o["c"][1] - outward(s)[1] * .3)
            for it in lv["items"]:
                if it["type"] in ("toilet", "squat") and sight(g, p, it["at"]): add("WARN", "sight", L, "the toilet can be seen from the front door when the doors are open")
        for o in lv["doors"]:
            us = {use.get(x) for x in o.get("rooms", [])}
            if us & {"bath", "wc"} and us & {"kitchen", "dining"}: add("WARN", "privacy", L, "a bathroom opens straight into the %s" % (us & {"kitchen", "dining"}).pop())
        if n > 0:
            below = [r for r in levels[n - 1]["rooms"] if r["use"] in WET]
            for r in lv["rooms"]:
                if r["use"] in ("bath", "wc", "laundry") and not any(overlap(r["poly"], b["poly"]) > .5 for b in below): add("WARN", "pipes", L, "%s is not above a bathroom or kitchen; the drains need a new route" % r["name"])
            floor = [r for r in levels[n - 1]["rooms"] if not r["out"]]
            for r in lv["rooms"]:
                if r["out"]: continue
                held = sum(overlap(r["poly"], b["poly"]) for b in floor); A = area(r["poly"])
                if held < A * .5: add("WARN", "structure", L, "%s stands %.0f%% on nothing; an engineer must carry it" % (r["name"], 100 * (1 - held / A)))
    top = home["levels"][-1]
    for rf, outer, _ in roof_list(home):
        x, y, w, d = rf["rect"]
        for r in top["rooms"]:
            if not r["out"] and rf.get("type") != "flat" and clip_area(r["poly"], outer) - clip_area(r["poly"], (x, y, x + w, y + d)) > .15: add("WARN", "roof", top["name"], "the overhang of the roof at (%.2f, %.2f) hangs into %s; set that side's overhang to 0" % (x, y, r["name"]))
        if "lot_poly" in site:
            a, b, c, e = bbox(site["lot_poly"])
            if outer[0] < a - .011 or outer[1] < b - .011 or outer[2] > c + .011 or outer[3] > e + .011: add("FAIL", "roof", "whole home", "the roof at (%.2f, %.2f) hangs over the lot line" % (x, y))
    # whole home
    if indoor and tot_hall / indoor > .16: add("WARN", "circulation", "whole home", "halls and stairs take %.0f%% of the floor; 10 to 15%% is usual" % (100 * tot_hall / indoor))
    if people:
        per = indoor / people
        if country == "id" and per < 9: add("FAIL", "area", "whole home", "%.1f m2 per person; Kepmen 403/2002 asks 9 m2" % per)
        if country == "kr" and indoor < {1: 14, 2: 26}.get(people, 0): add("FAIL", "area", "whole home", "%.1f m2 for %d; Korea's minimum housing standard is %d m2" % (indoor, people, {1: 14, 2: 26}[people]))
    if "lot_poly" in site:
        lot = area(site["lot_poly"]); L1 = levels[0]
        built = sum(area(r["poly"]) for r in L1["rooms"] if not r["out"] or r.get("cover")); green = sum(area(r["poly"]) for r in L1["rooms"] if r["use"] == "garden")
        for key, val, word, sign in (("max_coverage", built / lot, "ground coverage (KDB)", 1), ("max_floor_ratio", indoor / lot, "floor ratio (KLB)", 1), ("min_green", green / lot, "green area (KDH)", -1)):
            if key in site and (val - site[key]) * sign > .004: add("FAIL", "lot-rule", "whole home", "%s is %.0f%%, the rule is %.0f%%" % (word, val * 100, site[key] * 100))
            elif key not in site: add("NOTE", "lot-rule", "whole home", "%s is %.0f%%; no local rule given to compare" % (word, val * 100))
    if "lat" in site:
        glass = defaultdict(float)
        for lv in levels:
            for s in lv["walls"]:
                for o in s["holes"] if s["kind"] == "ext" else []:
                    if o["kind"] == "window" or o["type"] in ("glass", "glass_slide"): glass[compass(bearing(home, outward(s)))] += o["w"] * o["h"]
        t = sum(glass.values()); west = glass["W"] + glass["SW"] + glass["NW"]
        if t and abs(site["lat"]) < 23.5 and west / t > .3: add("WARN", "west-sun", "whole home", "%.0f%% of the glass faces west; low hot sun comes in every afternoon unless it is shaded" % (100 * west / t))
    order = {"FAIL": 0, "WARN": 1, "NOTE": 2}; seen = set(); res = []
    for x in sorted(out, key=lambda x: order[x[0]]):
        if x not in seen: seen.add(x); res.append(x)
    return res


def groups(lv):
    ids = {r["id"] for r in lv["rooms"] if not r["out"] and not r["void"]}; left = set(ids); res = []
    while left:
        g, q = set(), [left.pop()]
        while q:
            c = q.pop(); g.add(c)
            for a, b in (p for p in lv["open"] if len(p) == 2):
                for x, y in ((a, b), (b, a)):
                    if x == c and y in left: left.discard(y); q.append(y)
        res.append(sorted(g))
    return sorted(res)


def overlap(p, q):
    """Overlap area of two plan polygons, exact when one is an axis-aligned rectangle, sampled otherwise."""
    a, b = bbox(p), bbox(q)
    if a[2] <= b[0] + 1e-6 or b[2] <= a[0] + 1e-6 or a[3] <= b[1] + 1e-6 or b[3] <= a[1] + 1e-6: return 0.0
    for s, t in ((p, q), (q, p)):
        x0, y0, x1, y1 = bbox(t)
        if len(t) == 4 and abs(area(t) - (x1 - x0) * (y1 - y0)) < 1e-6: return clip_area(s, (x0, y0, x1, y1))
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]); st = .05; n = 0; y = y0 + st / 2
    while y < y1:
        x = x0 + st / 2
        while x < x1:
            n += inside((x, y), p) and inside((x, y), q); x += st
        y += st
    return n * st * st


def item_overlap(a, b): return overlap(footprint(a), footprint(b))


def near_parallel(s, room):
    for a, b in edges(room["poly"]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        if abs(u[0] * s["n"][0] + u[1] * s["n"][1]) > .01: continue
        m = ((s["a"][0] + s["b"][0]) / 2, (s["a"][1] + s["b"][1]) / 2); d = seg_dist(m, a, b)
        if .004 < d < .12: return True
    return False


def lot_gap(site, p, d):
    best = None
    for a, b in edges(site["lot_poly"]):
        ex, ey = b[0] - a[0], b[1] - a[1]; den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-9: continue
        t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / den; k = ((a[0] - p[0]) * d[1] - (a[1] - p[1]) * d[0]) / den
        if t > -.2 and -.01 <= k <= 1.01 and (best is None or t < best): best = t
    return best


def faces_street(d, street): return {"top": d[1] < -.5, "bottom": d[1] > .5, "left": d[0] < -.5, "right": d[0] > .5}.get(street, False)


def swing_polys(lv, o):
    s = lv["walls"][o["wall"]]; hs = [(o["hinge_sign"], o["w"])] if o["type"] == "swing" else [(-1, o["w"] / 2), (1, o["w"] / 2)]; res = []
    for sign, w in hs:
        h = (o["c"][0] + s["u"][0] * sign * o["w"] / 2, o["c"][1] + s["u"][1] * sign * o["w"] / 2); base = (-s["u"][0] * sign, -s["u"][1] * sign); side = (s["n"][0] * o["side"], s["n"][1] * o["side"])
        res.append([h] + [(h[0] + (base[0] * math.cos(t) + side[0] * math.sin(t)) * w, h[1] + (base[1] * math.cos(t) + side[1] * math.sin(t)) * w) for t in [k * math.pi / 16 for k in range(9)]])
    return res


def stair_top(it): return tuple(a + b for a, b in zip(it["at"], rot((0, -it["d"] / 2 - .4), it["rot"])))


def nearest_in(room, p):
    if inside(p, room["clear"]): return p
    x0, y0, x1, y1 = bbox(room["clear"]); return (min(max(p[0], x0 + .4), x1 - .4), min(max(p[1], y0 + .4), y1 - .4))


def stair_rules(home, n, it, add):
    L = home["levels"][n]["name"]; r, g = it["riser"], it["going"]; pitch = math.degrees(math.atan2(r, g))
    up = home["levels"][n + 1] if n + 1 < len(home["levels"]) else None
    if up:
        need = up["z"] - home["levels"][n]["z"]
        if abs(need - it["rise"]) > .02: add("FAIL", "stairs", L, "the stairs climb %.2f m but the next floor is %.2f m up; set rise" % (it["rise"], need))
        if it.get("to") not in {x["id"] for x in up["rooms"]}: add("FAIL", "stairs", L, 'the stairs need "to": a room id on %s' % up["name"])
        hole = sum(overlap(footprint(it), v["poly"]) for v in up["rooms"] if v["void"]); want = max(0, 1 - (home["levels"][n]["height"] - 2.0) / it["rise"])
        if hole < area(footprint(it)) * want * .9: add("FAIL", "stairs", L, "%s needs a void over the stairs: %.0f%% of them must stay open above for 2.00 m headroom, %.0f%% is" % (up["name"], want * 100, 100 * hole / area(footprint(it))))
    if r > .22 or pitch > 42: add("FAIL", "stairs", L, "risers %.0f mm at %.0f degrees; a private stair may be 220 mm and 42 degrees at most" % (r * 1000, pitch))
    elif r > .18: add("WARN", "stairs", L, "risers are %.0f mm; 150 to 180 mm is comfortable" % (r * 1000))
    if g < .22: add("FAIL", "stairs", L, "treads are %.0f mm deep; 220 mm is the private minimum" % (g * 1000))
    elif g < .25: add("WARN", "stairs", L, "treads are %.0f mm deep; 250 mm or more is safer" % (g * 1000))
    if not .55 <= 2 * r + g <= .70: add("WARN", "stairs", L, "2 risers + 1 tread = %.0f mm; 550 to 700 mm walks well" % ((2 * r + g) * 1000))
    if it["w"] < .6: add("FAIL", "stairs", L, "stairs are %.2f m wide" % it["w"])
    elif it["w"] < .85: add("WARN", "stairs", L, "stairs are %.2f m wide; 0.85 m lets furniture up" % it["w"])


def kitchen_rules(lv, by, group, add, L):
    for ids in group:
        if not any(by[i]["use"] in ("kitchen", "studio") for i in ids): continue
        mine = [i for i in lv["items"] if i["host"] in ids]; pick = {k: next((i for i in mine if i["type"] == k), None) for k in ("sink", "hob", "fridge")}
        miss = [k for k, v in pick.items() if v is None]; nm = next(by[i]["name"] for i in ids if by[i]["use"] in ("kitchen", "studio"))
        if miss: add("WARN", "kitchen", L, "%s has no %s" % (nm, ", ".join(miss))); continue
        f = {k: tuple(a + b for a, b in zip(v["at"], rot((0, v["d"] / 2), v["rot"]))) for k, v in pick.items()}
        legs = [math.dist(f[a], f[b]) for a, b in (("sink", "hob"), ("hob", "fridge"), ("fridge", "sink"))]
        if sum(legs) > 7.9 or max(legs) > 2.75: add("WARN", "kitchen", L, "%s work triangle is %.1f m (legs %s); NKBA asks 7.9 m at most, 2.7 m a leg" % (nm, sum(legs), ", ".join("%.1f" % x for x in legs)))
        counters = [i for i in mine if i["type"] in ("counter", "island")]
        for k, (a, b) in (("hob", (.30, .38)), ("sink", (.45, .61))):
            it = pick[k]; host = next((c for c in counters if inside(it["at"], footprint(c))), None)
            if not host: add("WARN", "kitchen", L, "the %s in %s does not sit on a counter" % (k, nm)); continue
            x = rot((it["at"][0] - host["at"][0], it["at"][1] - host["at"][1]), -host["rot"])[0]; lo, hi = -host["w"] / 2, host["w"] / 2
            for o in mine:
                if o is not it and o["type"] in ("hob", "sink") and inside(o["at"], footprint(host)):
                    ox = rot((o["at"][0] - host["at"][0], o["at"][1] - host["at"][1]), -host["rot"])[0]
                    if ox < x: lo = max(lo, ox + o["w"] / 2)
                    else: hi = min(hi, ox - o["w"] / 2)
            free = sorted((x - it["w"] / 2 - lo, hi - x - it["w"] / 2))
            if free[0] < a - .011 or free[1] < b - .011: add("WARN", "kitchen", L, "worktop beside the %s is %.2f and %.2f m; NKBA asks %.2f and %.2f m" % (k, max(0, free[0]), max(0, free[1]), a, b))


def sight(g, p, q):
    n = int(math.dist(p, q) / CELL)
    for k in range(1, n - 5):
        c = g.at((p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n))
        if c is None or g.wall[c]: return False
    return True


# ---------------------------------------------------------------- drawing
def esc(s): return html.escape(str(s), quote=True)


def wall_pieces(s, lv):
    """Solid parts of a wall along its length: (t0, t1, z0, z1) with the openings taken out."""
    H = lv["height"]; res = []; cur = 0.0
    for o in sorted(s["holes"], key=lambda o: o["t"]):
        a, b = max(0, o["t"] - o["w"] / 2), min(s["len"], o["t"] + o["w"] / 2)
        if a > cur + .001: res.append((cur, a, 0, H))
        if o["sill"] > .001: res.append((a, b, 0, o["sill"]))
        if o["sill"] + o["h"] < H - .001: res.append((a, b, o["sill"] + o["h"], H))
        cur = max(cur, b)
    if cur < s["len"] - .001: res.append((cur, s["len"], 0, H))
    return res


def symbol(it):
    """Plan symbol in the item's own frame (front is +y), metres."""
    w, d, t = it["w"], it["d"], it["type"]; R = lambda x, y, a, b, r=0: '<rect x="%.3f" y="%.3f" width="%.3f" height="%.3f" rx="%.3f"/>' % (x, y, a, b, r)
    E = lambda x, y, a, b: '<ellipse cx="%.3f" cy="%.3f" rx="%.3f" ry="%.3f"/>' % (x, y, a, b); P = lambda *p: '<path d="%s" fill="none"/>' % " ".join(p)
    M = lambda x, y: "M%.3f %.3f" % (x, y); T = lambda x, y: "L%.3f %.3f" % (x, y); o = R(-w / 2, -d / 2, w, d, .02)
    if t.startswith("bed"):
        n = 1 if w < 1.3 else 2; pw = (w - .12 * (n + 1)) / n
        return o + "".join(R(-w / 2 + .12 + i * (pw + .12), -d / 2 + .12, pw, .36, .06) for i in range(n)) + P(M(-w / 2, -d / 2 + .62), T(w / 2, -d / 2 + .62))
    if t == "screen": return "".join(E(-w / 2 + (k + .5) * w / max(1, round(w / .1)), 0, .02, .02) for k in range(max(1, round(w / .1))))
    if t in ("dishwasher", "oven"): return '<g stroke-dasharray=".08 .06" fill="none">%s</g>' % R(-w / 2, -d / 2, w, d)
    if t == "bunk": return o + R(-w / 2 + .1, -d / 2 + .12, w - .2, .36, .06) + P(M(-w / 2, -d / 2), T(w / 2, d / 2))
    if t == "crib": return o + P(*[x for k in range(1, 6) for x in (M(-w / 2 + w * k / 6, -d / 2), T(-w / 2 + w * k / 6, d / 2))])
    if t in ("sofa2", "sofa3"):
        n = 2 if t == "sofa2" else 3; a = .18; sw = (w - 2 * a) / n
        return R(-w / 2, -d / 2, w, d, .08) + R(-w / 2, -d / 2, w, .22, .06) + "".join(R(-w / 2 + a + i * sw, -d / 2 + .22, sw, d - .22, .05) for i in range(n))
    if t == "sofa_l": return '<path d="M%.3f %.3fH%.3fV%.3fH%.3fV%.3fH%.3fZ"/>' % (-w / 2, -d / 2, w / 2, d / 2, w / 2 - .9, d / 2 - .7, -w / 2) + R(-w / 2, -d / 2, w, .22, .06)
    if t == "armchair": return R(-w / 2, -d / 2, w, d, .1) + R(-w / 2 + .14, -d / 2 + .2, w - .28, d - .2, .06)
    if t.startswith("dining"):
        s = "".join(R(x - .21, y - .21, .42, .42, .06) for x, y, _ in chairs(it))
        return s + (E(0, 0, w / 2, d / 2) if t == "dining_round" else o)
    if t == "desk": return o + R(-.22, d / 2 + .02, .44, .42, .08)
    if t == "wardrobe": return o + P(M(-w / 2, 0), T(w / 2, 0)) + P(*[x for k in range(1, int(w / .14)) for x in (M(-w / 2 + k * .14, -d * .3), T(-w / 2 + k * .14, d * .3))])
    if t in ("bookshelf", "tall_cabinet", "oven_tall"): return o + P(M(-w / 2, -d / 2), T(w / 2, d / 2))
    if t == "fridge": return o + P(M(-w / 2, -d / 2), T(w / 2, d / 2), M(w / 2, -d / 2), T(-w / 2, d / 2))
    if t == "sink": return R(-w / 2 + .06, -d / 2 + .1, w * .52, d - .18, .05) + P(M(w * .1, -d / 2 + .12), T(w * .1, -d / 2 + .2)) + P(*[x for k in range(4) for x in (M(w * .12 + k * .07, -d / 2 + .16), T(w * .12 + k * .07, d / 2 - .12))])
    if t == "hob": return R(-w / 2 + .03, -d / 2 + .06, w - .06, d - .12, .03) + "".join(E(x * w * .23, y * d * .19, .085, .085) for x in (-1, 1) for y in (-1, 1))
    if t == "toilet": return R(-w / 2, -d / 2, w, .18, .03) + E(0, .06, w / 2 - .01, d / 2 - .11)
    if t == "squat": return R(-w / 2, -d / 2, w, d, .05) + E(0, 0, w * .22, d * .34)
    if t in ("basin", "vanity", "vanity2"): return o + "".join(E(x, .02, min(.2, w * .36), d * .3) for x in ((-w / 4, w / 4) if t == "vanity2" else (0,)))
    if t == "shower": return o + P(M(-w / 2, -d / 2), T(w / 2, d / 2), M(w / 2, -d / 2), T(-w / 2, d / 2)) + E(0, 0, .05, .05)
    if t == "bathtub": return o + R(-w / 2 + .07, -d / 2 + .07, w - .14, d - .14, .2)
    if t in ("washer", "laundry"): return (o if t == "laundry" else R(-w / 2 + .02, -d / 2 + .02, w - .04, d - .04, .02)) + "".join(E(x, 0, .2, .2) for x in ((-w / 4, w / 4) if t == "laundry" else (0,)))
    if t == "car": return R(-w / 2, -d / 2, w, d, .35) + R(-w / 2 + .15, -d / 2 + 1.1, w - .3, .6, .12) + R(-w / 2 + .15, d / 2 - 1.5, w - .3, .55, .12)
    if t in ("motorbike", "bicycle"): return E(0, -d / 2 + .3, .07, .3) + E(0, d / 2 - .3, .07, .3) + R(-.12, -.35, .24, .7, .1) + P(M(-w / 2, -d / 2 + .6), T(w / 2, -d / 2 + .6))
    if t in ("tree", "palm", "shrub"): return E(0, 0, w / 2, d / 2) + P(*[x for k in range(8) for x in (M(0, 0), T(w * .42 * math.cos(k * math.pi / 4 + .2), w * .42 * math.sin(k * math.pi / 4 + .2)))])
    if t in ("plant", "plant_tall", "floor_lamp", "side_table", "stool", "water_tank"): return E(0, 0, w / 2, d / 2) + E(0, 0, w * .2, d * .2)
    if t == "pond": return R(-w / 2, -d / 2, w, d, min(w, d) * .45)
    if t == "stairs":
        n = it["steps"] - 1; s = o + P(*[x for k in range(1, n) for x in (M(-w / 2, d / 2 - d * k / n), T(w / 2, d / 2 - d * k / n))])
        return s + P(M(0, d / 2 - .1), T(0, -d / 2 + .15)) + P(M(-.1, -d / 2 + .3), T(0, -d / 2 + .12), T(.1, -d / 2 + .3))
    if t in ("pendant", "ceiling_light"): return '<g stroke-dasharray=".06 .05">%s</g>' % E(0, 0, w / 2, d / 2) + P(M(-w / 2, 0), T(w / 2, 0), M(0, -d / 2), T(0, d / 2))
    if t in ("wall_cabinet", "hood", "shelf_wall", "curtain"): return '<g stroke-dasharray=".08 .06" fill="none">%s</g>' % R(-w / 2, -d / 2, w, d)
    if t == "piano": return o + R(-w / 2 + .1, d / 2 - .18, w - .2, .16)
    return o


def chairs(it):
    """Chair positions of a dining set: (x, y, facing degrees) in the item's frame."""
    w, d, t = it["w"], it["d"], it["type"]; res = []
    for s in it.get("seats", {"dining2": ["left", "right"], "dining_round": ["front", "back", "left", "right"]}.get(t, ["front", "back"])):
        L = w if s in ("front", "back") else d; n = max(1, int(L / .6 + .05)) if t != "dining_round" else 1
        for k in range(n):
            x = (k + .5) * L / n - L / 2
            res.append({"front": (x, d / 2 + .12, 180), "back": (x, -d / 2 - .12, 0), "left": (-w / 2 - .12, x, 270), "right": (w / 2 + .12, x, 90)}[s])
    return res


FLOOR_TINT = {"garden": "#e9eee2", "terrace": "#efece6", "carport": "#efefed", "balcony": "#efece6", "yard": "#f0efeb", "paving": "#efefed", "service_yard": "#f0efeb", "driveway": "#efefed"}


def plan_svg(home, lv, today, fit=None):
    site = home["site"]; polys = [r["poly"] for r in lv["rooms"]] + ([site["lot_poly"]] if "lot_poly" in site and lv is home["levels"][0] else [])
    bs = [bbox(p) for p in polys]; x0, y0, x1, y1 = min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)
    W, H = x1 - x0, y1 - y0; pw, ph = (420, 297) if W >= H * .95 else (297, 420); room_w, room_h = pw - 84, ph - 100
    scale = next((s for s in (20, 25, 30, 40, 50, 75, 100, 125, 150, 200, 250, 500) if W * 1000 / s <= room_w and H * 1000 / s <= room_h), 500); k = 1000 / scale
    ox, oy = 52 + (room_w - W * k) / 2 - x0 * k, 44 + (room_h - H * k) / 2 - y0 * k
    X, Y = lambda v: ox + v * k, lambda v: oy + v * k; pts = lambda poly: " ".join("%.2f,%.2f" % (X(p[0]), Y(p[1])) for p in poly)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%dmm" height="%dmm" font-family="Helvetica Neue,Arial,sans-serif">' % (pw, ph, pw, ph), '<rect width="100%" height="100%" fill="#fff"/>']
    if "lot_poly" in site and lv is home["levels"][0]:
        o.append('<polygon points="%s" fill="#fbfaf7" stroke="#888" stroke-width=".35" stroke-dasharray="6 1.5 1 1.5"/>' % pts(site["lot_poly"]))
        sb = site.get("setback", {}); a, b, c, d = bbox(site["lot_poly"])
        if sb: o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="none" stroke="#b9a" stroke-width=".2" stroke-dasharray="1.6 1.2"/>' % (X(a + sb.get("left", 0)), Y(b + sb.get("top", 0)), (c - a - sb.get("left", 0) - sb.get("right", 0)) * k, (d - b - sb.get("top", 0) - sb.get("bottom", 0)) * k))
    for r in lv["rooms"]: o.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width=".18"/>' % (pts(r["poly"]), FLOOR_TINT.get(r["use"], "#f4f4f2" if r["void"] else "#fff"), "#aaa" if r["out"] else "none"))
    for r in lv["rooms"]:
        if r["void"]:
            a, b, c, d = bbox(r["poly"]); o.append('<path d="M%.2f %.2fL%.2f %.2fM%.2f %.2fL%.2f %.2f" stroke="#bbb" stroke-width=".15" stroke-dasharray="1.5 1"/>' % (X(a), Y(b), X(c), Y(d), X(c), Y(b), X(a), Y(d)))
    if fit:
        for flag, col in ((fit["cov60"], "#f4d58a"), (fit["cov75"], "#c3e2c6")):
            g = fit["g"]
            for j in range(g.H):
                i = 0
                while i < g.W:
                    if not flag[j * g.W + i]: i += 1; continue
                    e = i
                    while e < g.W and flag[j * g.W + e]: e += 1
                    o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s"/>' % (X(g.x0 + i * CELL), Y(g.y0 + j * CELL), (e - i) * CELL * k, CELL * k + .03, col)); i = e
    lay = lambda it: 0 if "flat" in it["tags"] else 3 if "up" in it["tags"] else 2 if {"on", "under"} & set(it["tags"]) else 1
    for it in sorted(lv["items"], key=lay):
        if it["type"] in ("art", "ac", "mirror"): continue
        o.append('<g transform="translate(%.3f %.3f) rotate(%g) scale(%.4f)" fill="%s" stroke="%s" stroke-width="%.4f">%s</g>' % (X(it["at"][0]), Y(it["at"][1]), it["rot"], k, "none" if lay(it) in (0, 2, 3) else "#fff", "#c4c0b8" if lay(it) == 0 else "#8d8a85", .16 / k, symbol(it)))
    for s in lv["walls"]:
        if s["kind"] == "none": continue
        for t0, t1, z0, z1 in wall_pieces(s, lv):
            if z0 > 1.2 or z1 < 1.0 or (z0 == 0 and z1 < 1.2): continue
            e = s["th"] / 2; a0, a1 = (t0 - (e if t0 < .002 else 0)), (t1 + (e if t1 > s["len"] - .002 else 0))
            q = [(s["a"][0] + s["u"][0] * t + s["n"][0] * v, s["a"][1] + s["u"][1] * t + s["n"][1] * v) for t, v in ((a0, -e), (a1, -e), (a1, e), (a0, e))]
            o.append('<polygon points="%s" fill="%s"/>' % (pts(q), "#1d1c1b" if s["kind"] != "rail" else "#777"))
        for h in s["holes"]:
            o.append(opening_svg(lv, s, h, pts, X, Y, k)); d = outward(s) if s["kind"] == "ext" else (s["n"] if h.get("side", 1) < 0 else (-s["n"][0], -s["n"][1])); q = (h["c"][0] + d[0] * (s["th"] / 2 + 2.6 / k), h["c"][1] + d[1] * (s["th"] / 2 + 2.6 / k))
            o.append('<text x="%.2f" y="%.2f" font-size="1.9" text-anchor="middle" fill="#8a5a3a" stroke="#fff" stroke-width=".5" paint-order="stroke">%s</text>' % (X(q[0]), Y(q[1]) + .7, h["mark"]))
    if fit:
        for x0_, y0_, x1_, y1_, txt, bad in fit["lines"]:
            col = "#b3261e" if bad else "#7a3d1c"; o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width=".25"/><text x="%.2f" y="%.2f" font-size="2" font-weight="600" text-anchor="middle" fill="%s" stroke="#fff" stroke-width=".7" paint-order="stroke">%s</text>' % (X(x0_), Y(y0_), X(x1_), Y(y1_), col, (X(x0_) + X(x1_)) / 2, (Y(y0_) + Y(y1_)) / 2 + .7, col, txt))
        for it in lv["items"]:
            if it["floor"] and it["w"] * it["d"] > .13 and not it["type"] in ("screen", "stairs"): o.append('<text x="%.2f" y="%.2f" font-size="1.9" text-anchor="middle" fill="#333" stroke="#fff" stroke-width=".5" paint-order="stroke">%s</text>' % (X(it["at"][0]), Y(it["at"][1]) + .6, esc((it.get("name") or it["type"].replace("_", " "))[:22])))
        o.append('<g font-size="2.6" fill="#333"><rect x="16" y="%d" width="5" height="2.6" fill="#c3e2c6"/><text x="23" y="%d">floor reached from the front door by a path 0.75 m wide, chairs pushed in</text><rect x="16" y="%d" width="5" height="2.6" fill="#f4d58a"/><text x="23" y="%d">reached by a path 0.60 m wide</text><text x="16" y="%d" fill="#7a3d1c">lines: free space measured at each item, in metres (5 cm grid)</text></g>' % (ph - 36, ph - 33.8, ph - 31, ph - 28.8, ph - 24))
    for r in lv["rooms"] if not fit else []:
        if r["void"]: continue
        a, b, c, d = bbox(r["clear"]); cx, cy = label_point(r, lv); sq = len(r["clear"]) == 4; fs = max(2.0, min(3.2, (c - a) * k / max(6, len(r["name"])) * 1.5))
        lines = [(r["name"], fs, "600"), (("%.2f x %.2f, " % (c - a, d - b) if sq else "") + "%.1f m²" % area(r["clear"]), fs * .72, "400")]
        for i, (txt, f, wt) in enumerate(lines): o.append('<text x="%.2f" y="%.2f" font-size="%.2f" font-weight="%s" text-anchor="middle" fill="#222" stroke="#fff" stroke-width=".9" paint-order="stroke" stroke-linejoin="round">%s</text>' % (X(cx), Y(cy) + i * fs * 1.05, f, wt, esc(txt)))
    o += dims(lv, X, Y, k, (x0, y0, x1, y1))
    nx, ny = pw - 24, 24; ang = -site["north"]
    o.append('<g transform="translate(%d %d) rotate(%g)"><circle r="8" fill="none" stroke="#222" stroke-width=".3"/><path d="M0 -8L3 5L0 2.6L-3 5Z" fill="#222"/><text y="-9.4" font-size="4" text-anchor="middle" fill="#222">N</text></g>' % (nx, ny, ang))
    seg = .5 if scale <= 40 else 1 if scale <= 75 else 2; bx, by_ = 16, ph - 13
    for i in range(5): o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="1.6" fill="%s" stroke="#222" stroke-width=".2"/>' % (bx + i * seg * k, by_, seg * k, "#222" if i % 2 == 0 else "#fff"))
    o.append('<text x="%.2f" y="%.2f" font-size="2.6" fill="#222">0</text><text x="%.2f" y="%.2f" font-size="2.6" fill="#222">%g m</text>' % (bx, by_ - 1.4, bx + 5 * seg * k - 2, by_ - 1.4, 5 * seg))
    o.append('<g text-anchor="end" fill="#222"><text x="%d" y="%d" font-size="5.2" font-weight="600">%s</text><text x="%d" y="%d" font-size="3.4">%s, scale 1:%d on A3</text><text x="%d" y="%d" font-size="2.5" fill="#666">Concept drawing of %s, not for construction. Dimensions to wall centre lines; room sizes are clear inside.</text></g>' % (pw - 16, ph - 20, esc(home.get("name", "Home")), pw - 16, ph - 14, esc(lv["name"]) + (", fit check" if fit else ""), scale, pw - 16, ph - 9, today))
    return "\n".join(o) + "</svg>", (pw, ph)


def fit_data(home, n):
    """Walkable floor and measured clear space of a level, for the fit drawing and fit.md."""
    lv = home["levels"][n]; g = Grid(home, lv); res = {"g": g, "lines": [], "rows": []}; flags = {}
    for key, rad in (("cov75", .37), ("cov60", .30)):
        bl = g.walkable(rad); fl = g.flood(bl, level_seeds(home, n, g, bl)); flags[key] = fl; cov = bytearray(g.W * g.H); k = int(rad / CELL); disk = [(x, y) for x in range(-k, k + 1) for y in range(-k, k + 1) if math.hypot(x, y) * CELL < rad]
        for c, v in enumerate(fl):
            if v:
                i, j = c % g.W, c // g.W
                for x, y in disk: cov[(j + y) * g.W + i + x] = 1
        res[key] = cov
    bare = g.walkable(.30, chairs=False); sit = g.flood(bare, level_seeds(home, n, g, bare)); names = {r["id"]: r["name"] for r in lv["rooms"] if not r["out"]}
    for it in lv["items"]:
        if it["host"] not in names: continue
        for zn, lo, hi, rect, mode in zone_rects(it):
            g._seen = set(g.cells(footprint(it))); k = clear_depth(g, it, rect, 2.0); near = g.cells(rect(max(hi, .75)))
            path = "0.75 m" if any(flags["cov75"][c] for c in near) else "0.60 m" if any(flags["cov60"][c] for c in near) else "sit down" if any(sit[c] for c in near) else "none"
            small = it["type"] in ("toilet",) and zn != "front"; res["rows"].append((names[it["host"]], it.get("name") or it["type"].replace("_", " "), zn, k, lo, hi, "yes" if k >= hi - .031 else "workable" if k >= lo - .011 else "NO", "-" if small else path))
            q = rect(min(k, 2.0)) if k else None
            if q and not small and k <= 1.6:
                e = [((q[i][0] + q[(i + 1) % 4][0]) / 2, (q[i][1] + q[(i + 1) % 4][1]) / 2) for i in range(4)]; near_e, far_e = {"front": (0, 2), "back": (2, 0), "left": (1, 3), "right": (3, 1)}[zn]; res["lines"].append((*e[near_e], *e[far_e], "%.2f" % k, k < lo - .011))
    return res


def label_point(r, lv):
    """A spot for the room name that covers as little furniture as possible."""
    a, b, c, d = bbox(r["clear"]); its = [footprint(i) for i in lv["items"] if i["host"] == r["id"] and not {"up", "flat"} & set(i["tags"])]; best = None; cen = ((a + c) / 2, (b + d) / 2)
    for i in range(1, 12):
        for j in range(1, 12):
            p = (a + (c - a) * i / 12, b + (d - b) * j / 12)
            if not all(inside(q, r["clear"]) for q in ((p[0] - .5, p[1]), (p[0] + .5, p[1]), (p[0], p[1] + .2), (p[0], p[1] - .2))): continue
            hit = sum(1 for f in its for dx in (-.6, -.3, 0, .3, .6) for dy in (-.15, .1, .3) if inside((p[0] + dx, p[1] + dy), f)); sc = hit * 3 + math.dist(p, cen)
            if best is None or sc < best[0]: best = (sc, p)
    return best[1] if best else cen


def opening_svg(lv, s, o, pts, X, Y, k):
    w, e, c, u, n = o["w"] / 2, s["th"] / 2, o["c"], s["u"], s["n"]; P = lambda a, b: (c[0] + u[0] * a + n[0] * b, c[1] + u[1] * a + n[1] * b)
    ln = lambda p, q, sw=.2, col="#222": '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="%.2f"/>' % (X(p[0]), Y(p[1]), X(q[0]), Y(q[1]), col, sw)
    if o["kind"] == "window": return "".join(ln(P(-w, b), P(w, b)) for b in (-e, -.012, .012, e)) + ln(P(-w, -e), P(-w, e)) + ln(P(w, -e), P(w, e))
    r = '<polygon points="%s" fill="#fff"/>' % pts([P(-w, -e), P(w, -e), P(w, e), P(-w, e)])
    if o["type"] in ("slide", "glass_slide", "pocket"): return r + ln(P(-w, .02), P(.04, .02), .35) + ln(P(-.04, -.02), P(w, -.02), .35) + ln(P(-w, -e), P(w, -e), .12) + ln(P(-w, e), P(w, e), .12)
    if o["type"] in ("open",): return r + ln(P(-w, -e), P(w, -e), .12, "#999") + ln(P(-w, e), P(w, e), .12, "#999")
    if o["type"] == "garage": return r + ln(P(-w, 0), P(w, 0), .3)
    for poly in swing_polys(lv, o):
        r += '<polyline points="%s" fill="none" stroke="#777" stroke-width=".16"/>' % pts(poly[1:]) + ln(poly[0], poly[-1], .4)
    return r + ln(P(-w, -e), P(w, -e), .1, "#bbb") + ln(P(-w, e), P(w, e), .1, "#bbb")


def dims(lv, X, Y, k, box):
    rooms = [r for r in lv["rooms"] if not r["out"]]; o = []
    if not rooms: return o
    xs, ys = sorted({p[0] for r in rooms for p in r["poly"]}), sorted({p[1] for r in rooms for p in r["poly"]})
    def merge(v):
        res = [v[0]]
        for a in v[1:]:
            if a - res[-1] >= .28: res.append(a)
        if res[-1] != v[-1]: res[-1] = v[-1]
        return res
    xs, ys = merge(xs), merge(ys); top, left = Y(box[1]), X(box[0])
    def chain(v, pos, hor):
        for a, b in zip(v, v[1:]):
            m = ((X(a) + X(b)) / 2 if hor else (Y(a) + Y(b)) / 2); t = "%.2f" % (b - a)
            if hor: o.append('<path d="M%.2f %.2fH%.2fM%.2f %.2fl1.4 -1.4M%.2f %.2fl1.4 -1.4" stroke="#333" stroke-width=".16"/><text x="%.2f" y="%.2f" font-size="2.3" text-anchor="middle" fill="#333">%s</text>' % (X(a), pos, X(b), X(a) - .7, pos + .7, X(b) - .7, pos + .7, m, pos - 1, t))
            else: o.append('<path d="M%.2f %.2fV%.2fM%.2f %.2fl1.4 -1.4M%.2f %.2fl1.4 -1.4" stroke="#333" stroke-width=".16"/><text transform="translate(%.2f %.2f) rotate(-90)" font-size="2.3" text-anchor="middle" fill="#333">%s</text>' % (pos, Y(a), Y(b), pos - .7, Y(a) + .7, pos - .7, Y(b) + .7, pos - 1, m, t))
        for a in v:
            o.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#999" stroke-width=".12"/>' % ((X(a), pos - 1.5, X(a), pos + 4) if hor else (pos - 1.5, Y(a), pos + 4, Y(a))))
    chain(xs, top - 8, True); chain(ys, left - 8, False)
    if len(xs) > 2: chain([xs[0], xs[-1]], top - 15, True)
    if len(ys) > 2: chain([ys[0], ys[-1]], left - 15, False)
    return o


def schedule(home):
    o = ["# %s: schedule" % home.get("name", "Home"), "", "Concept quantities taken from the plan. No prices: ask a local supplier or look up dated ones. Sun hours are for the best window of the room, with the home's own walls, roof edges and the given neighbours in the way; trees are not counted.", ""]
    fin, paint = defaultdict(float), defaultdict(float)
    for lv in home["levels"]:
        o += ["## %s (ceiling %.2f m)" % (lv["name"], lv["height"]), "", "| Room | Use | Clear size (m) | Area (m2) | Floor | Direct sun, hours between 08 and 16, Mar / Jun / Dec |", "|---|---|---|---|---|---|"]
        for r in lv["rooms"]:
            if r["void"]: continue
            a, b, c, d = bbox(r["clear"]); A = area(r["clear"]); fin[r.get("floor", "unset")] += A
            best = [0, 0, 0]
            for s in lv["walls"]:
                for q in s["holes"] if s["kind"] == "ext" and r["id"] in s["rooms"] else []:
                    if q["kind"] == "window" or q["type"] in ("glass", "glass_slide"):
                        h = sun_hours(home, lv, s, q); best = [max(x, y) for x, y in zip(best, h)] if h else best
            sun_t = "outside" if r["out"] else "%g / %g / %g" % tuple(best) if "lat" in home["site"] else "no location"
            o.append("| %s | %s | %s | %.1f | %s | %s |" % (r["name"], r["use"], "%.2f x %.2f" % (c - a, d - b) if len(r["clear"]) == 4 else "irregular", A, r.get("floor", "unset"), sun_t))
        o.append(""); rows = []
        for q in lv["doors"]:
            rows.append("| %s | door, %s | %.2f x %.2f | %s |" % (q["mark"], q["type"], q["w"], q["h"], " / ".join(q.get("rooms", []))))
        for q in lv["windows"]:
            s = lv["walls"][q["wall"]] if q["wall"] is not None else None
            rows.append("| %s | window, %s | %.2f x %.2f, sill %.2f | %s%s |" % (q["mark"], q["type"], q["w"], q["h"], q["sill"], " / ".join(x for x in q.get("rooms", []) if x != "outside"), ", faces " + compass(bearing(home, outward(s))) if s and s["kind"] == "ext" else ""))
        if rows: o += ["| Mark | Type | Size (m) | Where |", "|---|---|---|---|"] + rows + [""]
        for s in lv["walls"]:
            if s["kind"] in ("ext", "int"):
                A = s["len"] * lv["height"] - sum(h["w"] * h["h"] for h in s["holes"]); paint["inside wall faces"] += A * (2 if s["kind"] == "int" else 1); paint["outside wall faces"] += A if s["kind"] == "ext" else 0
    o += ["## Quantities", "", "| What | m2 |", "|---|---|"] + ["| floor: %s | %.1f |" % x for x in sorted(fin.items())] + ["| %s, openings taken out | %.1f |" % x for x in sorted(paint.items())]
    o += ["", "## Furniture and fittings", "", "| Room | Item | Width x depth x height (m) |", "|---|---|---|"]
    for lv in home["levels"]:
        nm = {r["id"]: r["name"] for r in lv["rooms"]}
        for it in sorted(lv["items"], key=lambda i: (nm.get(i["host"], "outside"), i["type"])): o.append("| %s | %s | %.2f x %.2f x %.2f |" % (nm.get(it["host"], "outside"), it.get("name") or it["type"].replace("_", " "), it["w"], it["d"], it["h"]))
    return "\n".join(o) + "\n"


# ---------------------------------------------------------------- scene for a 3D tool
def scene(home):
    """Everything the viewer needs, already in metres: x right, y down the plan, z up."""
    S = home["style"]; out = {"name": home.get("name", "Home"), "style": S, "levels": [], "site": {k: v for k, v in home["site"].items() if k != "lot"}, "roofs": [], "when": home.get("when", {})}
    st = home["site"]; w = home.get("when", {}); day, hour = w.get("day", 80), w.get("hour", 10)
    az, el = sun(st["lat"], st.get("lon", 0), st.get("tz", round(st.get("lon", 0) / 15)), day, hour) if "lat" in st else (120, 45)
    b = math.radians(az - st["north"]); out["sun"] = {"x": math.sin(b), "y": -math.cos(b), "el": el}
    for lv in home["levels"]:
        L = {"id": lv["id"], "name": lv["name"], "z": lv["z"], "height": lv["height"], "slab": lv["slab"], "rooms": [], "walls": [], "openings": [], "items": []}
        by = {r["id"]: r for r in lv["rooms"]}; fac = lv.get("facade") or S["facade"]; col = lambda i: (by[i].get("wall") or S["wall"]) if i in by else fac
        for r in lv["rooms"]: L["rooms"].append({"id": r["id"], "name": r["name"], "use": r["use"], "poly": r["poly"], "clear": r["clear"], "out": r["out"], "void": r["void"], "floor": r.get("floor"), "cover": r.get("cover"), "rail": r.get("rail"), "area": area(r["clear"])})
        for s in lv["walls"]:
            if s["kind"] == "none": continue
            base = {"a": s["a"], "u": s["u"], "n": s["n"], "th": s["th"], "len": s["len"], "kind": s["kind"], "pos": col(s["pos"]) if s["pos"] else fac, "neg": col(s["neg"]) if s["neg"] else fac, "fac": fac, "out": 0 if s["kind"] != "ext" else (1 if s["pos"] is None else -1)}
            for key, p, k in (("capA", s["a"], -1), ("capB", (s["a"][0] + s["u"][0] * s["len"], s["a"][1] + s["u"][1] * s["len"]), 1)):  # the end of a wall shows the room it looks into
                q = (p[0] + s["u"][0] * k * (s["th"] / 2 + .03), p[1] + s["u"][1] * k * (s["th"] / 2 + .03)); base[key] = next((col(r["id"]) for r in lv["rooms"] if not r["out"] and not r["void"] and inside(q, r["poly"])), fac if s["kind"] == "ext" else base["pos"])
            L["walls"].append({**base, "pieces": wall_pieces(s, lv)})
            for o in s["holes"]: L["openings"].append({"kind": o["kind"], "type": o["type"], "c": o["c"], "u": s["u"], "n": s["n"], "th": s["th"], "w": o["w"], "h": o["h"], "sill": o["sill"], "ext": s["kind"] == "ext", "glass": bool(o.get("glass")), "side": o.get("side", 1), "hinge": o.get("hinge_sign", -1), "color": o.get("color"), "out": base["out"], "shade": o.get("shade"), "panes": o.get("panes"), "rail": bool(o.get("rail"))})
        for it in lv["items"]: L["items"].append({"type": it["type"], "at": it["at"], "rot": it["rot"], "w": it["w"], "d": it["d"], "h": it["h"], "z": it["z"], "color": it.get("color"), "host": it["host"], "steps": it.get("steps"), "riser": it.get("riser"), "going": it.get("going"), "chairs": chairs(it) if it["type"].startswith("dining") else None, "name": it.get("name"), **{k: it[k] for k in ("wall_tile", "head", "side") if k in it}})
        out["levels"].append(L)
    top = home["levels"][-1]; rf = home.get("roofs"); one = home.get("roof", {})
    if rf is None and one.get("type") != "none":
        bs = [bbox(r["poly"]) for r in top["rooms"] if not r["out"]]
        e = home["walls"]["ext"] / 2; a, b, c, d = min(k[0] for k in bs) - e, min(k[1] for k in bs) - e, max(k[2] for k in bs) + e, max(k[3] for k in bs) + e; rf = [{**one, "rect": [a, b, c - a, d - b]}]
    for r in rf or []: out["roofs"].append({"type": "gable", "pitch": 30, "overhang": .6, "ridge": "auto", "z": top["z"] + top["height"], **r})
    out["views"] = views(home); out["ext"] = home["walls"]["ext"]
    return out


def views(home):
    """Automatic cameras plus the file's own views."""
    res = []; L0 = home["levels"][0]; pts = home["site"].get("lot_poly") or [p for r in L0["rooms"] for p in r["poly"]]; x0, y0, x1, y1 = bbox(pts); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = math.hypot(x1 - x0, y1 - y0)
    top = home["levels"][-1]; H = top["z"] + top["height"]; f = {"top": (0, -1), "bottom": (0, 1), "left": (-1, 0), "right": (1, 0)}.get(home["site"].get("street", "bottom"), (0, 1)); side = (f[1], -f[0])
    for lv in home["levels"]:
        bs = [bbox(r["poly"]) for r in lv["rooms"]]; a, b, c, d = min(k[0] for k in bs), min(k[1] for k in bs), max(k[2] for k in bs), max(k[3] for k in bs); m = ((a + c) / 2, (b + d) / 2); r = max(c - a, d - b)
        res.append({"name": "cut-" + lv["id"], "cut": lv["id"], "from": [m[0] + r * .16, m[1] + r * .75, lv["z"] + r * 1.5], "to": [m[0], m[1], lv["z"] + .5], "fov": 30, "fit": [a, b, lv["z"], c, d, lv["z"] + 1.6], "portrait": d - b > (c - a) * 1.15})
    if home["site"].get("lot_poly") or any(r["out"] for r in L0["rooms"]):
        W = abs(side[0]) * (x1 - x0) + abs(side[1]) * (y1 - y0); far = max(W, H) * 1.15 + 3; ex = (x1 if f[0] > 0 else x0) if f[0] else cx; ey = (y1 if f[1] > 0 else y0) if f[1] else cy
        res.append({"name": "street", "from": [ex + f[0] * far + side[0] * W * .55, ey + f[1] * far + side[1] * W * .55, 1.6], "to": [ex - f[0] * 2 + side[0] * W * .02, ey - f[1] * 2 + side[1] * W * .02, 1.6], "fov": 38, "shift": .11})
        res.append({"name": "aerial", "from": [cx + f[0] * R - side[0] * R * .75, cy + f[1] * R - side[1] * R * .75, H + R * .75], "to": [cx, cy, H * .3], "fov": 32, "fit": [x0, y0, 0, x1, y1, H + 1.2]})
    for lv in home["levels"]:
        for r in lv["rooms"]:
            if r["out"] or r["void"] or r["use"] in ("storage", "corridor", "shaft", "stairs"): continue
            v = room_view(lv, r)
            if v: res.append(v)
    own = home.get("views", []); names = {v.get("name") for v in own}
    return [v for v in res if v["name"] not in names] + [{"fov": 62, **v} for v in own]


def room_view(lv, r):
    """Level eye-height camera at the spot and angle that show most of the room, its furniture and its windows."""
    x0, y0, x1, y1 = bbox(r["clear"]); g = next((g for g in groups(lv) if r["id"] in g), [r["id"]]); polys = [k["clear"] for k in lv["rooms"] if k["id"] in g]
    block = [footprint(i) for i in lv["items"] if i["host"] in g and i["z"] < 1.35 < i["z"] + i["h"] and "soft" not in i["tags"]]; low = [footprint(i) for i in lv["items"] if i["host"] in g and i["floor"] and "soft" not in i["tags"]]
    high = [footprint(i) for i in lv["items"] if i["host"] in g and i["z"] < .9 and i["z"] + i["h"] > .7 and i["type"] != "shower"]
    mine = [i["at"] for i in lv["items"] if i["host"] == r["id"] and not {"up", "flat"} & set(i["tags"])]; glass = [o["c"] for o in lv["windows"] + lv["doors"] if o["wall"] is not None and r["id"] in o["rooms"] and (o["kind"] == "window" or o["type"] == "glass_slide")]
    free = lambda p: any(inside(p, q) for q in polys) or any(s["kind"] == "none" and seg_dist(p, s["a"], s["b"]) < .12 for s in lv["walls"])
    fov = 56 if r["use"] not in ("bath", "wc") and min(x1 - x0, y1 - y0) > 2 else 70; half = math.atan(math.tan(math.radians(fov / 2)) * 1.6); best = None
    for fx in (.06, .3, .5, .7, .94):
        for fy in (.06, .3, .5, .7, .94):
            p = (min(max(x0 + (x1 - x0) * fx, x0 + .22), x1 - .22), min(max(y0 + (y1 - y0) * fy, y0 + .22), y1 - .22))
            if not inside(p, r["clear"]) or any(inside(p, t) for t in block): continue
            ray = []
            for k in range(72):
                a = k * math.pi / 36; t = .1
                while t < 7 and free((p[0] + math.cos(a) * t, p[1] + math.sin(a) * t)) and not any(inside((p[0] + math.cos(a) * t, p[1] + math.sin(a) * t), q) for q in block): t += .15
                ray.append(t)
            for k in range(0, 72, 2):
                a = k * math.pi / 36; fan = [ray[(k + j) % 72] for j in range(-int(half * 36 / math.pi), int(half * 36 / math.pi) + 1)]
                def seen(q):
                    dd = math.dist(p, q); b = math.atan2(q[1] - p[1], q[0] - p[0]); return dd > .8 and abs((b - a + math.pi) % (2 * math.pi) - math.pi) < half * .88 and ray[int(round(b * 36 / math.pi)) % 72] > dd - .7
                sc = sum(min(t, 5) for t in fan) / len(fan) * 1.2 + 1.0 * sum(map(seen, mine)) / max(1, len(mine)) * 3 + (2.0 if any(map(seen, glass)) else 0) - (2 if min(fan) < .6 else 0) - (1.2 if any(inside(p, t) for t in low) else 0) - (1.5 if any(inside((p[0] + math.cos(b) * t, p[1] + math.sin(b) * t), q) for q in high for b in (a - half * .8, a - half * .4, a, a + half * .4, a + half * .8) for t in (.25, .5, .75)) else 0) - (.8 if a % (math.pi / 2) < .02 else 0)
                if best is None or sc > best[0]: best = (sc, p, a)
    if not best: return None
    _, p, a = best; z = lv["z"] + 1.35; return {"name": "room-" + r["id"], "room": r["id"], "level": lv["id"], "from": [p[0], p[1], z], "to": [p[0] + math.cos(a), p[1] + math.sin(a), z], "fov": fov, "shift": -.24 if fov > 60 else -.1}


# ---------------------------------------------------------------- commands
def selftest():
    def base():
        return {"name": "t", "country": "kr", "people": 1, "site": {"lot": [-2, -2, 12, 10], "lat": -7.25, "lon": 112.75, "tz": 7, "street": "bottom"}, "levels": [{"name": "G", "height": 2.6, "rooms": [
            {"id": "liv", "name": "Living", "use": "living", "rect": [0, 0, 4, 5]}, {"id": "bed", "name": "Bed", "use": "bedroom", "rect": [4, 0, 3.5, 3.4]}, {"id": "bath", "name": "Bath", "use": "bath", "rect": [4, 3.4, 3.5, 1.6]}],
            "doors": [{"at": [2, 5], "w": .9, "entry": True, "hinge": "left", "into": "liv"}, {"at": [4, 2.9], "w": .8, "into": "bed", "hinge": "bottom"}, {"at": [4, 4.2], "w": .7, "into": "bath", "hinge": "top"}],
            "windows": [{"at": [0, 2.5], "w": 2.0, "h": 1.4}, {"at": [7.5, 1.5], "w": 1.4, "h": 1.3}], "items": [
                {"type": "sofa3", "room": "liv", "wall": "top", "along": "center"}, {"type": "bed_single", "room": "bed", "wall": "right", "along": "start"}, {"type": "wardrobe", "w": 1.2, "room": "bed", "wall": "top", "along": "start"}, {"type": "toilet", "room": "bath", "wall": "right", "along": .75}]}]}
    has = lambda h, rule, word="": any(r == rule and word in t for _, r, _, t in check(prepare(h)))
    fails = lambda h: [x for x in check(prepare(h)) if x[0] == "FAIL"]
    n = 0
    def ok(cond, what):
        nonlocal n
        if not cond: raise SystemExit("selftest FAILED: " + what)
        n += 1
    ok(not fails(base()), "the clean plan must have no FAIL: %s" % fails(base()))
    def mut(f): h = base(); f(h["levels"][0], h); return h
    ok(has(mut(lambda l, h: l["rooms"][1].update(rect=[3.8, 0, 3.7, 3.4])), "overlap"), "overlapping rooms")
    ok(has(mut(lambda l, h: l["rooms"][1].update(rect=[4.06, 0, 3.44, 3.4])), "gap"), "gap between rooms")
    ok(has(mut(lambda l, h: l["doors"].pop(1)), "reach", "Bed"), "unreachable bedroom")
    ok(has(mut(lambda l, h: l["doors"].__setitem__(2, {"at": [5.5, 3.4], "w": .7, "into": "bath"}) or l["rooms"].append({"id": "st", "name": "Study", "use": "study", "rect": [7.5, 3.4, 2, 1.6]}) or l["doors"].append({"at": [7.5, 4.2], "w": .8})), "privacy", "Study"), "room behind a bathroom")
    ok(has(mut(lambda l, h: l["windows"].clear()), "daylight"), "no daylight")
    ok(has(mut(lambda l, h: l["windows"][0].update(fixed=True)), "air"), "no fresh air")
    ok(has(mut(lambda l, h: l["items"].append({"type": "box", "at": [4.65, 2.75], "w": .8, "d": .8})), "swing"), "door hits furniture")
    ok(has(mut(lambda l, h: l["items"].append({"type": "box", "at": [2, 2.6], "w": 3.7, "d": .4})), "walk"), "blocked path")
    ok(has(mut(lambda l, h: l["items"].append({"type": "armchair", "at": [2, .4]})), "item", "overlaps"), "furniture overlap")
    ok(has(mut(lambda l, h: l["items"].append({"type": "cabinet", "at": [.05, 3]})), "item", "wall"), "furniture in a wall")
    ok(has(mut(lambda l, h: l["items"].__setitem__(1, {"type": "bed_double", "room": "bed", "wall": "right", "along": "start"})), "space", "left") or has(mut(lambda l, h: l["items"].__setitem__(1, {"type": "bed_double", "room": "bed", "wall": "right", "along": "start"})), "space", "right"), "double bed against a wall")
    ok(has(mut(lambda l, h: l["windows"].append({"at": [4, 1.5], "w": 1})), "opening", "inside wall"), "window on an inside wall")
    ok(has(mut(lambda l, h: l["doors"].append({"at": [2, 2.5]})), "opening", "not on any wall"), "door in mid air")
    ok(has(mut(lambda l, h: l["windows"][0].update(at=[7.5, 3.3])), "opening", "fit"), "window across a wall")
    ok(has(mut(lambda l, h: h["site"].update(setback={"left": 3})), "setback"), "setback")
    ok(has(mut(lambda l, h: h["site"].update(lot=[0, -2, 10, 10])), "lot", "outer face"), "wall face over the lot line")
    ok(has(mut(lambda l, h: h["site"].update(max_coverage=.2)), "lot-rule", "coverage"), "coverage")
    ok(has(mut(lambda l, h: l.update(height=2.0, windows=[{"at": [0, 2.5], "w": 2, "h": 1.0}, {"at": [7.5, 1.5], "w": 1.4, "h": 1.0}], doors=[dict(d, h=1.9) for d in l["doors"]])), "ceiling"), "low ceiling")
    ok(has(mut(lambda l, h: l["items"].append({"type": "stairs", "at": [.6, 3.2], "w": .9, "d": 2.0, "steps": 11, "rise": 2.8})), "stairs"), "steep stairs")
    ok(has(mut(lambda l, h: l["items"].append({"type": "tall_cabinet", "room": "liv", "wall": "left", "along": 2.4})), "window"), "cabinet in front of a window")
    ok(has(mut(lambda l, h: l["items"].extend([{"type": "dining4", "at": [1.0, 3.6], "face": "down"}, {"type": "box", "at": [1.0, 4.3], "w": 1.8, "d": .3}])), "seat"), "seats against a wall of boxes")
    ok(not has(mut(lambda l, h: l["items"].extend([{"type": "counter", "room": "liv", "wall": "left", "along": 4.0, "w": 1.6, "h": .9}, {"type": "washer", "room": "liv", "wall": "left", "along": 4.0}])), "item", "overlaps"), "a washer may stand under a counter")
    ok(has(mut(lambda l, h: l.update(z=30) or l["windows"][0].update(sill=.45)), "fall"), "low sill high above ground")
    for bad in ({"levels": []}, {"levels": [{"rooms": [{"rect": [0, 0, 1, 1]}]}]}, {"levels": [{"rooms": [{"id": "a", "rect": [0, 0, 3, 3]}], "items": [{"type": "spaceship", "at": [1, 1]}]}]}):
        try: prepare(bad); ok(False, "bad file accepted")
        except Bad: n += 1
    az, el = sun(0, 0, 0, 80, 12); ok(el > 86, "equator at noon in March: sun overhead, got %.1f" % el)
    az, el = sun(-7.25, 112.75, 7, 172, 11.6); ok(abs(el - 59.3) < 1.5 and (az < 25 or az > 335), "7 degrees south in June at noon: sun in the north at 59, got %.0f %.1f" % (az, el))
    az, el = sun(37.55, 127, 9, 355, 12.5); ok(abs(el - 29) < 1.5 and abs(az - 180) < 12, "37.5 degrees north in December at noon: sun in the south at 29, got %.0f %.1f" % (az, el))
    az, _ = sun(-7.25, 112.75, 7, 80, 7); ok(70 < az < 110, "sunrise is in the east, got %.0f" % az)
    def hours(near): h = prepare({**base(), "site": {**base()["site"], "neighbours": near}}); lv = h["levels"][0]; o = lv["windows"][1]; return sun_hours(h, lv, lv["walls"][o["wall"]], o)
    ok(min(hours([])) >= 3 and max(hours([])) <= 5, "an east window on the equator side gets the morning sun, got %s" % hours([]))
    ok(max(hours([{"rect": [8.2, -20, 5, 50], "h": 12}])) == 0, "a tall neighbour takes the sun away, got %s" % hours([{"rect": [8.2, -20, 5, 50], "h": 12}]))
    h = prepare(base()); r = h["levels"][0]["rooms"][0]; ok(abs(area(r["clear"]) - (4 - .075 - .06) * (5 - .15)) < .01, "clear area takes the wall halves off")
    ok(abs(bearing(h, (1, 0)) - 90) < .01 and compass(bearing({"site": {"north": 90}}, (0, -1))) == "E", "compass")
    ok(len(scene(h)["views"]) >= 4, "automatic views"); ok("<svg" in plan_svg(h, h["levels"][0], "x")[0], "plan svg"); ft = fit_data(h, 0); ok(any(r[1] == "wardrobe" and r[7] == "0.75 m" for r in ft["rows"]) and "fit check" in plan_svg(h, h["levels"][0], "x", ft)[0], "fit drawing")
    print("selftest: %d checks passed" % n)


def draw(home, out, today):
    """Every file for one model, built in memory first so a failure leaves no half-written folder."""
    docs = {}; md = ["# Fit check", "", "Free space at each item, measured on a 5 cm grid, with the smallest workable and the recommended figure (references/standards.md), and the widest path that reaches it with chairs pushed in."]
    for n, lv in enumerate(home["levels"]):
        fit = fit_data(home, n)
        docs["level-%d.svg" % (n + 1)] = plan_svg(home, lv, today)[0]
        docs["level-%d-fit.svg" % (n + 1)] = plan_svg(home, lv, today, fit)[0]
        md += ["", "## %s" % lv["name"], "", "| Room | Item | Side | Free (m) | Smallest | Recommended | Enough | Reached by |", "|---|---|---|---|---|---|---|---|"] + ["| %s | %s | %s | %.2f | %.2f | %.2f | %s | %s |" % r for r in fit["rows"]]
    docs["fit.md"] = "\n".join(md) + "\n"; docs["schedule.md"] = schedule(home); docs["scene.json"] = json.dumps(scene(home), indent=2)
    out.mkdir()
    for name, text in docs.items(): (out / name).write_text(text, encoding="utf-8")
    print("wrote %s: %s" % (out, ", ".join(sorted(docs))))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", nargs="?", type=pathlib.Path); ap.add_argument("output", nargs="?", type=pathlib.Path, help="a new directory for the drawings")
    mode = ap.add_mutually_exclusive_group(); mode.add_argument("--check", action="store_true"); mode.add_argument("--items", action="store_true"); mode.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest: return selftest() or 0
    if a.items:
        for t, (w, d, h, z, tags) in ITEMS.items(): print("%-15s %.2f x %.2f x %.2f  %-5s %s" % (t, w, d, h, tags, "; ".join("%s %s" % (k, "/".join(str(x) for x in v)) for k, v in z.items())))
        return 0
    if not a.model or (not a.check and not a.output): ap.error("give MODEL OUTDIR to draw, or --check MODEL")
    try:
        home = load(a.model)
        if a.check:
            res = check(home); c = defaultdict(int)
            for lv, rule, where, text in res: c[lv] += 1; print("%-4s %-11s %-14s %s" % (lv, rule, where, text))
            print("\n%d FAIL, %d WARN, %d NOTE" % (c["FAIL"], c["WARN"], c["NOTE"])); return 1 if c["FAIL"] else 0
        draw(home, a.output, datetime.date.today().isoformat())
    except (KeyError, TypeError, ValueError, OSError, Bad) as e: print("floor_plan.py: %s" % e, file=sys.stderr); return 2
    return 0


if __name__ == "__main__": sys.exit(main())
