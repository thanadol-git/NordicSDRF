#!/usr/bin/env python3
"""Build a curated lists/<country>/<city>.txt manifest from PRIDE (tier 1, no LLM).

PRIDE has no working country filter, so:
  1. run the city's `search_terms` from config.yml (plus --term extras) through the
     PRIDE full-text search and union the accessions;
  2. fetch every candidate's project record;
  3. keep an accession only if the country is confirmed by the record itself:
       - <Country> in `countries`, or a submitter's `country`, or
       - a city/institution term or the country name appears in a submitter/PI
         affiliation string (case-insensitive);
  4. write the confirmed PXDs to lists/<country>/<city>.txt (unless --dry-run) and an
     evidence table for *all* candidates to results/<country>/<city>_candidates.tsv.

Legacy `PRD` ids are reported but never written to the manifest. Accessions already
in the community corpus are kept in the manifest (the status script counts them
separately) but flagged in the evidence table.

    python scripts/build_manifest.py iceland reykjavik
    python scripts/build_manifest.py iceland reykjavik --term "University of Iceland" --term Landspitali --term deCODE
    python scripts/build_manifest.py denmark odense --dry-run
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PRIDE = "https://www.ebi.ac.uk/pride/ws/archive/v2"
PAGE_SIZE = 100

DEMONYMS = {
    "sweden": ["Swedish"], "norway": ["Norwegian"], "denmark": ["Danish"],
    "finland": ["Finnish"], "iceland": ["Icelandic"],
    "india": ["Indian"], "pakistan": ["Pakistani"], "nepal": ["Nepali", "Nepalese"],
    "sri_lanka": ["Sri Lankan"], "bangladesh": ["Bangladeshi"],
    "bhutan": ["Bhutanese"], "maldives": ["Maldivian"], "afghanistan": ["Afghan"],
    "singapore": ["Singaporean"], "thailand": ["Thai"], "malaysia": ["Malaysian"],
    "vietnam": ["Vietnamese"], "philippines": ["Filipino", "Philippine"],
    "indonesia": ["Indonesian"], "myanmar": ["Burmese", "Myanmar"],
    "laos": ["Lao", "Laotian"], "cambodia": ["Cambodian"], "brunei": ["Bruneian"],
    "timor_leste": ["Timorese"],
    "israel": ["Israeli"], "turkey": ["Turkish", "Türkiye", "Turkiye"],
    "saudi_arabia": ["Saudi"], "egypt": ["Egyptian"], "iran": ["Iranian", "Persian"],
    "uae": ["Emirati"], "qatar": ["Qatari"], "lebanon": ["Lebanese"],
    "cyprus": ["Cypriot"], "kuwait": ["Kuwaiti"], "jordan": ["Jordanian"],
    "syria": ["Syrian"], "iraq": ["Iraqi"], "oman": ["Omani"],
    "yemen": ["Yemeni"], "bahrain": ["Bahraini"], "palestine": ["Palestinian"],
    "kazakhstan": ["Kazakh", "Kazakhstani"], "uzbekistan": ["Uzbek", "Uzbekistani"],
    "kyrgyzstan": ["Kyrgyz", "Kirghiz"], "tajikistan": ["Tajik", "Tajikistani"],
    "turkmenistan": ["Turkmen", "Turkmenistani"],
    "australia": ["Australian"], "new_zealand": ["New Zealander", "Kiwi"],
    "papua_new_guinea": ["Papua New Guinean", "PNG"], "fiji": ["Fijian"],
    "samoa": ["Samoan"], "tonga": ["Tongan"], "vanuatu": ["Ni-Vanuatu", "Vanuatuan"],
    "south_africa": ["South African"], "kenya": ["Kenyan"], "nigeria": ["Nigerian"],
    "malawi": ["Malawian"], "uganda": ["Ugandan"], "sudan": ["Sudanese"],
    "ghana": ["Ghanaian"], "tunisia": ["Tunisian"], "senegal": ["Senegalese"],
    "mozambique": ["Mozambican"], "ethiopia": ["Ethiopian"], "tanzania": ["Tanzanian"],
    "cameroon": ["Cameroonian"], "morocco": ["Moroccan"], "madagascar": ["Malagasy", "Madagascan"],
    "mauritius": ["Mauritian"], "burkina_faso": ["Burkinabe", "Burkinabé"],
    "eswatini": ["Swazi", "Swati"], "algeria": ["Algerian"], "namibia": ["Namibian"],
    "rwanda": ["Rwandan"], "zambia": ["Zambian"], "cote_divoire": ["Ivorian"],
    "gabon": ["Gabonese"], "liberia": ["Liberian"], "mali": ["Malian"],
    "benin": ["Beninese"], "zimbabwe": ["Zimbabwean"], "botswana": ["Botswana", "Motswana"],
    "libya": ["Libyan"], "angola": ["Angolan"], "drc": ["Congolese"],
    "china": ["Chinese"], "japan": ["Japanese"], "south_korea": ["South Korean", "Korean"],
    "taiwan": ["Taiwanese"], "hong_kong": ["Hong Konger", "Hongkonger"],
    "macau": ["Macanese"], "mongolia": ["Mongolian"],
    "brazil": ["Brazilian"], "argentina": ["Argentine", "Argentinian"],
    "chile": ["Chilean"], "colombia": ["Colombian"], "peru": ["Peruvian"],
    "uruguay": ["Uruguayan"], "venezuela": ["Venezuelan"], "ecuador": ["Ecuadorian"],
    "paraguay": ["Paraguayan"], "bolivia": ["Bolivian"],
    "costa_rica": ["Costa Rican"], "panama": ["Panamanian"],
    "belize": ["Belizean"], "nicaragua": ["Nicaraguan"],
    "guatemala": ["Guatemalan"], "el_salvador": ["Salvadoran", "Salvadorean"],
    "honduras": ["Honduran"],
    # Skip demonym "American" — affiliation noise (e.g. American University of …).
    "usa": [], "canada": ["Canadian"],
    "mexico": ["Mexican"], "cuba": ["Cuban"], "greenland": ["Greenlandic"],
    "jamaica": ["Jamaican"], "puerto_rico": ["Puerto Rican"],
    "dominican_republic": ["Dominican"],
    "trinidad_and_tobago": ["Trinidadian", "Tobagonian"],
    "barbados": ["Barbadian", "Bajan"], "haiti": ["Haitian"],
    "germany": ["German"],
    # Skip UK demonyms — British/English match British Columbia, English language, etc.
    "united_kingdom": [],
    "switzerland": ["Swiss"], "france": ["French"],
    "netherlands": ["Dutch"], "spain": ["Spanish"],
    "italy": ["Italian"], "austria": ["Austrian"], "belgium": ["Belgian"],
    "ireland": ["Irish"], "czechia": ["Czech"], "poland": ["Polish"],
    "portugal": ["Portuguese"], "russia": ["Russian"], "greece": ["Greek"],
    "hungary": ["Hungarian"], "romania": ["Romanian"],
    "slovakia": ["Slovak"], "croatia": ["Croatian"], "slovenia": ["Slovenian"],
    "bulgaria": ["Bulgarian"], "serbia": ["Serbian"],
    "lithuania": ["Lithuanian"], "latvia": ["Latvian"], "estonia": ["Estonian"],
    "luxembourg": ["Luxembourgish", "Luxembourger"],
    "belarus": ["Belarusian", "Belarusan"], "moldova": ["Moldovan"],
    "bosnia_herzegovina": ["Bosnian", "Herzegovinian"],
    "north_macedonia": ["Macedonian"], "albania": ["Albanian"],
    "montenegro": ["Montenegrin"], "kosovo": ["Kosovar"],
    "malta": ["Maltese"],
    "georgia": ["Georgian"], "armenia": ["Armenian"], "azerbaijan": ["Azerbaijani", "Azeri"],
    "liechtenstein": ["Liechtensteiner"], "monaco": ["Monégasque", "Monegasque"],
    "andorra": ["Andorran"], "san_marino": ["Sammarinese"],
    "ukraine": ["Ukrainian"],
}

# Extra PRIDE `countries` spellings (beyond display name / demonyms).
COUNTRY_ALIASES = {
    "turkey": ["Türkiye", "Turkiye"],
    "uae": ["UAE", "U.A.E.", "United Arab Emirates"],
    "saudi_arabia": ["KSA", "Kingdom of Saudi Arabia"],
    "palestine": ["State of Palestine", "Palestinian Territory", "Palestine, State of"],
    "new_zealand": ["NZ", "Aotearoa"],
    "papua_new_guinea": ["PNG", "Papua New Guinea"],
    "south_africa": ["RSA", "Republic of South Africa"],
    "cote_divoire": ["Ivory Coast", "Cote d'Ivoire", "Cote dIvoire"],
    "eswatini": ["Swaziland"],
    "drc": ["DR Congo", "Congo, The Democratic Republic of the", "Congo (Kinshasa)"],
    "south_korea": ["Korea, Republic of", "Republic of Korea", "ROK"],
    "taiwan": ["Taiwan, Province of China", "Republic of China", "ROC"],
    "hong_kong": ["Hong Kong SAR", "HK", "Hong Kong Special Administrative Region"],
    "macau": ["Macao", "Macao SAR", "Macau SAR", "Macao Special Administrative Region"],
    "brazil": ["Brasil"],
    "costa_rica": ["Costa Rica"],
    "panama": ["Panamá", "Republic of Panama"],
    "el_salvador": ["Salvador"],
    # Avoid 2-letter codes (US/CA) — they are affiliation substrings ("university", …).
    "usa": ["United States", "USA", "United States of America", "U.S.A."],
    "mexico": ["México", "Estados Unidos Mexicanos"],
    "cuba": ["Republic of Cuba", "República de Cuba"],
    "greenland": ["Kalaallit Nunaat", "Grønland"],
    # Avoid short "UK" — affiliation substring noise.
    "united_kingdom": ["United Kingdom", "Great Britain", "England", "Scotland", "Wales"],
    "netherlands": ["The Netherlands", "Holland"],
    "czechia": ["Czech Republic", "Czechia"],
    "germany": ["Deutschland"],
    "bosnia_herzegovina": ["Bosnia", "Bosnia-Herzegovina", "BiH"],
    "north_macedonia": ["Macedonia, Republic of", "FYROM", "Republic of North Macedonia"],
    "moldova": ["Republic of Moldova", "Moldova, Republic of"],
    "belarus": ["Belarus", "Byelorussia", "Republic of Belarus"],
    "ukraine": ["Ukraine"],
    "kosovo": ["Republic of Kosovo", "Kosovo"],
    "georgia": ["Republic of Georgia", "Sakartvelo", "Georgia (country)"],
    "armenia": ["Republic of Armenia"],
    "azerbaijan": ["Republic of Azerbaijan"],
    "san_marino": ["Republic of San Marino"],
    "luxembourg": ["Grand Duchy of Luxembourg", "Luxemburg"],
}


def get_json(url: str, retries: int = 3):
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                return json.loads(resp.read().decode()), int(resp.headers.get("total_records", "0") or 0)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            if attempt == retries - 1:
                print(f"  ! {url}: {exc}", file=sys.stderr)
                return None, 0
            time.sleep(2 * (attempt + 1))


def search(term: str) -> set[str]:
    found, page = set(), 0
    while True:
        url = f"{PRIDE}/search/projects?keyword={urllib.parse.quote(term)}&pageSize={PAGE_SIZE}&page={page}"
        batch, total = get_json(url)
        if not batch:
            return found
        found.update(p["accession"] for p in batch if p.get("accession"))
        if len(batch) < PAGE_SIZE or len(found) >= total:
            return found
        page += 1


def country_display_name(slug: str, cfg_country: dict | None = None) -> str:
    """Human country name for PRIDE `countries` matching (e.g. sri_lanka → Sri Lanka)."""
    if cfg_country and cfg_country.get("name"):
        return str(cfg_country["name"])
    return slug.replace("_", " ").title()


def classify(rec: dict, country_slug: str, terms: list[str], *,
             display_name: str | None = None) -> tuple[bool, str]:
    """Return (confirmed, evidence)."""
    cname = display_name or country_display_name(country_slug)
    slug_l = country_slug.lower()
    name_l = cname.lower()
    aliases = COUNTRY_ALIASES.get(country_slug, [])
    alias_l = {a.lower() for a in aliases}
    people = (rec.get("submitters") or []) + (rec.get("labPIs") or [])
    countries = rec.get("countries") or []
    if (cname in countries
            or any((c or "").lower() == name_l for c in countries)
            or any((c or "").lower() in alias_l for c in countries)
            or any(a in countries for a in aliases)):
        return True, f"countries={countries}"
    for p in people:
        pc = (p.get("country") or "").strip().lower()
        if pc in {slug_l, name_l, slug_l.replace("_", " "), *alias_l}:
            return True, f"submitter country={cname} ({p.get('name')})"
    needles = [t.lower() for t in [cname, *DEMONYMS.get(country_slug, []), *aliases, *terms] if t]
    for p in people:
        aff = (p.get("affiliation") or "")
        # Inner Mongolia is an autonomous region of China, not the country of
        # Mongolia. Keep genuine Ulaanbaatar/Mongolia mentions elsewhere in a
        # multi-affiliation string available for matching.
        if country_slug == "mongolia":
            low = re.sub(r"\binner[\s-]+mongoli(?:a|an)\b", "", aff, flags=re.I).lower()
        else:
            low = aff.lower()
        use = needles
        if country_slug == "georgia":
            # Bare "Georgia" is the US state / University of Georgia.
            use = [n for n in needles if n not in {"georgia"}]
        hit = next((n for n in use if n and n in low), None)
        if hit:
            return True, f"affiliation~'{hit}': {aff[:90]}"
    affs = " ; ".join((p.get("affiliation") or "")[:60] for p in people) or "(no affiliation)"
    return False, f"countries={countries} | {affs}"

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("country")
    ap.add_argument("city")
    ap.add_argument("--term", action="append", default=[], help="extra search term (repeatable)")
    ap.add_argument("--dry-run", action="store_true", help="do not write the manifest")
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    try:
        cdata = cfg["countries"][args.country]
        city = cdata["cities"][args.city]
    except KeyError:
        sys.exit(f"{args.country}/{args.city} is not in config.yml")
    display = country_display_name(args.country, cdata)
    terms = list(dict.fromkeys([*(city.get("search_terms") or [city.get("name", args.city)]), *args.term]))
    # affiliation matching also accepts every other city term of the same country
    country_terms = list(dict.fromkeys(
        t for c in cdata["cities"].values() for t in (c.get("search_terms") or [])))

    corpus_dir = ROOT / cfg.get("tools", {}).get("sdrf_annotated_datasets", "../sdrf-annotated-datasets") / "datasets"
    corpus = {d.name for d in corpus_dir.iterdir()} if corpus_dir.exists() else set()

    print(f"{args.country}/{args.city}: searching PRIDE for {terms} (country={display})")
    candidates: set[str] = set()
    for t in terms:
        hits = search(t)
        print(f"  {t!r}: {len(hits)}")
        candidates |= hits
    print(f"  {len(candidates)} unique candidates; fetching records")

    rows, confirmed = [], []
    for acc in sorted(candidates):
        rec, _ = get_json(f"{PRIDE}/projects/{acc}")
        if not rec:
            rows.append((acc, "error", "record fetch failed", "", ""))
            continue
        ok, evidence = classify(rec, args.country, country_terms, display_name=display)
        legacy = not acc.startswith("PXD")
        verdict = "legacy_id" if legacy and ok else "confirmed" if ok else "rejected"
        rows.append((acc, verdict, evidence, "yes" if acc in corpus else "", (rec.get("title") or "")[:100]))
        if ok and not legacy:
            confirmed.append(acc)
        print(f"  {acc} {verdict:<10} {evidence[:100]}")

    out_tsv = ROOT / "results" / args.country / f"{args.city}_candidates.tsv"
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    with out_tsv.open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["accession", "verdict", "evidence", "in_corpus", "title"])
        w.writerows(rows)

    manifest = ROOT / "lists" / args.country / f"{args.city}.txt"
    n_rej = sum(r[1] == "rejected" for r in rows)
    n_leg = sum(r[1] == "legacy_id" for r in rows)
    print(f"\n{len(confirmed)} confirmed, {n_rej} rejected, {n_leg} legacy ids -> {out_tsv.relative_to(ROOT)}")
    if args.dry_run:
        print(f"dry run: not writing {manifest.relative_to(ROOT)}")
        return
    manifest.parent.mkdir(parents=True, exist_ok=True)
    existing = set()
    if manifest.exists():
        existing = {ln.strip() for ln in manifest.read_text().splitlines() if ln.strip()}
    if existing:
        new = sorted(set(confirmed) - existing)
        print(f"{manifest.relative_to(ROOT)} exists ({len(existing)} lines); "
              f"{len(new)} confirmed PXDs are not in it: {new}")
        print("not overwriting — merge by hand or delete the file to regenerate")
        return
    manifest.write_text("\n".join(confirmed) + ("\n" if confirmed else ""))
    print(f"wrote {manifest.relative_to(ROOT)} ({len(confirmed)} PXDs). Next:\n"
          f"    python scripts/update_status.py --no-pride --corpus github")

if __name__ == "__main__":
    main()
