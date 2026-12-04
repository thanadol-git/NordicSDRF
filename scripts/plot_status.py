#!/usr/bin/env python3
"""Status tables -> stacked bar charts (per city and overview).

Two steps, both defined here so the table format lives in one place:

  1. tables/  — update_status.py writes plain TSV:
       tables/countries.tsv   country, name, status, pride_hits_queried (one row per country)
       tables/<country>.tsv   city, pride_hits, listed, then one column per CATEGORY
                              (one row per city; category cells are empty when the
                              city has no curated manifest yet)
     Every PXD in a city's manifest is counted in exactly one category, so the
     categories add up to `listed`.
  2. plots    — this script reads only those TSVs and writes:
       status/plots/<country>.svg    horizontal stacked bar per city
       status/plots/world.svg        horizontal stacked bar per campaign region
       status/plots/overview.svg     horizontal stacked bar per Nordic country
       status/plots/sea.svg          horizontal stacked bar per SEA country
       status/plots/south_asia.svg   horizontal stacked bar per South Asia country
       status/plots/middle_east.svg  horizontal stacked bar per Middle East country
       status/plots/central_asia.svg horizontal stacked bar per Central Asia country
       status/plots/oceania.svg      horizontal stacked bar per Australia/Oceania country
       status/plots/africa.svg       horizontal stacked bar per African country
       status/plots/east_asia.svg    horizontal stacked bar per East Asian country
       status/plots/south_america.svg horizontal stacked bar per South American country
       status/plots/central_america.svg horizontal stacked bar per Central American country
       status/plots/caribbean.svg horizontal stacked bar per Caribbean country
       status/plots/north_america.svg horizontal stacked bar per North American country
       status/plots/europe.svg       horizontal stacked bar per European country
       status/plots/russia_region.svg horizontal stacked bar for Russia (own region)
       status/plots/unmapped.svg     catalog leftovers (no/unknown country)
       status/plots/proteomics_catan.svg  Catan board (via plot_catan.py)
     Stdlib only.

    python scripts/plot_status.py                    # redraw region overviews + country charts
    python scripts/plot_status.py --country sweden   # one country chart (+ always region overviews)

update_status.py rewrites the tables and redraws the plots every run, so a hand
edit to a TSV only lasts until the next run. Run this by hand after editing a
TSV, or after changing CATEGORIES / colours / layout below.
"""
from __future__ import annotations

import argparse
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLE_DIR = ROOT / "tables"
PLOT_DIR = ROOT / "status" / "plots"

# (table column, legend label, light colour, dark colour) — left to right in the
# bar. update_status.py assigns each manifest PXD to the first matching category
# in this order. *Blocked* is only local blockers that are not already in
# bigbio `sandbox/` or `datasets/` — i.e. never published upstream as a draft.
CATEGORIES = [
    ("annotated", "Local SDRF", "#2a78d6", "#3987e5"),
    ("sandbox", "Sandbox", "#6b4ea3", "#7d5fb5"),
    ("blocked", "Blocked", "#d95926", "#d95926"),
    ("in_corpus", "In corpus", "#199e70", "#199e70"),
    ("screened", "Screened", "#c98500", "#c98500"),
    ("todo", "To do", "#8a8983", "#6b6a65"),
]
UNCURATED_LABEL = "country-confirmed PRIDE hits, not curated yet"

# Layout, in px (horizontal per-city charts).
WIDTH = 860
NAME_W = 110          # minimum row-name gutter left of the bars; widens for long names
TOTAL_W = 90          # room right of the longest bar for its total
BAR_H = 20
ROW_GAP = 10
HEADER_H = 48         # country title + subtitle
LEGEND_H = 26
MIN_BLOCK_PX = 8      # per digit + 10: small blocks are widened so their number fits

STYLE = """
  .bg { fill: #fcfcfb; }
  .title { fill: #0b0b0b; font-size: 17px; font-weight: 600; }
  .city { fill: #0b0b0b; font-size: 13px; font-weight: 600; }
  .sub, .legend, .total, .axis { fill: #52514e; font-size: 11.5px; }
  .seg { font-size: 11.5px; font-weight: 600; fill: #ffffff; font-variant-numeric: tabular-nums; }
  .uncurated { fill: none; stroke: #8a8983; stroke-width: 1.5; stroke-dasharray: 4 3; }
  .grid { stroke: #e8e7e2; stroke-width: 1; }
  text { font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }
""" + "".join(f"  .c-{k} {{ fill: {light}; }}\n" for k, _, light, _ in CATEGORIES) + """
  @media (prefers-color-scheme: dark) {
    .bg { fill: #1a1a19; }
    .title, .city { fill: #ffffff; }
    .sub, .legend, .total, .axis { fill: #c3c2b7; }
    .uncurated { stroke: #8f8e86; }
    .grid { stroke: #3a3a37; }
""" + "".join(f"    .c-{k} {{ fill: {dark}; }}\n" for k, _, _, dark in CATEGORIES) + "  }\n"


