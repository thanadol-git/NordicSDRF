#!/usr/bin/env python3
"""Country proteomics Catan board -> status/plots/proteomics_catan.svg.

Reads only the campaign tables (stdlib):

  tables/countries.tsv
  tables/<country>.tsv          listed / annotated / in_corpus / …
  tables/authorship_people.tsv  person -> campaign country group
  tables/authorship_edges.tsv   co-authorship weights

Hex number = listed PXDs (country footprint). Region islands sit on fixed
world seats matching `status/plots/world.svg`. Roads = within-region
co-authorship (and shared-manifest bridges) between countries on each island.

    python scripts/plot_catan.py

Called from plot_status.write_plots / update_status.py on every status refresh.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "tables"
PLOT_PATH = ROOT / "status" / "plots" / "proteomics_catan.svg"

# ISO 3166-1 alpha-3 labels for this plot only (not used elsewhere).
SHORT = {
    "sweden": "SWE",
    "denmark": "DNK",
    "norway": "NOR",
    "finland": "FIN",
    "iceland": "ISL",
    "singapore": "SGP",
    "thailand": "THA",
    "malaysia": "MYS",
    "vietnam": "VNM",
    "philippines": "PHL",
    "indonesia": "IDN",
    "myanmar": "MMR",
    "laos": "LAO",
    "cambodia": "KHM",
    "brunei": "BRN",
    "timor_leste": "TLS",
    "india": "IND",
    "pakistan": "PAK",
    "nepal": "NPL",
    "sri_lanka": "LKA",
    "bangladesh": "BGD",
    "bhutan": "BTN",
    "maldives": "MDV",
    "afghanistan": "AFG",
    "israel": "ISR",
    "turkey": "TUR",
    "saudi_arabia": "SAU",
    "egypt": "EGY",
    "iran": "IRN",
    "uae": "ARE",
    "qatar": "QAT",
    "lebanon": "LBN",
    "cyprus": "CYP",
    "kuwait": "KWT",
    "jordan": "JOR",
    "syria": "SYR",
    "iraq": "IRQ",
    "oman": "OMN",
    "yemen": "YEM",
    "bahrain": "BHR",
    "palestine": "PSE",
    "kazakhstan": "KAZ",
    "uzbekistan": "UZB",
    "kyrgyzstan": "KGZ",
    "tajikistan": "TJK",
    "turkmenistan": "TKM",
    "australia": "AUS",
    "new_zealand": "NZL",
    "papua_new_guinea": "PNG",
    "fiji": "FJI",
    "samoa": "WSM",
    "tonga": "TON",
    "vanuatu": "VUT",
    "south_africa": "ZAF",
    "kenya": "KEN",
    "nigeria": "NGA",
    "malawi": "MWI",
    "uganda": "UGA",
    "sudan": "SDN",
    "ghana": "GHA",
    "tunisia": "TUN",
    "senegal": "SEN",
    "mozambique": "MOZ",
    "ethiopia": "ETH",
    "tanzania": "TZA",
    "cameroon": "CMR",
    "morocco": "MAR",
    "madagascar": "MDG",
    "mauritius": "MUS",
    "burkina_faso": "BFA",
    "eswatini": "SWZ",
    "algeria": "DZA",
    "namibia": "NAM",
    "rwanda": "RWA",
    "zambia": "ZMB",
    "cote_divoire": "CIV",
    "gabon": "GAB",
    "liberia": "LBR",
    "mali": "MLI",
    "benin": "BEN",
    "zimbabwe": "ZWE",
    "botswana": "BWA",
    "libya": "LBY",
    "angola": "AGO",
    "drc": "COD",
    "china": "CHN",
    "japan": "JPN",
    "south_korea": "KOR",
    "taiwan": "TWN",
    "hong_kong": "HKG",
    "macau": "MAC",
    "mongolia": "MNG",
    "brazil": "BRA",
    "argentina": "ARG",
    "chile": "CHL",
    "colombia": "COL",
    "peru": "PER",
    "uruguay": "URY",
    "venezuela": "VEN",
    "ecuador": "ECU",
    "paraguay": "PRY",
    "bolivia": "BOL",
    "costa_rica": "CRI",
    "panama": "PAN",
    "belize": "BLZ",
    "nicaragua": "NIC",
    "guatemala": "GTM",
    "el_salvador": "SLV",
    "honduras": "HND",
    "usa": "USA",
    "canada": "CAN",
    "mexico": "MEX",
    "cuba": "CUB",
    "jamaica": "JAM",
    "puerto_rico": "PRI",
    "dominican_republic": "DOM",
    "trinidad_and_tobago": "TTO",
    "barbados": "BRB",
    "haiti": "HTI",
    "greenland": "GRL",
    "unmapped": "UNM",
    "germany": "DEU",
    "united_kingdom": "GBR",
    "switzerland": "CHE",
    "france": "FRA",
    "netherlands": "NLD",
    "spain": "ESP",
    "italy": "ITA",
    "austria": "AUT",
    "belgium": "BEL",
    "ireland": "IRL",
    "czechia": "CZE",
    "poland": "POL",
    "portugal": "PRT",
    "russia": "RUS",
    "greece": "GRC",
    "hungary": "HUN",
    "romania": "ROU",
    "slovakia": "SVK",
    "croatia": "HRV",
    "slovenia": "SVN",
    "bulgaria": "BGR",
    "serbia": "SRB",
    "lithuania": "LTU",
    "latvia": "LVA",
    "estonia": "EST",
    "luxembourg": "LUX",
    "belarus": "BLR",
    "moldova": "MDA",
    "bosnia_herzegovina": "BIH",
    "north_macedonia": "MKD",
    "albania": "ALB",
    "montenegro": "MNE",
    "kosovo": "XKX",
    "malta": "MLT",
    "georgia": "GEO",
    "armenia": "ARM",
    "azerbaijan": "AZE",
    "liechtenstein": "LIE",
    "monaco": "MCO",
    "andorra": "AND",
    "san_marino": "SMR",
    "ukraine": "UKR",
}

# Legend / island order matches plot_status.WORLD_REGIONS (world.svg), minus
# non-geographic buckets. Packing still uses REGION_LONLAT, not this order.
REGIONS = [
    ("nordic", "Nordic"),
    ("europe", "Europe"),
    ("north_america", "North America"),
    ("east_asia", "East Asia"),
    ("middle_east", "Middle East"),
    ("south_asia", "South Asia"),
    ("sea", "SEA"),
    ("oceania", "Oceania"),
    ("south_america", "South America"),
    ("central_america", "Central America"),
    ("caribbean", "Caribbean"),
    ("africa", "Africa"),
    ("central_asia", "Central Asia"),
    ("russia", "Russia"),
]
REGION_CLASS = {
    "nordic": "r-nordic",
    "middle_east": "r-me",
    "south_asia": "r-sa",
    "sea": "r-sea",
    "central_asia": "r-ca",
    "oceania": "r-oc",
    "africa": "r-af",
    "east_asia": "r-ea",
    "south_america": "r-sam",
    "central_america": "r-cam",
    "caribbean": "r-car",
    "north_america": "r-nam",
    "europe": "r-eu",
    "russia": "r-ru",
}

# Base hex size; crowded islands shrink so the Mercator world layout survives
# (Europe alone has ~30 countries after the full-catalog sync).
HEX_SIZE = 52
HEX_SIZE_MIN = 20.0
# Target spiral rings at full HEX_SIZE before we start shrinking.
HEX_TARGET_RINGS = 2.5
# Gap between island bounding circles (px).
ISLAND_GAP = 14
# Soft circle pack (hex-aware pass cleans real tile collisions afterward).
PACK_RADIUS_SCALE = 0.92
# Wide world canvas (panel on the left; legend on top).
BOARD = (200, 110, 1880, 980)  # x0, y0, x1, y1
# Soft pull toward fixed world seats after overlap separation (1 = snap hard).
SEAT_ANCHOR = 0.72

# Fixed world seats as fractions of BOARD — same region geography as world.svg.
# (x: 0=west … 1=east, y: 0=north … 1=south). Mercator lon/lat kept for docs /
# tooling but packing uses these seats so crowded Europe cannot migrate east of Asia.
REGION_SEATS: dict[str, tuple[float, float]] = {
    "north_america": (0.14, 0.18),
    "central_america": (0.16, 0.40),
    "caribbean": (0.26, 0.36),
    "south_america": (0.18, 0.68),
    "nordic": (0.46, 0.10),
    "europe": (0.46, 0.30),
    "africa": (0.46, 0.64),
    "russia": (0.66, 0.12),
    "middle_east": (0.58, 0.42),
    "central_asia": (0.68, 0.28),
    "south_asia": (0.70, 0.48),
    "east_asia": (0.84, 0.22),
    "sea": (0.84, 0.48),
    "oceania": (0.90, 0.72),
}
# Lon/lat mirrors the seats (for anything that still wants geographic labels).
REGION_LONLAT: dict[str, tuple[float, float]] = {
    "north_america": (-100.0, 40.0),
    "central_america": (-90.0, 15.0),
    "caribbean": (-72.0, 20.0),
    "south_america": (-60.0, -15.0),
    "nordic": (15.0, 62.0),
    "europe": (10.0, 50.0),
    "russia": (90.0, 60.0),
    "africa": (20.0, 5.0),
    "middle_east": (45.0, 28.0),
    "central_asia": (65.0, 42.0),
    "east_asia": (115.0, 35.0),
    "south_asia": (78.0, 22.0),
    "sea": (115.0, 5.0),
    "oceania": (145.0, -25.0),
}

# (north, south) pairs that must keep north above south after packing (SVG y).
MAP_NS_ORDER = (
    ("nordic", "europe"),
    ("europe", "africa"),
    ("europe", "middle_east"),
    ("nordic", "middle_east"),
    ("russia", "middle_east"),
    ("north_america", "central_america"),
    ("north_america", "caribbean"),
    ("central_america", "south_america"),
    ("caribbean", "south_america"),
    ("russia", "central_asia"),
    ("russia", "east_asia"),
    ("russia", "south_asia"),
    ("central_asia", "south_asia"),
    ("east_asia", "south_asia"),
    ("east_asia", "sea"),
    ("east_asia", "oceania"),
    ("south_asia", "oceania"),
    ("sea", "oceania"),
    ("middle_east", "africa"),
)
# (west, east) pairs that must keep west left of east after packing (SVG x).
MAP_WE_ORDER = (
    ("north_america", "europe"),
    ("north_america", "africa"),
    ("north_america", "nordic"),
    ("central_america", "caribbean"),
    ("central_america", "africa"),
    ("central_america", "europe"),
    ("caribbean", "africa"),
    ("caribbean", "europe"),
    ("south_america", "africa"),
    ("europe", "russia"),
    ("europe", "middle_east"),
    ("europe", "east_asia"),
    ("nordic", "russia"),
    ("africa", "middle_east"),
    ("middle_east", "south_asia"),
    ("middle_east", "central_asia"),
    ("south_asia", "sea"),
    ("south_asia", "east_asia"),
    ("central_asia", "east_asia"),
    ("russia", "east_asia"),
    ("sea", "oceania"),
    ("east_asia", "oceania"),
)


def _read_countries() -> list[dict]:
    rows = list(csv.DictReader((TABLE_DIR / "countries.tsv").open(), delimiter="\t"))
    # Affinity PAD and catalog leftovers are not geographic hex islands.
    skip = {"affinity", "unmapped"}
    return [r for r in rows if r.get("region") not in skip]


def _city_totals(slug: str) -> dict[str, int]:
    path = TABLE_DIR / f"{slug}.tsv"
    keys = ["listed", "annotated", "in_corpus", "todo", "blocked", "sandbox", "pride_hits"]
    if not path.exists():
        return {k: 0 for k in keys}
    rows = list(csv.DictReader(path.open(), delimiter="\t"))
    out = {k: sum(int(r.get(k) or 0) for r in rows) for k in keys}
    if not out["listed"]:
        out["listed"] = out["pride_hits"]
    return out


def _nodes() -> list[dict]:
    nodes = []
    for c in _read_countries():
        m = _city_totals(c["country"])
        nodes.append(
            {
                "id": c["country"],
                "name": c["name"],
                "region": c["region"],
                "status": c["status"],
                "listed": m["listed"],
                "annotated": m["annotated"],
                "in_corpus": m["in_corpus"],
                "todo": m["todo"],
                "covered": m["annotated"] + m["in_corpus"],
            }
        )
    return nodes


def _region_of(nodes: list[dict]) -> dict[str, str]:
    return {n["id"]: n["region"] for n in nodes}


def _coauthor_pair_weights(valid: set[str]) -> dict[tuple[str, str], int]:
    """Country–country co-authorship weights from authorship_*.tsv."""
    people_path = TABLE_DIR / "authorship_people.tsv"
    edges_path = TABLE_DIR / "authorship_edges.tsv"
    if not people_path.exists() or not edges_path.exists():
        return {}
    people = {p["key"]: p for p in csv.DictReader(people_path.open(), delimiter="\t")}

    def country_of(key: str) -> str | None:
        p = people.get(key)
        if not p:
            return None
        g = p.get("group") or ""
        return g if g in valid else None

    pair: dict[tuple[str, str], int] = defaultdict(int)
    for e in csv.DictReader(edges_path.open(), delimiter="\t"):
        ca, cb = country_of(e["a"]), country_of(e["b"])
        if ca and cb and ca != cb:
            a, b = sorted([ca, cb])
            pair[(a, b)] += int(e["shared"])
    return pair


def _overlap_pair_weights(valid: set[str], region_of: dict[str, str]) -> dict[tuple[str, str], int]:
    """Within-region bridges: accessions listed under two countries in the same region.

    Fills gaps where authorship tables are still Nordic-only; co-authorship
    weights dominate once plot_authorship.py covers a region.
    """
    acc_countries: dict[str, set[str]] = defaultdict(set)
    lists = ROOT / "lists"
    if not lists.is_dir():
        return {}
    for path in lists.glob("*/*.txt"):
        if path.stem == "rest_of_country" or path.parent.name == "unmapped":
            continue
        country = path.parent.name
        if country not in valid:
            continue
        for ln in path.read_text().splitlines():
            t = ln.strip()
            if t and not t.startswith("#"):
                acc_countries[t.split()[0]].add(country)

    pair: dict[tuple[str, str], int] = defaultdict(int)
    for countries in acc_countries.values():
        by_reg: dict[str, list[str]] = defaultdict(list)
        for c in countries:
            by_reg[region_of.get(c, "")].append(c)
        for reg, cs in by_reg.items():
            if not reg or len(cs) < 2:
                continue
            uniq = sorted(set(cs))
            for i, a in enumerate(uniq):
                for b in uniq[i + 1 :]:
                    pair[(a, b)] += 1
    return pair


def _within_region_pairs(nodes: list[dict]) -> dict[str, list[tuple[str, str, int]]]:
    """region -> [(a, b, weight), ...] sorted by weight descending (a < b)."""
    valid = {n["id"] for n in nodes if n.get("listed", 0) > 0}
    region_of = _region_of(nodes)
    pair = _coauthor_pair_weights(valid)
    for key, w in _overlap_pair_weights(valid, region_of).items():
        pair[key] = max(pair.get(key, 0), w)

    by_region: dict[str, list[tuple[str, str, int]]] = defaultdict(list)
    for (a, b), w in pair.items():
        ra, rb = region_of.get(a), region_of.get(b)
        if not ra or ra != rb or a not in valid or b not in valid:
            continue
        by_region[ra].append((a, b, w))
    for reg in by_region:
        by_region[reg].sort(key=lambda t: -t[2])
    return by_region


def _region_roads(nodes: list[dict], *, max_per_region: int = 12) -> list[dict]:
    """Within-island roads for every region (same idea as the old Nordic-only roads)."""
    out: list[dict] = []
    for reg, edges in _within_region_pairs(nodes).items():
        for a, b, w in edges[:max_per_region]:
            out.append({"a": a, "b": b, "shared": w, "region": reg})
    out.sort(key=lambda r: -r["shared"])
    return out


def _nordic_roads(valid: set[str]) -> list[dict]:
    """Back-compat wrapper; prefer `_region_roads(nodes)`."""
    nodes = [{"id": c, "region": "nordic", "listed": 1} for c in valid]
    return [l for l in _region_roads(nodes) if l.get("region") == "nordic"]


# Pointy-top axial neighbor offsets.
_HEX_DIRS = ((1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1))


def _axial_to_pixel(q: float, r: float, size: float) -> tuple[float, float]:
    """Pointy-top axial → pixel (matches `_hex_points` vertex angles)."""
    return (
        size * math.sqrt(3) * (q + r / 2.0),
        size * 1.5 * r,
    )


def _spiral_cells(n: int) -> list[tuple[int, int]]:
    out = [(0, 0)]
    if n <= 1:
        return out[:n]
    ring = 1
    while len(out) < n:
        q, r = -ring, 0
        for dq, dr in [(1, -1), (1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1)]:
            for _ in range(ring):
                out.append((q, r))
                q += dq
                r += dr
                if len(out) >= n:
                    return out
        ring += 1
    return out


def _edge_weight(edges: list[tuple[str, str, int]], a: str, b: str) -> int:
    x, y = (a, b) if a < b else (b, a)
    for u, v, w in edges:
        if u == x and v == y:
            return w
    return 0


def _axial_layout_by_roads(
    members: list[dict],
    edges: list[tuple[str, str, int]],
) -> dict[str, tuple[int, int]]:
    """Place countries on a hex grid so stronger roads become adjacent.

    Greedy: seed the most-connected country at (0,0), then attach each
    unplaced endpoint of the strongest remaining edge next to its placed
    partner (preferring cells that maximize adjacent road weight).
    """
    ids = [m["id"] for m in members]
    if not ids:
        return {}
    if len(ids) == 1:
        return {ids[0]: (0, 0)}

    id_set = set(ids)
    edges = [(a, b, w) for a, b, w in edges if a in id_set and b in id_set]
    edges.sort(key=lambda t: -t[2])
    listed = {m["id"]: m["listed"] for m in members}
    strength: dict[str, int] = defaultdict(int)
    for a, b, w in edges:
        strength[a] += w
        strength[b] += w

    seed = max(ids, key=lambda i: (strength[i], listed.get(i, 0), i))
    pos: dict[str, tuple[int, int]] = {seed: (0, 0)}
    occupied = {(0, 0)}

    def nbrs(q: int, r: int):
        for dq, dr in _HEX_DIRS:
            yield q + dq, r + dr

    def place_near(country: str, anchors: list[tuple[int, int]]) -> tuple[int, int]:
        candidates: list[tuple[int, int]] = []
        seen: set[tuple[int, int]] = set()
        for aq, ar in anchors:
            for cell in nbrs(aq, ar):
                if cell not in occupied and cell not in seen:
                    seen.add(cell)
                    candidates.append(cell)
        if not candidates:
            for cell in _spiral_cells(len(occupied) + 40):
                if cell not in occupied:
                    return cell
            return (0, len(occupied))

        best: tuple[int, int] | None = None
        best_key: tuple[int, int, int] | None = None
        for cell in candidates:
            score = 0
            for nq, nr in nbrs(*cell):
                for cid, (cq, cr) in pos.items():
                    if (cq, cr) == (nq, nr):
                        score += _edge_weight(edges, country, cid)
            # Prefer higher adjacent road weight, then closer to origin.
            dist = abs(cell[0]) + abs(cell[1]) + abs(cell[0] + cell[1])
            key = (score, -dist, -abs(cell[0]) - abs(cell[1]))
            if best is None or key > best_key:
                best = cell
                best_key = key
        assert best is not None
        return best

    # Attach along strongest edges first (one endpoint already placed).
    progress = True
    while len(pos) < len(ids) and progress:
        progress = False
        for a, b, _w in edges:
            if a in pos and b not in pos:
                cell = place_near(b, [pos[a]])
                pos[b] = cell
                occupied.add(cell)
                progress = True
            elif b in pos and a not in pos:
                cell = place_near(a, [pos[b]])
                pos[a] = cell
                occupied.add(cell)
                progress = True

    # Disconnected leftovers: place by listed size near the cluster.
    for mid in sorted(ids, key=lambda i: (-listed.get(i, 0), -strength[i], i)):
        if mid in pos:
            continue
        cell = place_near(mid, list(pos.values()) or [(0, 0)])
        pos[mid] = cell
        occupied.add(cell)

    return pos


def _spiral_rings(n: int) -> int:
    if n <= 1:
        return 0
    ring, count = 0, 1
    while count < n:
        ring += 1
        count += 6 * ring
    return ring


def _hex_size_for(rid: str, n: int) -> float:
    """Shrink hexes on crowded islands so region seats stay on a world map.

    Without this, Europe (~30 countries) balloons and packing pushes it past Asia.
    """
    del rid  # same rule for every region; kept for call-site clarity
    rings = max(_spiral_rings(n), 1)
    if rings <= HEX_TARGET_RINGS:
        return float(HEX_SIZE)
    return max(HEX_SIZE_MIN, HEX_SIZE * HEX_TARGET_RINGS / rings)

def _island_radius(n: int, size: float) -> float:
    """Bounding radius from island origin to outer hex vertex (+ label room)."""
    rings = _spiral_rings(n)
    # Pointy-top: farthest neighbor center ≈ size * sqrt(3) * rings
    return size * math.sqrt(3) * rings + size + 10


def _mercator_xy(lon: float, lat: float) -> tuple[float, float]:
    """Spherical Mercator in unitless map space (x=lon, y=mercator(lat))."""
    # Clamp latitude so polar regions stay finite (Nordic ~63° is fine).
    lat = max(-85.0, min(85.0, lat))
    lat_rad = math.radians(lat)
    return lon, math.degrees(math.log(math.tan(math.pi / 4.0 + lat_rad / 2.0)))


def _seat_xy(
    rid: str,
    board: tuple[float, float, float, float],
    radius: float,
) -> tuple[float, float]:
    """Map a region seat fraction onto the board, padded by island radius."""
    x0, y0, x1, y1 = board
    fx, fy = REGION_SEATS.get(rid, (0.5, 0.5))
    pad_x = radius + 8
    pad_y = radius + 18
    cx = x0 + pad_x + fx * max(1.0, (x1 - x0) - 2 * pad_x)
    cy = y0 + pad_y + fy * max(1.0, (y1 - y0) - 2 * pad_y)
    return cx, cy


def _pack_islands(
    specs: list[tuple[str, float]],
    board: tuple[float, float, float, float],
) -> dict[str, tuple[float, float]]:
    """Place islands on fixed world.svg seats, then resolve overlaps."""
    x0, y0, x1, y1 = board
    if not specs:
        return {}

    origins: dict[str, tuple[float, float]] = {}
    radii: dict[str, float] = {}
    seats: dict[str, tuple[float, float]] = {}
    for rid, radius in specs:
        cx, cy = _seat_xy(rid, board, radius)
        origins[rid] = (cx, cy)
        seats[rid] = (cx, cy)
        radii[rid] = radius

    # 2) Separate overlapping circles with geographic-preserving pushes.
    ids = [rid for rid, _ in specs]
    for _ in range(400):
        moved = False
        for i, a in enumerate(ids):
            ax, ay = origins[a]
            ar = radii[a]
            for b in ids[i + 1 :]:
                bx, by = origins[b]
                br = radii[b]
                dx, dy = bx - ax, by - ay
                dist = math.hypot(dx, dy) or 0.01
                need = (ar + br) * PACK_RADIUS_SCALE + ISLAND_GAP
                if dist >= need:
                    continue
                push = (need - dist) / 2.0 + 1.0
                ux, uy = dx / dist, dy / dist
                # Smaller islands move more so big continents keep their map seat.
                wa, wb = br / (ar + br), ar / (ar + br)
                origins[a] = (ax - ux * push * 2 * wa, ay - uy * push * 2 * wa)
                origins[b] = (bx + ux * push * 2 * wb, by + uy * push * 2 * wb)
                ax, ay = origins[a]
                moved = True
        # Keep islands inside the board after each pass.
        for rid in ids:
            cx, cy = origins[rid]
            r = radii[rid] * PACK_RADIUS_SCALE
            origins[rid] = (
                min(max(cx, x0 + r), x1 - r),
                min(max(cy, y0 + r + 16), y1 - r),
            )
        if not moved:
            break

    def _clamp() -> None:
        for rid in ids:
            cx, cy = origins[rid]
            r = radii[rid] * PACK_RADIUS_SCALE
            origins[rid] = (
                min(max(cx, x0 + r), x1 - r),
                min(max(cy, y0 + r + 16), y1 - r),
            )

    def _separate(rounds: int) -> None:
        for _ in range(rounds):
            moved = False
            for i, a in enumerate(ids):
                ax, ay = origins[a]
                ar = radii[a]
                for b in ids[i + 1 :]:
                    bx, by = origins[b]
                    br = radii[b]
                    dx, dy = bx - ax, by - ay
                    dist = math.hypot(dx, dy) or 0.01
                    need = (ar + br) * PACK_RADIUS_SCALE + ISLAND_GAP
                    if dist >= need:
                        continue
                    push = (need - dist) / 2.0 + 1.0
                    ux, uy = dx / dist, dy / dist
                    wa, wb = br / (ar + br), ar / (ar + br)
                    origins[a] = (ax - ux * push * 2 * wa, ay - uy * push * 2 * wa)
                    origins[b] = (bx + ux * push * 2 * wb, by + uy * push * 2 * wb)
                    ax, ay = origins[a]
                    moved = True
            _clamp()
            if not moved:
                break

    # 3) Re-assert N/S and W/E map order, alternating with separation.
    def _enforce_ns() -> bool:
        fixed = False
        for north, south in MAP_NS_ORDER:
            if north not in origins or south not in origins:
                continue
            nx, ny = origins[north]
            sx, sy = origins[south]
            need = (radii[north] + radii[south]) * PACK_RADIUS_SCALE + ISLAND_GAP
            # SVG y grows downward: north must have smaller y, with clearance.
            if sy >= ny + need * 0.72:
                continue
            mid = (ny + sy) / 2.0
            gap = need * 0.72 / 2.0
            dx = 12.0 if abs(nx - sx) < 1 else 0.0
            origins[north] = (nx - dx, mid - gap)
            origins[south] = (sx + dx, mid + gap)
            fixed = True
        _clamp()
        return fixed

    def _enforce_we() -> bool:
        fixed = False
        for west, east in MAP_WE_ORDER:
            if west not in origins or east not in origins:
                continue
            wx, wy = origins[west]
            ex, ey = origins[east]
            need = (radii[west] + radii[east]) * PACK_RADIUS_SCALE + ISLAND_GAP
            # SVG x grows rightward: west must have smaller x, with clearance.
            if ex >= wx + need * 0.72:
                continue
            mid = (wx + ex) / 2.0
            gap = need * 0.72 / 2.0
            dy = 12.0 if abs(wy - ey) < 1 else 0.0
            origins[west] = (mid - gap, wy - dy)
            origins[east] = (mid + gap, ey + dy)
            fixed = True
        _clamp()
        return fixed

    def _enforce_americas_stack() -> bool:
        """Keep Central America between North and South America (same column)."""
        needed = ("north_america", "central_america", "south_america")
        if any(r not in origins for r in needed):
            return False
        nx, ny = origins["north_america"]
        cx, cy = origins["central_america"]
        sx, sy = origins["south_america"]
        rn = radii["north_america"]
        rc = radii["central_america"]
        rs = radii["south_america"]
        # Shared Americas longitude ≈ mean of NA/SA.
        tx = (nx + sx) / 2.0
        # Vertical stack with clearance.
        gap_nc = ((rn + rc) * PACK_RADIUS_SCALE + ISLAND_GAP) * 0.72
        gap_cs = ((rc + rs) * PACK_RADIUS_SCALE + ISLAND_GAP) * 0.72
        # Place CA midway in the free band between NA and SA.
        top = ny + gap_nc
        bot = sy - gap_cs
        if bot < top:
            # Not enough room: expand NA/SA apart around CA.
            mid = (ny + sy) / 2.0
            origins["north_america"] = (tx, mid - gap_nc - rc * 0.1)
            origins["south_america"] = (tx, mid + gap_cs + rc * 0.1)
            nx, ny = origins["north_america"]
            sx, sy = origins["south_america"]
            top = ny + gap_nc
            bot = sy - gap_cs
        ty = (top + bot) / 2.0
        moved = (
            abs(cx - tx) > 1.5
            or abs(cy - ty) > 1.5
            or abs(nx - tx) > 1.5
            or abs(sx - tx) > 1.5
        )
        origins["north_america"] = (tx, ny)
        origins["central_america"] = (tx, ty)
        origins["south_america"] = (tx, sy)
        _clamp()
        return moved

    def _enforce_caribbean_east() -> bool:
        """Keep Caribbean just east of Central America, near the same latitude."""
        if "caribbean" not in origins or "central_america" not in origins:
            return False
        cx, cy = origins["central_america"]
        kx, ky = origins["caribbean"]
        need = (radii["central_america"] + radii["caribbean"]) * PACK_RADIUS_SCALE + ISLAND_GAP
        tx = cx + need * 0.72
        ty = cy - radii["caribbean"] * 0.15
        moved = abs(kx - tx) > 1.5 or abs(ky - ty) > 1.5
        origins["caribbean"] = (tx, ty)
        _clamp()
        return moved

    for _ in range(14):
        changed = (
            _enforce_ns()
            | _enforce_we()
            | _enforce_americas_stack()
            | _enforce_caribbean_east()
        )
        _separate(120)
        if not changed:
            if not (
                _enforce_ns()
                | _enforce_we()
                | _enforce_americas_stack()
                | _enforce_caribbean_east()
            ):
                break
            _separate(120)
    # Final clearance pass (order already asserted).
    _separate(200)
    _enforce_americas_stack()
    _enforce_caribbean_east()
    _separate(80)

    # Pull back toward world.svg seats so overlap fixes cannot relocate continents.
    for rid in ids:
        sx, sy = seats[rid]
        cx, cy = origins[rid]
        origins[rid] = (
            sx + (cx - sx) * (1.0 - SEAT_ANCHOR),
            sy + (cy - sy) * (1.0 - SEAT_ANCHOR),
        )
    _separate(60)
    _enforce_ns()
    _enforce_we()
    _enforce_americas_stack()
    _enforce_caribbean_east()
    _clamp()
    return origins


def _resolve_cross_island_hexes(
    origins: dict[str, tuple[float, float]],
    by_region: dict[str, list[dict]],
    sizes: dict[str, float],
    board: tuple[float, float, float, float],
    axial_by_region: dict[str, dict[str, tuple[int, int]]] | None = None,
    rounds: int = 160,
) -> None:
    """Nudge island origins until no hex centers from different islands collide."""
    x0, y0, x1, y1 = board
    ids = [rid for rid in origins if rid in by_region]
    # Clear water ≈ one hex flat-to-flat between islands.
    min_sep = float(HEX_SIZE) * math.sqrt(3) * 1.08
    axial_by_region = axial_by_region or {}

    def _cells(rid: str) -> list[tuple[float, float]]:
        ox, oy = origins[rid]
        size = sizes[rid]
        members = by_region[rid]
        axial = axial_by_region.get(rid) or {
            n["id"]: qr for n, qr in zip(members, _spiral_cells(len(members)))
        }
        out: list[tuple[float, float]] = []
        for n in members:
            q, r = axial.get(n["id"], (0, 0))
            px, py = _axial_to_pixel(q, r, size)
            out.append((ox + px, oy + py))
        return out

    for _ in range(rounds):
        moved = False
        cells = {rid: _cells(rid) for rid in ids}
        for i, a in enumerate(ids):
            for b in ids[i + 1 :]:
                worst = 0.0
                wx = wy = 0.0
                for ax, ay in cells[a]:
                    for bx, by in cells[b]:
                        d = math.hypot(bx - ax, by - ay) or 0.01
                        if d >= min_sep:
                            continue
                        push = min_sep - d
                        if push > worst:
                            worst = push
                            wx, wy = (bx - ax) / d, (by - ay) / d
                if worst <= 0:
                    continue
                # Split the push; smaller islands yield more.
                na, nb = max(1, len(cells[a])), max(1, len(cells[b]))
                wa, wb = nb / (na + nb), na / (na + nb)
                ax, ay = origins[a]
                bx, by = origins[b]
                origins[a] = (ax - wx * worst * wa, ay - wy * worst * wa)
                origins[b] = (bx + wx * worst * wb, by + wy * worst * wb)
                moved = True
        for rid in ids:
            cx, cy = origins[rid]
            r = sizes[rid] + 8
            origins[rid] = (
                min(max(cx, x0 + r), x1 - r),
                min(max(cy, y0 + r + 16), y1 - r),
            )
        if not moved:
            break


def _hex_points(cx: float, cy: float, size: float) -> str:
    # Pointy-top vertices (30°, 90°, …) — same orientation as `_axial_to_pixel`.
    return " ".join(
        f"{cx + size * math.cos(math.radians(60 * i - 30)):.2f},"
        f"{cy + size * math.sin(math.radians(60 * i - 30)):.2f}"
        for i in range(6)
    )


def _pie_slice_path(cx: float, cy: float, radius: float, fraction: float) -> str | None:
    """Pizza wedge from 12 o'clock, clockwise, covering `fraction` of the circle."""
    fraction = max(0.0, min(1.0, fraction))
    if fraction <= 0:
        return None
    if fraction >= 1:
        # Full disk.
        return (
            f"M {cx - radius:.2f},{cy:.2f} "
            f"a {radius:.2f},{radius:.2f} 0 1,1 {2 * radius:.2f},0 "
            f"a {radius:.2f},{radius:.2f} 0 1,1 {-2 * radius:.2f},0 Z"
        )
    # Start at top (-90°); sweep clockwise (SVG sweep-flag=1).
    start = -math.pi / 2
    sweep = 2 * math.pi * fraction
    end = start + sweep
    x1 = cx + radius * math.cos(start)
    y1 = cy + radius * math.sin(start)
    x2 = cx + radius * math.cos(end)
    y2 = cy + radius * math.sin(end)
    large = 1 if sweep > math.pi else 0
    return (
        f"M {cx:.2f},{cy:.2f} L {x1:.2f},{y1:.2f} "
        f"A {radius:.2f},{radius:.2f} 0 {large},1 {x2:.2f},{y2:.2f} Z"
    )


