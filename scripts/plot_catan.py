#!/usr/bin/env python3
"""Country proteomics Catan board -> status/plots/proteomics_catan.svg.

Reads only the campaign tables (stdlib):

  tables/countries.tsv
  tables/<country>.tsv          listed / annotated / in_corpus / …
  tables/authorship_people.tsv  person -> campaign country group
  tables/authorship_edges.tsv   co-authorship weights

Hex number = listed PXDs (country footprint). Roads = Nordic co-authorship
(shared-dataset sum between people whose `group` is a campaign country).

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

SHORT = {
    "sweden": "Sweden",
    "denmark": "Denmark",
    "norway": "Norway",
    "finland": "Finland",
    "iceland": "Iceland",
    "singapore": "Singapore",
    "thailand": "Thailand",
    "malaysia": "Malaysia",
    "vietnam": "Vietnam",
    "philippines": "PH",
    "india": "India",
    "pakistan": "Pakistan",
    "nepal": "Nepal",
    "sri_lanka": "Sri Lanka",
    "israel": "Israel",
    "turkey": "Turkey",
    "saudi_arabia": "Saudi",
    "egypt": "Egypt",
    "iran": "Iran",
    "uae": "UAE",
    "qatar": "Qatar",
    "lebanon": "Lebanon",
    "cyprus": "Cyprus",
    "kuwait": "Kuwait",
    "jordan": "Jordan",
    "kazakhstan": "Kazakhstan",
    "australia": "Australia",
    "new_zealand": "NZ",
    "south_africa": "S. Africa",
    "kenya": "Kenya",
    "nigeria": "Nigeria",
    "ghana": "Ghana",
    "tunisia": "Tunisia",
    "uganda": "Uganda",
    "china": "China",
    "japan": "Japan",
    "south_korea": "S. Korea",
    "taiwan": "Taiwan",
    "hong_kong": "HK",
    "macau": "Macau",
    "mongolia": "Mongolia",
    "brazil": "Brazil",
    "argentina": "Argentina",
    "chile": "Chile",
    "colombia": "Colombia",
    "peru": "Peru",
    "uruguay": "Uruguay",
    "venezuela": "Venezuela",
    "ecuador": "Ecuador",
    "paraguay": "Paraguay",
    "bolivia": "Bolivia",
    "costa_rica": "Costa Rica",
    "panama": "Panama",
    "belize": "Belize",
    "nicaragua": "Nicaragua",
    "guatemala": "Guatemala",
    "el_salvador": "El Salvador",
    "honduras": "Honduras",
    "usa": "USA",
    "canada": "Canada",
    "mexico": "Mexico",
    "greenland": "Greenland",
    "germany": "Germany",
    "united_kingdom": "UK",
    "switzerland": "Switzerland",
    "france": "France",
    "netherlands": "Netherlands",
    "spain": "Spain",
    "italy": "Italy",
    "austria": "Austria",
    "belgium": "Belgium",
    "ireland": "Ireland",
    "czechia": "Czechia",
    "poland": "Poland",
    "portugal": "Portugal",
    "russia": "Russia",
    "greece": "Greece",
    "hungary": "Hungary",
    "romania": "Romania",
}

REGIONS = [
    ("nordic", "Nordic"),
    ("middle_east", "Middle East"),
    ("south_asia", "South Asia"),
    ("sea", "SEA"),
    ("central_asia", "Central Asia"),
    ("oceania", "Oceania"),
    ("africa", "Africa"),
    ("east_asia", "East Asia"),
    ("south_america", "South America"),
    ("central_america", "Central America"),
    ("north_america", "North America"),
    ("europe", "Europe"),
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
    "north_america": "r-nam",
    "europe": "r-eu",
}

HEX_N = 44
HEX_S = 30
NORDIC_AXIAL = {
    "denmark": (0, 0),
    "sweden": (1, 0),
    "norway": (0, -1),
    "finland": (1, -1),
    "iceland": (-1, 0),
}
ISLAND = {
    "nordic": (280, 320),
    "middle_east": (620, 280),
    "south_asia": (860, 200),
    "sea": (860, 430),
    "oceania": (560, 490),
    "central_asia": (620, 100),
    "africa": (200, 520),
    "east_asia": (420, 100),
    "south_america": (400, 560),
    "central_america": (280, 560),
    "north_america": (120, 200),
    "europe": (450, 300),
}


def _read_countries() -> list[dict]:
    rows = list(csv.DictReader((TABLE_DIR / "countries.tsv").open(), delimiter="\t"))
    return [r for r in rows if r.get("region") != "affinity"]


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
                "covered": m["annotated"] + m["in_corpus"],
            }
        )
    return nodes


def _nordic_roads(valid: set[str]) -> list[dict]:
    people_path = TABLE_DIR / "authorship_people.tsv"
    edges_path = TABLE_DIR / "authorship_edges.tsv"
    if not people_path.exists() or not edges_path.exists():
        return []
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
    return [{"a": a, "b": b, "shared": w} for (a, b), w in sorted(pair.items(), key=lambda x: -x[1])]


def _axial_to_pixel(q: float, r: float, size: float) -> tuple[float, float]:
    return (size * 1.5 * q, size * (math.sqrt(3) / 2 * q + math.sqrt(3) * r))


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


def _hex_points(cx: float, cy: float, size: float) -> str:
    return " ".join(
        f"{cx + size * math.cos(math.radians(60 * i - 30)):.2f},"
        f"{cy + size * math.sin(math.radians(60 * i - 30)):.2f}"
        for i in range(6)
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
    layout: dict[str, tuple[float, float, float]] = {}
    for rid, _ in REGIONS:
        origin = ISLAND[rid]
        members = sorted(
            [n for n in visible if n["region"] == rid],
            key=lambda n: (-n["listed"], -n["covered"]),
        )
        if not members:
            continue
        size = float(HEX_N if rid == "nordic" else HEX_S)
        if rid == "nordic":
            for n in members:
                q, r = NORDIC_AXIAL.get(n["id"], (0, 0))
                px, py = _axial_to_pixel(q, r, size)
                layout[n["id"]] = (origin[0] + px, origin[1] + py, size)
        else:
            for n, (q, r) in zip(members, _spiral_cells(len(members))):
                px, py = _axial_to_pixel(q, r, size)
                layout[n["id"]] = (origin[0] + px, origin[1] + py, size)

    max_listed = max((n["listed"] for n in visible), default=1) or 1
    max_shared = links[0]["shared"] if links else 1
    total_listed = sum(n["listed"] for n in visible)
    total_road = sum(l["shared"] for l in links)
    date_note = queried or "from tables/"

    W, H = 1020, 720
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="Proteomics Catan board">\n'
        "<style>\n"
        "  .bg { fill: #fcfcfb; }\n"
        "  .panel { fill: #f4f3ef; }\n"
        "  .title { fill: #0b0b0b; font-size: 18px; font-weight: 600; }\n"
        "  .sub, .legend, .island, .stat-l, .foot { fill: #52514e; font-size: 11.5px; }\n"
        "  .stat-v { fill: #0b0b0b; font-size: 22px; font-weight: 600; font-variant-numeric: tabular-nums; }\n"
        "  .token { fill: #0b0b0b; font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; }\n"
        "  .token-sm { fill: #0b0b0b; font-size: 9px; font-weight: 600; font-variant-numeric: tabular-nums; }\n"
        "  .road-num { fill: #0b0b0b; font-size: 9px; font-weight: 600; font-variant-numeric: tabular-nums; }\n"
        "  .hex-label { fill: #0b0b0b; font-size: 10px; font-weight: 600; }\n"
        "  .hex-label-sm { fill: #0b0b0b; font-size: 8px; font-weight: 600; }\n"
        "  .road-bed { stroke: #fcfcfb; stroke-linecap: round; }\n"
        "  .road { stroke: #8b5a2b; stroke-linecap: round; }\n"
        "  .road-pip { fill: #fcfcfb; stroke: #8b5a2b; stroke-width: 1.5; }\n"
        "  .token-bg { fill: #fcfcfb; stroke: #bdbbb3; stroke-width: 1.1; }\n"
        "  .hex-stroke { stroke: #0b0b0b; stroke-width: 1.3; stroke-opacity: 0.26; }\n"
        "  .pip { fill: #0b0b0b; }\n"
        "  .r-nordic { fill: #2a78d6; } .r-me { fill: #d95926; } .r-sa { fill: #c98500; }\n"
        "  .r-sea { fill: #199e70; } .r-ca { fill: #6b4ea3; } .r-oc { fill: #0f7f8c; } .r-af { fill: #e11d48; }\n"
        "  .r-ea { fill: #db2777; } .r-sam { fill: #65a30d; } .r-cam { fill: #0891b2; }\n"
        "  .r-nam { fill: #4f46e5; } .r-eu { fill: #b45309; }\n"
        "  .rule { stroke: #e8e7e2; stroke-width: 1; }\n"
        '  text { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }\n'
        "  @media (prefers-color-scheme: dark) {\n"
        "    .bg { fill: #1a1a19; } .panel { fill: #242422; }\n"
        "    .title, .stat-v, .token, .token-sm, .hex-label, .hex-label-sm, .road-num, .pip { fill: #ffffff; }\n"
        "    .sub, .legend, .island, .stat-l, .foot { fill: #c3c2b7; }\n"
        "    .road-bed { stroke: #1a1a19; } .road { stroke: #c48a4a; }\n"
        "    .road-pip { fill: #1a1a19; stroke: #c48a4a; }\n"
        "    .token-bg { fill: #2a2a28; stroke: #5a5954; }\n"
        "    .hex-stroke { stroke: #ffffff; stroke-opacity: 0.26; } .rule { stroke: #3a3a37; }\n"
        "    .r-nordic { fill: #3987e5; } .r-me { fill: #d95926; } .r-sa { fill: #c98500; }\n"
        "    .r-sea { fill: #199e70; } .r-ca { fill: #7d5fb5; } .r-oc { fill: #2eb8c7; } .r-af { fill: #fb7185; }\n"
        "    .r-ea { fill: #f472b6; } .r-sam { fill: #a3e635; } .r-cam { fill: #22d3ee; }\n"
        "    .r-nam { fill: #818cf8; } .r-eu { fill: #d97706; }\n"
        "  }\n"
        "</style>\n"
        f'<rect class="bg" width="{W}" height="{H}" rx="8"/>\n'
    ]

    parts.append('<text class="title" x="24" y="36">Proteomics Catan board</text>\n')
    parts.append(
        '<text class="sub" x="24" y="54">Hex number = listed PXDs (country proteomics footprint) · '
        f"Nordic co-authorship roads · {date_note}</text>\n"
    )
    lx = 24.0
    for rid, label in REGIONS:
        if not any(n["region"] == rid for n in visible):
            continue
        parts.append(
            f'<polygon class="{REGION_CLASS[rid]}" points="{lx+5:.1f},68 {lx+10:.1f},71 '
            f'{lx+10:.1f},75 {lx+5:.1f},78 {lx:.1f},75 {lx:.1f},71" opacity="0.9"/>\n'
        )
        parts.append(f'<text class="legend" x="{lx+14:.1f}" y="77">{label}</text>\n')
        lx += 14 + len(label) * 6.3 + 10
    parts.append(f'<line class="road" x1="{lx:.1f}" y1="73" x2="{lx+20:.1f}" y2="73" stroke-width="5"/>\n')
    parts.append(f'<text class="legend" x="{lx+26:.1f}" y="77">road</text>\n')
    parts.append(f'<line class="rule" x1="24" y1="92" x2="{W-24}" y2="92"/>\n')

    parts.append('<rect class="panel" x="24" y="110" width="160" height="150" rx="6"/>\n')
    parts.append(f'<text class="stat-v" x="38" y="145">{len(visible)}</text>\n')
    parts.append('<text class="stat-l" x="38" y="162">countries</text>\n')
    parts.append(f'<text class="stat-v" x="38" y="196">{total_listed}</text>\n')
    parts.append('<text class="stat-l" x="38" y="213">listed PXDs</text>\n')
    parts.append(f'<text class="stat-v" x="38" y="247">{total_road}</text>\n')
    parts.append('<text class="stat-l" x="38" y="264">road weight</text>\n')

    parts.append('<rect class="panel" x="24" y="276" width="160" height="130" rx="6"/>\n')
    parts.append('<text class="legend" x="38" y="298" font-weight="600">Strongest roads</text>\n')
    yy = 320
    for l in links[:4]:
        a = SHORT.get(l["a"], l["a"])
        b = SHORT.get(l["b"], l["b"])
        parts.append(f'<text class="legend" x="38" y="{yy}">{a}–{b}</text>\n')
        parts.append(f'<text class="token-sm" x="170" y="{yy}" text-anchor="end">{l["shared"]}</text>\n')
        yy += 20

    for rid, label in REGIONS:
        if not any(n["region"] == rid for n in visible):
            continue
        ox, oy = ISLAND[rid]
        size = HEX_N if rid == "nordic" else HEX_S
        parts.append(
            f'<text class="island" x="{ox:.1f}" y="{oy - size * 1.9:.1f}" text-anchor="middle">{label}</text>\n'
        )

    used: list[tuple[float, float]] = []
    for l in links:
        if l["a"] not in layout or l["b"] not in layout:
            continue
        ax, ay, _ = layout[l["a"]]
        bx, by, _ = layout[l["b"]]
        x1, y1, x2, y2, px, py = _road_endpoints(ax, ay, bx, by, HEX_N)
        t = l["shared"] / max_shared
        sw = 5.5 + 13 * t
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        for umx, umy in used:
            if math.hypot(mx - umx, my - umy) < 20:
                mx += px * 15
                my += py * 15
                break
        used.append((mx, my))
        parts.append(
            f'<line class="road-bed" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke-width="{sw + 4:.1f}"/>\n'
        )
        parts.append(
            f'<line class="road" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke-width="{sw:.1f}"/>\n'
        )
        parts.append(f'<circle class="road-pip" cx="{mx:.2f}" cy="{my:.2f}" r="8.5"/>\n')
        parts.append(
            f'<text class="road-num" x="{mx:.2f}" y="{my + 3.2:.2f}" text-anchor="middle">'
            f'{l["shared"]}</text>\n'
        )

    for n in sorted(visible, key=lambda x: x["listed"]):
        cx, cy, hs = layout[n["id"]]
        opacity = 0.36 + 0.54 * (math.log1p(n["listed"]) / math.log1p(max_listed))
        cls = REGION_CLASS[n["region"]]
        label = SHORT.get(n["id"], n["name"])
        big = hs >= 40
        parts.append(
            f'<polygon class="{cls} hex-stroke" points="{_hex_points(cx, cy, hs - 1.3)}" '
            f'fill-opacity="{opacity:.3f}"/>\n'
        )
        tr = 13 if big else 9.5
        parts.append(
            f'<circle class="token-bg" cx="{cx:.2f}" cy="{cy - hs * 0.06:.2f}" r="{tr}"/>\n'
        )
        tcls = "token" if big else "token-sm"
        parts.append(
            f'<text class="{tcls}" x="{cx:.2f}" y="{cy - hs * 0.06 + 4:.2f}" text-anchor="middle">'
            f'{n["listed"]}</text>\n'
        )
        if big and n["listed"] >= 50:
            pips = max(1, min(5, int(round(math.log1p(n["listed"]) / math.log1p(max_listed) * 5))))
            pip_y = cy - hs * 0.06 + tr + 5.5
            span = (pips - 1) * 3.4
            for i in range(pips):
                parts.append(
                    f'<circle class="pip" cx="{cx - span / 2 + i * 3.4:.2f}" cy="{pip_y:.2f}" r="1.2"/>\n'
                )
        lcls = "hex-label" if big else "hex-label-sm"
        parts.append(
            f'<text class="{lcls}" x="{cx:.2f}" y="{cy + hs * 0.58:.2f}" text-anchor="middle">'
            f"{label}</text>\n"
        )

    parts.append(
        f'<text class="foot" x="24" y="{H - 16}">Hex = listed PXDs from country tables. '
        "Roads = Nordic co-authorship. Interactive: "
        "status/canvases/ProteomicsCatanBoard.canvas.tsx</text>\n"
    )
    parts.append("</svg>\n")
    return "".join(parts)


def write_catan_plot(queried: str | None = None) -> Path:
    """Rebuild status/plots/proteomics_catan.svg from tables/."""
    nodes = _nodes()
    valid = {n["id"] for n in nodes}
    links = _nordic_roads(valid)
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