def human_status(status: str | None) -> str:
    return (status or "not_started").replace("_", " ")


def country_region(cdata: dict | None = None, row: dict | None = None) -> str:
    """Campaign region: nordic | sea | south_asia | middle_east | central_asia | oceania | africa | east_asia | south_america | central_america | caribbean | north_america | europe | russia | unmapped | affinity (default nordic)."""
    if cdata and cdata.get("region"):
        return cdata["region"]
    if row and row.get("region"):
        return row["region"]
    return "nordic"


# Display order for the world overview (region key, bar label).
WORLD_REGIONS = (
    ("nordic", "Nordic"),
    ("europe", "Europe"),
    ("north_america", "North America"),
    ("east_asia", "East Asia"),
    ("middle_east", "Middle East"),
    ("south_asia", "South Asia"),
    ("sea", "Southeast Asia"),
    ("oceania", "Australia & Oceania"),
    ("south_america", "South America"),
    ("central_america", "Central America"),
    ("caribbean", "Caribbean"),
    ("africa", "Africa"),
    ("central_asia", "Central Asia"),
    ("russia", "Russia"),
    ("unmapped", "Unmapped"),
    ("affinity", "Affinity PAD"),
)


# --------------------------------------------------------------------------- tables
def write_tables(cfg: dict, breakdowns: dict[tuple[str, str], dict[str, int] | None]) -> list[Path]:
    """config.yml + per-city category counts -> tables/countries.tsv + tables/<country>.tsv.

    `breakdowns[(country, slug)]` is {category: count} for a scoped city, None otherwise.
    """
    TABLE_DIR.mkdir(exist_ok=True)
    written = [TABLE_DIR / "countries.tsv"]
    with written[0].open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["country", "name", "region", "status", "pride_hits_queried"])
        for country, cdata in cfg["countries"].items():
            w.writerow([country, cdata.get("name") or country.title(),
                        country_region(cdata=cdata),
                        cdata.get("status") or "not_started",
                        cfg.get("pride_hits_queried", "")])
    for country, cdata in cfg["countries"].items():
        path = TABLE_DIR / f"{country}.tsv"
        with path.open("w", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", lineterminator="\n")
            w.writerow(["city", "pride_hits", "listed", *(k for k, *_ in CATEGORIES)])
            for slug, city in (cdata.get("cities") or {}).items():
                cats = breakdowns.get((country, slug))
                w.writerow([city.get("name", slug), int(city.get("pride_hits") or 0),
                            sum(cats.values()) if cats else "",
                            *((cats[k] if cats else "") for k, *_ in CATEGORIES)])
        written.append(path)
    return written


def read_tables(countries: list[str] | None = None) -> list[tuple[dict, list[dict]]]:
    """[(country row from countries.tsv, [city rows from <country>.tsv]), ...] in file order."""
    index = TABLE_DIR / "countries.tsv"
    if not index.exists():
        raise SystemExit(f"{index.relative_to(ROOT)} not found — run scripts/update_status.py --no-pride first")
    with index.open(newline="") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t") if not countries or r["country"] in countries]
    out = []
    for row in rows:
        with (TABLE_DIR / f"{row['country']}.tsv").open(newline="") as fh:
            out.append((row, list(csv.DictReader(fh, delimiter="\t"))))
    return out


def rows_for_region(rows: list[tuple[dict, list[dict]]], region: str) -> list[tuple[dict, list[dict]]]:
    return [(c, cities) for c, cities in rows if country_region(row=c) == region]


def cell(row: dict, key: str) -> int | None:
    raw = (row.get(key) or "").strip()
    return int(raw) if raw else None


# --------------------------------------------------------------------------- plots
def bar_total(city: dict) -> tuple[int, bool]:
    """(bar length in PXDs, curated?) — the manifest if it has PXDs, else confirmed PRIDE hits.

    An empty curated row (all category counts 0, including an empty
    `lists/<country>/<city>.txt`) falls back to the dashed country-confirmed
    PRIDE-hits outline so newly scoped cities still show scale on the charts.
    """
    cats = [cell(city, k) for k, *_ in CATEGORIES]
    if any(v is not None for v in cats):
        total = sum(v or 0 for v in cats)
        if total > 0:
            return total, True
    return cell(city, "pride_hits") or 0, False


def block_widths(counts: list[int], px_per_pxd: float) -> list[float]:
    """Proportional widths, except a non-empty block is never narrower than its number."""
    return [max(n * px_per_pxd, MIN_BLOCK_PX * len(str(n)) + 10) if n else 0 for n in counts]


def row_widths(city: dict, px_per_pxd: float) -> list[float]:
    total, curated = bar_total(city)
    if not curated:
        return [max(total * px_per_pxd, MIN_BLOCK_PX * len(str(total)) + 10) if total else 0]
    return block_widths([cell(city, k) or 0 for k, *_ in CATEGORIES], px_per_pxd)


def todo_colour() -> str:
    return next(light for key, _, light, _ in CATEGORIES if key == "todo")


def remaining_subtitle(
    *,
    listed: int,
    annotated: int,
    sandbox: int,
    blocked: int,
    listed_todo: int,
    uncurated: int,
    queried: str,
) -> str:
    """Lead with how many PXDs still need work, including uncurated PRIDE hits."""
    still = listed_todo + uncurated
    if listed == 0 and uncurated:
        return (f"{uncurated} to do (PRIDE hits, not yet in a city manifest) · "
                f"PRIDE queried {escape(queried)}")
    sub = (f"{still} to do · {listed} listed · {annotated} local SDRFs · "
           f"{sandbox} sandbox · {blocked} blocked (not in sandbox)")
    if uncurated:
        sub += f" · {uncurated} not yet in a city manifest"
    return sub + f" · PRIDE queried {escape(queried)}"


def draw_uncurated_bar(out: list[str], cname: str, x: float, y: float, ty: float,
                       w: float, total: int) -> None:
    """Uncurated PRIDE hits are the work queue — draw them as To do, not an empty outline."""
    fill = todo_colour()
    bw = max(w, 2)
    out.append(
        f'<rect class="c-todo" fill="{fill}" x="{x:.1f}" y="{y}" '
        f'width="{max(bw - 1, 1):.1f}" height="{BAR_H}" rx="2">'
        f'<title>{cname} · To do: {total}</title></rect>'
    )
    if bw >= MIN_BLOCK_PX * len(str(total)) + 10:
        out.append(
            f'<text class="seg" x="{x + (bw - 1) / 2:.1f}" y="{ty}" text-anchor="middle">{total}</text>'
        )
    out.append(f'<text class="total" x="{x + bw + 6:.1f}" y="{ty}">{total} to do</text>')


def legend_items() -> list[tuple[str, str, str]]:
    """(css_or_marker, label, fill_or_uncurated) for CATEGORIES + uncurated marker."""
    items = [(f"c-{k}", label, light) for k, label, light, _ in CATEGORIES]
    items.append(("uncurated", UNCURATED_LABEL, ""))
    return items


def layout_legend(start_y: float = HEADER_H + 4.0) -> tuple[list[str], float]:
    """Wrap legend chips; return (svg snippets, y just below the legend)."""
    out: list[str] = []
    x, y = 12.0, start_y
    for kind, label, fill in legend_items():
        need = 17 + 7 * len(label) + 18
        if x + need > WIDTH - 12:
            x = 12.0
            y += 16
        if kind == "uncurated":
            out.append(
                f'<rect class="uncurated" fill="none" stroke="#8a8983" x="{x}" y="{y + 0.75}" '
                f'width="12" height="10.5" rx="2"/>'
            )
        else:
            out.append(f'<rect class="{kind}" fill="{fill}" x="{x}" y="{y}" width="12" height="12" rx="2"/>')
        out.append(f'<text class="legend" x="{x + 17}" y="{y + 10}">{label}</text>')
        x += need
    return out, y + 16


def country_svg(country: dict, cities: list[dict]) -> str:
    name_w = max(NAME_W, 12 + 8 * max((len(c["city"]) for c in cities), default=0) + 12)
    span = WIDTH - name_w - TOTAL_W - 12
    # Shared scale: shrink px-per-PXD until the widest row (after minimum widths) fits.
    px_per_pxd = span / max(1, max((bar_total(c)[0] for c in cities), default=0))
    for _ in range(20):
        widest = max((sum(row_widths(c, px_per_pxd)) for c in cities), default=0)
        if widest <= span:
            break
        px_per_pxd *= span / widest

    totals = {k: sum(cell(c, k) or 0 for c in cities) for k, *_ in CATEGORIES}
    uncurated = sum(bar_total(c)[0] for c in cities if not bar_total(c)[1])
    name = country.get("name") or country["country"].title()
    queried = country.get("pride_hits_queried") or "unknown date"
    legend_svg, legend_bottom = layout_legend()
    height = int(legend_bottom + len(cities) * (BAR_H + ROW_GAP) + 8)
    sub = remaining_subtitle(
        listed=sum(totals.values()), annotated=totals["annotated"], sandbox=totals["sandbox"],
        blocked=totals["blocked"], listed_todo=totals["todo"], uncurated=uncurated, queried=queried,
    )
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(name)} SDRF progress by city">',
        f"<style>{STYLE}</style>",
        f'<rect class="bg" width="{WIDTH}" height="{height}" rx="6"/>',
        f'<text class="title" x="12" y="22">{escape(name)} — {escape(human_status(country.get("status")))}</text>',
        f'<text class="sub" x="12" y="40">{sub}</text>',
        *legend_svg,
    ]

    for i, city in enumerate(cities):
        y = legend_bottom + i * (BAR_H + ROW_GAP)
        ty = y + BAR_H / 2 + 4
        cname = escape(city["city"])
        out.append(f'<text class="city" x="12" y="{ty}">{cname}</text>')
        total, curated = bar_total(city)
        widths = row_widths(city, px_per_pxd)
        x = name_w
        if not curated:
            draw_uncurated_bar(out, cname, x, y, ty, widths[0] if widths else 0, total)
            continue
        for (key, label, light, _), w in zip(CATEGORIES, widths):
            n = cell(city, key) or 0
            if not n:
                continue
            # 1px surface gap between blocks: draw each block 1px short.
            out.append(f'<rect class="c-{key}" fill="{light}" x="{x:.1f}" y="{y}" width="{max(w - 1, 1):.1f}" height="{BAR_H}" '
                       f'rx="2"><title>{cname} · {label}: {n}</title></rect>')
            out.append(f'<text class="seg" x="{x + (w - 1) / 2:.1f}" y="{ty}" text-anchor="middle">{n}</text>')
            x += w
        out.append(f'<text class="total" x="{x + 6:.1f}" y="{ty}">{total} listed</text>')

    out.append("</svg>")
    return "\n".join(out) + "\n"