def _road_endpoints(ax: float, ay: float, bx: float, by: float, size: float):
    mx, my = (ax + bx) / 2, (ay + by) / 2
    dx, dy = bx - ax, by - ay
    length = math.hypot(dx, dy) or 1
    px, py = -dy / length, dx / length
    h = size * 0.42
    return mx - px * h, my - py * h, mx + px * h, my + py * h, px, py


def catan_svg(nodes: list[dict], links: list[dict], queried: str | None = None) -> str:
    visible = [n for n in nodes if n["listed"] > 0]
    by_region: dict[str, list[dict]] = {}
    for n in visible:
        by_region.setdefault(n["region"], []).append(n)
    for rid in by_region:
        by_region[rid].sort(key=lambda n: (-n["listed"], -n["covered"]))

    # Full within-region edge lists drive hex seating (not only the drawn top-N).
    region_edges = _within_region_pairs(visible)
    axial_by_region = {
        rid: _axial_layout_by_roads(members, region_edges.get(rid, []))
        for rid, members in by_region.items()
    }

    sizes: dict[str, float] = {}
    radii: dict[str, float] = {}
    for rid, members in by_region.items():
        sizes[rid] = _hex_size_for(rid, len(members))
        radii[rid] = _island_radius(len(members), sizes[rid])

    origins = _pack_islands(
        [(rid, radii[rid]) for rid, _ in REGIONS if rid in by_region],
        BOARD,
    )
    _resolve_cross_island_hexes(origins, by_region, sizes, BOARD, axial_by_region)

    def _pin_americas_column() -> None:
        if not all(r in origins for r in ("north_america", "central_america", "south_america")):
            return
        nx, ny = origins["north_america"]
        _, cy = origins["central_america"]
        sx, sy = origins["south_america"]
        tx = (nx + sx) / 2.0
        if not (ny < cy < sy):
            cy = (ny + sy) / 2.0
        origins["north_america"] = (tx, ny)
        origins["central_america"] = (tx, cy)
        origins["south_america"] = (tx, sy)
        if "caribbean" in origins:
            need = (
                (radii["central_america"] + radii["caribbean"]) * PACK_RADIUS_SCALE
                + ISLAND_GAP
            )
            origins["caribbean"] = (tx + need * 0.72, cy - radii["caribbean"] * 0.15)

    _pin_americas_column()
    _resolve_cross_island_hexes(
        origins, by_region, sizes, BOARD, axial_by_region, rounds=40
    )

    layout: dict[str, tuple[float, float, float]] = {}
    for rid, members in by_region.items():
        ox, oy = origins[rid]
        size = sizes[rid]
        axial = axial_by_region[rid]
        for n in members:
            q, r = axial.get(n["id"], (0, 0))
            px, py = _axial_to_pixel(q, r, size)
            layout[n["id"]] = (ox + px, oy + py, size)

    # Scale + recenter the whole map so hexes dominate the canvas.
    x0, y0, x1, y1 = BOARD
    if layout:
        xs = [xy[0] for xy in layout.values()]
        ys = [xy[1] for xy in layout.values()]
        hs0 = next(iter(layout.values()))[2]
        pad = hs0 + 8
        min_x, max_x = min(xs) - pad, max(xs) + pad
        min_y, max_y = min(ys) - pad - 16, max(ys) + pad  # -16 for island titles
        src_w = max(1.0, max_x - min_x)
        src_h = max(1.0, max_y - min_y)
        dst_w = max(1.0, x1 - x0)
        dst_h = max(1.0, y1 - y0)
        scale = min(dst_w / src_w, dst_h / src_h)
        # Grow into the board, but keep geographic seats (don't blow Europe past Asia).
        scale = max(0.85, min(1.25, scale))
        cx_src = (min_x + max_x) / 2
        cy_src = (min_y + max_y) / 2
        cx_dst = (x0 + x1) / 2
        cy_dst = (y0 + y1) / 2

        def _map_xy(x: float, y: float) -> tuple[float, float]:
            return (cx_dst + (x - cx_src) * scale, cy_dst + (y - cy_src) * scale)

        layout = {
            cid: (*_map_xy(x, y), s * scale)
            for cid, (x, y, s) in layout.items()
        }
        origins = {rid: _map_xy(ox, oy) for rid, (ox, oy) in origins.items()}
        sizes = {rid: s * scale for rid, s in sizes.items()}
        radii = {rid: r * scale for rid, r in radii.items()}

    # Fit canvas tightly around the scaled board + chrome.
    if layout:
        xs = [xy[0] for xy in layout.values()]
        ys = [xy[1] for xy in layout.values()]
        max_h = max(xy[2] for xy in layout.values())
        content_right = max(xs) + max_h + 24
        content_bottom = max(ys) + max_h + 32
    else:
        content_right, content_bottom = 900, 600
    W = int(max(1180, content_right + 16))
    H = int(max(820, content_bottom + 24))

    total_listed = sum(n["listed"] for n in visible)
    total_road = sum(l["shared"] for l in links)
    date_note = queried or "from tables/"

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="SDRF Catan board">\n'
        "<style>\n"
        "  .bg { fill: #ffffff; }\n"
        "  .panel { fill: #fafafa; stroke: #eceae4; stroke-width: 1; }\n"
        "  .title { fill: #0b0b0b; font-size: 24px; font-weight: 800; letter-spacing: -0.02em; }\n"
        "  .sub, .legend, .stat-l, .foot { fill: #5c5b56; font-size: 12.5px; }\n"
        "  .island { font-size: 14px; font-weight: 700; fill: #1c1b19; }\n"
        "  .stat-v { fill: #0b0b0b; font-size: 26px; font-weight: 800; font-variant-numeric: tabular-nums; }\n"
        "  .token { fill: #0b0b0b; font-size: 14px; font-weight: 800; font-variant-numeric: tabular-nums; }\n"
        "  .token-sm { fill: #0b0b0b; font-size: 10px; font-weight: 700; font-variant-numeric: tabular-nums; }\n"
        "  .road-num { fill: #0b0b0b; font-size: 10px; font-weight: 800; font-variant-numeric: tabular-nums; }\n"
        "  .hex-label { fill: #ffffff; font-size: 12px; font-weight: 800; "
        "paint-order: stroke fill; stroke: rgba(0,0,0,0.55); stroke-width: 3.2px; stroke-linejoin: round; }\n"
        "  .hex-label-sm { fill: #ffffff; font-size: 12.5px; font-weight: 800; letter-spacing: 0.04em; "
        "paint-order: stroke fill; stroke: rgba(0,0,0,0.55); stroke-width: 3.2px; stroke-linejoin: round; }\n"
        "  .road-bed { stroke: #ffffff; stroke-linecap: round; }\n"
        "  .road { stroke: #b87333; stroke-linecap: round; }\n"
        "  .road-pip { fill: #ffffff; stroke: #b87333; stroke-width: 2; }\n"
        "  .token-bg { fill: #ffffff; stroke: #44403a; stroke-width: 1.35; }\n"
        "  .hex-tile { fill-opacity: 1; stroke: #ffffff; stroke-width: 2.6; stroke-linejoin: round; paint-order: stroke fill; }\n"
        "  .todo-arc { fill: #ddd6cc; fill-opacity: 0.52; }\n"
        "  .pip { fill: #0b0b0b; }\n"
        "  .r-nordic { fill: #5fad78; } .r-me { fill: #f08c42; } .r-sa { fill: #e8b84a; }\n"
        "  .r-sea { fill: #4db892; } .r-ca { fill: #d9a04a; } .r-oc { fill: #55b8a4; } .r-af { fill: #e07a4a; }\n"
        "  .r-ea { fill: #e09060; } .r-sam { fill: #8fc24a; } .r-cam { fill: #d4a84a; }\n"
        "  .r-car { fill: #4aa8a0; } .r-nam { fill: #7aaf55; } .r-eu { fill: #f09448; } .r-ru { fill: #c4a35a; }\n"
        "  .rule { stroke: #e8e7e2; stroke-width: 1; }\n"
        '  text { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }\n'
        "  @media (prefers-color-scheme: dark) {\n"
        "    .bg { fill: #1a1a19; } .panel { fill: #242422; }\n"
        "    .title, .stat-v, .token, .token-sm, .hex-label, .hex-label-sm, .road-num, .pip { fill: #ffffff; }\n"
        "    .sub, .legend, .island, .stat-l, .foot { fill: #c3c2b7; }\n"
        "    .island { fill: #f5f4ef; }\n"
        "    .road-bed { stroke: #1a1a19; } .road { stroke: #d4a574; }\n"
        "    .road-pip { fill: #1a1a19; stroke: #d4a574; }\n"
        "    .token-bg { fill: #2a2a28; stroke: #d8d6ce; }\n"
        "    .hex-tile { stroke: #1a1a19; }\n"
        "    .hex-label, .hex-label-sm { fill: #ffffff; stroke: rgba(0,0,0,0.75); }\n"
        "    .todo-arc { fill: #8a8983; fill-opacity: 0.45; }\n"
        "    .rule { stroke: #3a3a37; }\n"
        "    .r-nordic { fill: #6fbd88; } .r-me { fill: #f59c55; } .r-sa { fill: #edc45a; }\n"
        "    .r-sea { fill: #5fc4a0; } .r-ca { fill: #e0ae58; } .r-oc { fill: #62c4b0; } .r-af { fill: #e88a58; }\n"
        "    .r-ea { fill: #e8a070; } .r-sam { fill: #9ece58; } .r-cam { fill: #deb858; }\n"
        "    .r-car { fill: #58b8b0; } .r-nam { fill: #8abe65; } .r-eu { fill: #f5a458; } .r-ru { fill: #d4b56a; }\n"
        "  }\n"
        "</style>\n"
        f'<rect class="bg" width="{W}" height="{H}" rx="8"/>\n'
    ]

    parts.append('<text class="title" x="24" y="36">SDRF Catan board</text>\n')
    parts.append(
        '<text class="sub" x="24" y="54">World map of the same regions as status/plots/world.svg · '
        f"hex = country listed PXDs · seats follow strongest roads · grey pizza = To do · {date_note}</text>\n"
    )

    # Wrapping region legend (two rows max).
    legend_items = [(rid, label) for rid, label in REGIONS if rid in by_region]
    legend_items.append(("__todo__", "To do"))
    legend_items.append(("__road__", "road"))
    lx, ly = 24.0, 72.0
    row_limit = W - 40
    for rid, label in legend_items:
        width = 14 + len(label) * 6.3 + 12
        if lx + width > row_limit and lx > 24:
            lx = 24.0
            ly += 18
        if rid == "__road__":
            parts.append(
                f'<line class="road" x1="{lx:.1f}" y1="{ly - 1:.1f}" '
                f'x2="{lx + 18:.1f}" y2="{ly - 1:.1f}" stroke-width="5"/>\n'
            )
            parts.append(f'<text class="legend" x="{lx + 24:.1f}" y="{ly:.1f}">road</text>\n')
            lx += width
            continue
        if rid == "__todo__":
            parts.append(
                f'<path class="todo-arc" d="M {lx + 5:.1f},{ly - 4:.1f} '
                f"L {lx + 5:.1f},{ly - 11:.1f} "
                f'A 7,7 0 0,1 {lx + 11:.1f},{ly - 4:.1f} Z"/>\n'
            )
            parts.append(f'<text class="legend" x="{lx + 16:.1f}" y="{ly:.1f}">To do</text>\n')
            lx += width
            continue
        parts.append(
            f'<polygon class="{REGION_CLASS[rid]} hex-tile" points="'
            f"{lx + 5:.1f},{ly - 9:.1f} {lx + 10:.1f},{ly - 6:.1f} "
            f"{lx + 10:.1f},{ly - 2:.1f} {lx + 5:.1f},{ly + 1:.1f} "
            f'{lx:.1f},{ly - 2:.1f} {lx:.1f},{ly - 6:.1f}"/>\n'
        )
        parts.append(f'<text class="legend" x="{lx + 14:.1f}" y="{ly:.1f}">{label}</text>\n')
        lx += width
    rule_y = ly + 14
    parts.append(f'<line class="rule" x1="24" y1="{rule_y:.1f}" x2="{W - 24}" y2="{rule_y:.1f}"/>\n')

    panel_top = rule_y + 16
    parts.append(f'<rect class="panel" x="24" y="{panel_top:.1f}" width="160" height="150" rx="6"/>\n')
    parts.append(f'<text class="stat-v" x="38" y="{panel_top + 35:.1f}">{len(visible)}</text>\n')
    parts.append(f'<text class="stat-l" x="38" y="{panel_top + 52:.1f}">countries</text>\n')
    parts.append(f'<text class="stat-v" x="38" y="{panel_top + 86:.1f}">{total_listed}</text>\n')
    parts.append(f'<text class="stat-l" x="38" y="{panel_top + 103:.1f}">listed PXDs</text>\n')
    parts.append(f'<text class="stat-v" x="38" y="{panel_top + 137:.1f}">{total_road}</text>\n')
    parts.append(f'<text class="stat-l" x="38" y="{panel_top + 154:.1f}">road weight</text>\n')

    roads_top = panel_top + 166
    parts.append(f'<rect class="panel" x="24" y="{roads_top:.1f}" width="160" height="130" rx="6"/>\n')
    parts.append(
        f'<text class="legend" x="38" y="{roads_top + 22:.1f}" font-weight="600">Strongest roads</text>\n'
    )
    yy = roads_top + 44
    for l in links[:4]:
        a = SHORT.get(l["a"], l["a"])
        b = SHORT.get(l["b"], l["b"])
        parts.append(f'<text class="legend" x="38" y="{yy:.1f}">{a}–{b}</text>\n')
        parts.append(
            f'<text class="token-sm" x="170" y="{yy:.1f}" text-anchor="end">{l["shared"]}</text>\n'
        )
        yy += 20

    for rid, label in REGIONS:
        if rid not in origins:
            continue
        members = by_region[rid]
        top_y = min(layout[n["id"]][1] - layout[n["id"]][2] for n in members)
        ox, _ = origins[rid]
        region_listed = sum(n["listed"] for n in members)
        parts.append(
            f'<text class="island" x="{ox:.1f}" y="{top_y - 10:.1f}" '
            f'text-anchor="middle">{label} · {region_listed}</text>\n'
        )

    # Hex tiles (flat region colour) + grey To-do pizza, then roads on top.
    parts.append("<defs>\n")
    for n in visible:
        cx, cy, hs = layout[n["id"]]
        clip_id = f"clip-{n['id']}"
        parts.append(
            f'<clipPath id="{clip_id}"><polygon points="{_hex_points(cx, cy, hs)}"/></clipPath>\n'
        )
    parts.append("</defs>\n")

    for n in sorted(visible, key=lambda x: x["listed"]):
        cx, cy, hs = layout[n["id"]]
        cls = REGION_CLASS[n["region"]]
        label = SHORT.get(n["id"], n["name"])
        pts = _hex_points(cx, cy, hs)
        parts.append(f'<polygon class="{cls} hex-tile" points="{pts}"/>\n')
        listed = max(n["listed"], 1)
        todo_frac = min(1.0, n["todo"] / listed) if n["listed"] else 0.0
        pie = _pie_slice_path(cx, cy, hs, todo_frac)
        if pie:
            parts.append(
                f'<path class="todo-arc" clip-path="url(#clip-{n["id"]})" d="{pie}">'
                f'<title>{label}: {n["todo"]} To do / {n["listed"]} listed '
                f'({100 * todo_frac:.0f}%)</title></path>\n'
            )
        tr = max(12.0, hs * 0.28)
        parts.append(
            f'<circle class="token-bg" cx="{cx:.2f}" cy="{cy - hs * 0.14:.2f}" r="{tr:.2f}"/>\n'
        )
        parts.append(
            f'<text class="token" x="{cx:.2f}" y="{cy - hs * 0.14 + tr * 0.35:.2f}" text-anchor="middle">'
            f'{n["listed"]}</text>\n'
        )
        parts.append(
            f'<text class="hex-label-sm" x="{cx:.2f}" y="{cy + hs * 0.52:.2f}" text-anchor="middle">'
            f"{label}</text>\n"
        )

    used: list[tuple[float, float]] = []
    region_max: dict[str, int] = defaultdict(int)
    for l in links:
        region_max[l.get("region") or ""] = max(region_max[l.get("region") or ""], l["shared"])
    for l in links:
        if l["a"] not in layout or l["b"] not in layout:
            continue
        ax, ay, ha = layout[l["a"]]
        bx, by, hb = layout[l["b"]]
        road_hex = (ha + hb) / 2.0
        x1, y1, x2, y2, px, py = _road_endpoints(ax, ay, bx, by, road_hex)
        local_max = max(region_max.get(l.get("region") or "", 1), 1)
        t = l["shared"] / local_max
        sw = 4.0 + 12 * t
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        for umx, umy in used:
            if math.hypot(mx - umx, my - umy) < 16:
                mx += px * 14
                my += py * 14
                break
        used.append((mx, my))
        parts.append(
            f'<line class="road-bed" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke-width="{sw + 3.5:.1f}"/>\n'
        )
        parts.append(
            f'<line class="road" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke-width="{sw:.1f}"/>\n'
        )
        pip_r = 7.0 if road_hex < 30 else 8.5
        parts.append(f'<circle class="road-pip" cx="{mx:.2f}" cy="{my:.2f}" r="{pip_r}"/>\n')
        parts.append(
            f'<text class="road-num" x="{mx:.2f}" y="{my + 3.2:.2f}" text-anchor="middle">'
            f'{l["shared"]}</text>\n'
        )

    parts.append(
        f'<text class="foot" x="24" y="{H - 16}">Same regions as world.svg · '
        "hex colour = region · grey pizza = To do / listed · "
        "roads = within-region co-authorship (overlap bridges where authorship is thin). "
        "Interactive: status/canvases/ProteomicsCatanBoard.canvas.tsx</text>\n"
    )
    parts.append("</svg>\n")
    return "".join(parts)


def write_catan_plot(queried: str | None = None) -> Path:
    """Rebuild status/plots/proteomics_catan.svg from tables/."""
    nodes = _nodes()
    links = _region_roads(nodes)
    # pride_hits_queried lives on countries.tsv header row field if present
    if queried is None:
        countries = _read_countries()
        queried = next((c.get("pride_hits_queried") for c in countries if c.get("pride_hits_queried")), None)
    PLOT_PATH.parent.mkdir(parents=True, exist_ok=True)
    PLOT_PATH.write_text(catan_svg(nodes, links, queried=queried))
    return PLOT_PATH


def main() -> None:
    path = write_catan_plot()
    print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