def country_category_totals(cities: list[dict]) -> dict[str, int]:
    """Sum CATEGORY columns across cities; uncurated (empty) cities contribute 0."""
    return {k: sum(cell(c, k) or 0 for c in cities) for k, *_ in CATEGORIES}


def overview_from_series(
    series: list[dict],
    *,
    title: str,
    aria_label: str,
    queried: str = "unknown date",
    sort: bool = True,
) -> str:
    """Draw a horizontal stacked-bar overview from synthetic city-like rows."""
    series = [c for c in series if bar_total(c)[0] > 0]
    if sort:
        series.sort(key=lambda c: (-bar_total(c)[0], c["city"]))

    name_w = max(NAME_W, 12 + 8 * max((len(c["city"]) for c in series), default=0) + 12)
    span = WIDTH - name_w - TOTAL_W - 12
    px_per_pxd = span / max(1, max((bar_total(c)[0] for c in series), default=0))
    for _ in range(20):
        widest = max((sum(row_widths(c, px_per_pxd)) for c in series), default=0)
        if widest <= span:
            break
        px_per_pxd *= span / widest

    grand = {k: sum(cell(c, k) or 0 for c in series) for k, *_ in CATEGORIES}
    uncurated = sum(bar_total(c)[0] for c in series if not bar_total(c)[1])
    legend_svg, legend_bottom = layout_legend()
    height = int(legend_bottom + max(len(series), 1) * (BAR_H + ROW_GAP) + 8)
    sub = remaining_subtitle(
        listed=sum(grand.values()), annotated=grand["annotated"], sandbox=grand["sandbox"],
        blocked=grand["blocked"], listed_todo=grand["todo"], uncurated=uncurated, queried=queried,
    )

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(aria_label)}">',
        f"<style>{STYLE}</style>",
        f'<rect class="bg" width="{WIDTH}" height="{height}" rx="6"/>',
        f'<text class="title" x="12" y="22">{escape(title)}</text>',
        f'<text class="sub" x="12" y="40">{sub}</text>',
        *legend_svg,
    ]

    for i, country_row in enumerate(series):
        y = legend_bottom + i * (BAR_H + ROW_GAP)
        ty = y + BAR_H / 2 + 4
        cname = escape(country_row["city"])
        out.append(f'<text class="city" x="12" y="{ty}">{cname}</text>')
        total, curated = bar_total(country_row)
        widths = row_widths(country_row, px_per_pxd)
        x = name_w
        if not curated:
            draw_uncurated_bar(out, cname, x, y, ty, widths[0] if widths else 0, total)
            continue
        for (key, label, light, _), w in zip(CATEGORIES, widths):
            n = cell(country_row, key) or 0
            if not n:
                continue
            out.append(
                f'<rect class="c-{key}" fill="{light}" x="{x:.1f}" y="{y}" '
                f'width="{max(w - 1, 1):.1f}" height="{BAR_H}" rx="2">'
                f'<title>{cname} · {label}: {n}</title></rect>'
            )
            out.append(
                f'<text class="seg" x="{x + (w - 1) / 2:.1f}" y="{ty}" text-anchor="middle">{n}</text>'
            )
            x += w
        out.append(f'<text class="total" x="{x + 6:.1f}" y="{ty}">{total} listed</text>')

    out.append("</svg>")
    return "\n".join(out) + "\n"


def region_overview_svg(
    rows: list[tuple[dict, list[dict]]],
    *,
    region: str,
    title: str,
    aria_label: str,
) -> str:
    """One horizontal stacked bar per country in `region` (same layout as city charts)."""
    series: list[dict] = []
    for country, cities in rows_for_region(rows, region):
        totals = country_category_totals(cities)
        series.append({
            "city": country.get("name") or country["country"].title(),
            "pride_hits": str(sum(cell(c, "pride_hits") or 0 for c in cities)),
            "listed": str(sum(totals.values())),
            **{k: str(totals[k]) for k, *_ in CATEGORIES},
        })
    queried = next((c.get("pride_hits_queried") for c, _ in rows if c.get("pride_hits_queried")), "unknown date")
    return overview_from_series(series, title=title, aria_label=aria_label, queried=queried)


def world_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """One horizontal stacked bar per campaign region (all listed PXDs)."""
    by_region: dict[str, list[dict]] = {key: [] for key, _ in WORLD_REGIONS}
    for country, cities in rows:
        region = country_region(row=country)
        by_region.setdefault(region, []).extend(cities)

    labels = dict(WORLD_REGIONS)
    series: list[dict] = []
    for region, _ in WORLD_REGIONS:
        cities = by_region.get(region) or []
        totals = country_category_totals(cities)
        listed = sum(totals.values())
        if listed <= 0:
            continue
        series.append({
            "city": labels.get(region, region),
            "pride_hits": "0",
            "listed": str(listed),
            **{k: str(totals[k]) for k, *_ in CATEGORIES},
        })
    for region, cities in by_region.items():
        if region in labels:
            continue
        totals = country_category_totals(cities)
        listed = sum(totals.values())
        if listed <= 0:
            continue
        series.append({
            "city": region.replace("_", " ").title(),
            "pride_hits": "0",
            "listed": str(listed),
            **{k: str(totals[k]) for k, *_ in CATEGORIES},
        })
    queried = next((c.get("pride_hits_queried") for c, _ in rows if c.get("pride_hits_queried")), "unknown date")
    # Keep WORLD_REGIONS order (already built that way); don't re-sort by size.
    return overview_from_series(
        series,
        title="World — listed PXDs by region",
        aria_label="World SDRF progress by region",
        queried=queried,
        sort=False,
    )


def overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Nordic region overview (horizontal bars)."""
    return region_overview_svg(
        rows,
        region="nordic",
        title="Nordic countries — listed PXDs",
        aria_label="Nordic SDRF progress by country",
    )


def sea_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """SEA region overview (horizontal bars), matching Nordic overview style."""
    return region_overview_svg(
        rows,
        region="sea",
        title="Southeast Asia — listed PXDs",
        aria_label="Southeast Asia SDRF progress by country",
    )


def south_asia_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """South Asia region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="south_asia",
        title="South Asia — listed PXDs",
        aria_label="South Asia SDRF progress by country",
    )


def middle_east_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Middle East region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="middle_east",
        title="Middle East — listed PXDs",
        aria_label="Middle East SDRF progress by country",
    )


def central_asia_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Central Asia region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="central_asia",
        title="Central Asia — listed PXDs",
        aria_label="Central Asia SDRF progress by country",
    )


def oceania_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Australia and Oceania region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="oceania",
        title="Australia and Oceania — listed PXDs",
        aria_label="Australia and Oceania SDRF progress by country",
    )


def africa_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Africa region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="africa",
        title="Africa — listed PXDs",
        aria_label="Africa SDRF progress by country",
    )


def east_asia_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """East Asia region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="east_asia",
        title="East Asia — listed PXDs",
        aria_label="East Asia SDRF progress by country",
    )


def south_america_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """South America region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="south_america",
        title="South America — listed PXDs",
        aria_label="South America SDRF progress by country",
    )


def central_america_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Central America region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="central_america",
        title="Central America — listed PXDs",
        aria_label="Central America SDRF progress by country",
    )


def north_america_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """North America region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="north_america",
        title="North America — listed PXDs",
        aria_label="North America SDRF progress by country",
    )


def caribbean_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Caribbean region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="caribbean",
        title="Caribbean — listed PXDs",
        aria_label="Caribbean SDRF progress by country",
    )


def europe_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Europe region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="europe",
        title="Europe — listed PXDs",
        aria_label="Europe SDRF progress by country",
    )


def russia_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Russia region overview (horizontal bars), matching Nordic/SEA style."""
    return region_overview_svg(
        rows,
        region="russia",
        title="Russia — listed PXDs",
        aria_label="Russia SDRF progress by country",
    )


def unmapped_overview_svg(rows: list[tuple[dict, list[dict]]]) -> str:
    """Unmapped catalog leftovers (no country / unmapped PRIDE countries)."""
    return region_overview_svg(
        rows,
        region="unmapped",
        title="Unmapped — listed PXDs",
        aria_label="Unmapped PRIDE SDRF progress",
    )


REGION_OVERVIEWS = (
    ("nordic", "overview.svg", overview_svg),
    ("sea", "sea.svg", sea_overview_svg),
    ("south_asia", "south_asia.svg", south_asia_overview_svg),
    ("middle_east", "middle_east.svg", middle_east_overview_svg),
    ("central_asia", "central_asia.svg", central_asia_overview_svg),
    ("oceania", "oceania.svg", oceania_overview_svg),
    ("africa", "africa.svg", africa_overview_svg),
    ("east_asia", "east_asia.svg", east_asia_overview_svg),
    ("south_america", "south_america.svg", south_america_overview_svg),
    ("central_america", "central_america.svg", central_america_overview_svg),
    ("caribbean", "caribbean.svg", caribbean_overview_svg),
    ("north_america", "north_america.svg", north_america_overview_svg),
    ("europe", "europe.svg", europe_overview_svg),
    ("russia", "russia_region.svg", russia_overview_svg),
    ("unmapped", "unmapped.svg", unmapped_overview_svg),
)


def write_plots(countries: list[str] | None = None) -> list[Path]:
    """tables/*.tsv -> world + region overviews + per-country charts + Catan board."""
    from plot_catan import write_catan_plot  # local import avoids a cycle with update_status

    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    written = []
    all_rows = read_tables()

    world_path = PLOT_DIR / "world.svg"
    world_path.write_text(world_overview_svg(all_rows))
    written.append(world_path)

    for region, filename, drawer in REGION_OVERVIEWS:
        if rows_for_region(all_rows, region):
            path = PLOT_DIR / filename
            path.write_text(drawer(all_rows))
            written.append(path)

    for country, cities in read_tables(countries):
        path = PLOT_DIR / f"{country['country']}.svg"
        path.write_text(country_svg(country, cities))
        written.append(path)

    written.append(write_catan_plot())
    return written

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--country", action="append", help="limit to one or more countries (repeatable)")
    args = ap.parse_args()
    for path in write_plots(args.country):
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
