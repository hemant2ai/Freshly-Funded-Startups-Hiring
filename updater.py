"""Master updater for Freshly-Funded-Startups-Hiring: CSVs, JSON, RSS 2.0, Link Health & README."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from link_checker import check_links_health
from sync_startups import is_effective_founding, sync_all_startups

REPO_ROOT = Path(__file__).resolve().parent
STARTUPS_CSV = REPO_ROOT / "Startups_Directory.csv"
JOBS_CSV = REPO_ROOT / "Startup_Jobs.csv"
JSON_PATH = REPO_ROOT / "data" / "startups_hub.json"
LINK_HEALTH_PATH = REPO_ROOT / "data" / "link_health.json"
RSS_PATH = REPO_ROOT / "assets" / "feed.xml"
SOURCES_PATH = REPO_ROOT / "sources.json"
README_PATH = REPO_ROOT / "README.md"

STARTUP_FIELDS = [
    "Company",
    "Batch / Round",
    "Stage",
    "VC Backers",
    "Team Size",
    "Size Tier",
    "Industry",
    "One-Liner",
    "ATS Source",
    "Open Roles",
    "OSS Repo",
    "Website",
    "Career Link",
    "Source URL",
]

JOB_FIELDS = [
    "Company",
    "Role/Title",
    "Role Track",
    "Stage",
    "Batch / Round",
    "VC Backers",
    "Team Size",
    "Size Tier",
    "Founding Signal",
    "Salary / Equity",
    "OSS Repo",
    "Location",
    "Work Mode",
    "Geo Scope",
    "Posted Date",
    "Application Link",
    "Source",
]

STATS_START = "<!-- RADAR_STATS:START -->"
STATS_END = "<!-- RADAR_STATS:END -->"
TABLE_START = "<!-- RADAR_TABLE:START -->"
TABLE_END = "<!-- RADAR_TABLE:END -->"


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})


def parse_min_salary_k(comp_text: str) -> int:
    m = re.search(r"(\d+)\s*k", comp_text or "", re.I)
    return int(m.group(1)) if m else 0


def generate_rss_feed(jobs: list[dict[str, str]], rss_path: Path = RSS_PATH, *, max_items: int = 50) -> Path:
    now_rfc = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    featured = sorted(
        jobs,
        key=lambda j: (
            1 if is_effective_founding(j) else 0,
            1 if parse_min_salary_k(j.get("Salary / Equity", "")) > 0 else 0,
            j.get("Posted Date", ""),
        ),
        reverse=True,
    )[:max_items]
    items_xml: list[str] = []
    for j in featured:
        title = xml_escape(f"[{j['Company']} • {j['Batch / Round']}] {j['Role/Title']}")
        desc = xml_escape(
            f"Backers: {j['VC Backers']} | Team: {j['Team Size']} ({j.get('Founding Signal', j['Size Tier'])}) | "
            f"Comp: {j['Salary / Equity'] or 'Startup Equity'} | Mode: {j['Work Mode']} ({j['Geo Scope']})"
        )
        guid = xml_escape(f"{j['Company']}::{j['Role/Title']}::{j['Application Link']}")
        items_xml.append(
            "    <item>\n"
            f"      <title>{title}</title>\n"
            f"      <link>{xml_escape(j['Application Link'])}</link>\n"
            f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
            f"      <description>{desc}</description>\n"
            f"      <pubDate>{now_rfc}</pubDate>\n"
            "    </item>"
        )
    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
        "    <title>Freshly-Funded Startups Hiring — YC, Seed &amp; Series A Radar</title>\n"
        "    <link>https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/</link>\n"
        "    <description>Auto-updated live roles at freshly funded YC, a16z, Sequoia, Accel &amp; Peak XV startups.</description>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    rss_path.parent.mkdir(parents=True, exist_ok=True)
    rss_path.write_text(rss, encoding="utf-8")
    return rss_path


def _load_link_health(path: Path = LINK_HEALTH_PATH) -> dict[str, Any]:
    if not path.exists():
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    except json.JSONDecodeError:
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pat = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pat.sub(f"{start}\n{body}\n{end}", text, count=1) if pat.search(text) else text


def _md(val: str) -> str:
    return (val or "").replace("|", "\\|").replace("\n", " ").strip()


def update_readme(
    startups: list[dict[str, Any]],
    jobs: list[dict[str, str]],
    payload: dict[str, Any],
    readme_path: Path = README_PATH,
) -> None:
    if not readme_path.exists():
        return
    tracks = Counter(j.get("Role Track", "") for j in jobs)
    tiers = Counter(j.get("Size Tier", "") for j in jobs)
    comp_cnt = sum(1 for j in jobs if parse_min_salary_k(j.get("Salary / Equity", "")) > 0)
    early_cnt = sum(1 for s in startups if str(s.get("Team Size", "")).isdigit() and int(s["Team Size"]) <= 30)

    stats_md = (
        f"- **Last Auto-Sync:** `{payload['generated_at']}`\n"
        f"- **Tracked Fresh Startups Hiring:** `{len(startups)}` startups (**{early_cnt}** lean teams ≤30 people)\n"
        f"- **Live Startup Openings:** `{len(jobs)}` active roles (**{payload['founding_count']}** Effective Founding / Team ≤15 Eng • **{comp_cnt}** with salary disclosed)\n"
        f"- **Role Tracks:** " + ", ".join(f"{k} (`{v}`)" for k, v in tracks.most_common(5)) + "\n"
        f"- **Team Size Tiers:** " + ", ".join(f"{k} (`{v}`)" for k, v in tiers.most_common())
    )

    lines = [
        "| Startup | Role | Signal | Batch / Backers | Team | Comp / Equity | Mode | Apply |",
        "|---|---|---|---|---:|---|---|---|",
    ]
    for j in jobs[:30]:
        comp = _md(j.get("Salary / Equity") or "Seed Equity")
        sig = _md(j.get("Founding Signal") or j.get("Role Track"))
        lines.append(
            f"| **{_md(j['Company'])}** | {_md(j['Role/Title'])} | `{sig}` | "
            f"{_md(j['Batch / Round'])} ({_md(j['VC Backers'])}) | {_md(j['Team Size'])} | {comp} | {_md(j['Work Mode'])} | [Apply]({j['Application Link']}) |"
        )
    if len(jobs) > 30:
        lines.append(
            f"\n*Showing 30 of {len(jobs)} live startup roles. Explore all roles, OSS Backdoors, Funding RSS, & Equity Red-Flag Simulator in the "
            f"[Live Web Portal](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/) or [`Startup_Jobs.csv`](Startup_Jobs.csv).*"
        )

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(*, sync_network: bool = True, check_links: bool = False) -> dict[str, Any]:
    if sync_network:
        synced = sync_all_startups(SOURCES_PATH)
        startups = synced["startups"]
        jobs = synced["jobs"]
        hn_threads = synced["hn_threads"]
        funding_news = synced["funding_news"]
        warnings = synced["warnings"]
    else:
        startups = load_csv(STARTUPS_CSV)
        jobs = load_csv(JOBS_CSV)
        prev = {}
        if JSON_PATH.exists():
            try:
                prev = json.loads(JSON_PATH.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                prev = {}
        hn_threads = prev.get("hn_threads", [])
        funding_news = prev.get("funding_news", [])
        warnings = []

    role_counts = Counter(j["Company"].strip().lower() for j in jobs)
    for s in startups:
        s["Open Roles"] = str(role_counts.get(str(s["Company"]).strip().lower(), 0))
    startups.sort(key=lambda s: (int(s.get("Open Roles") or 0) > 0, int(s.get("Open Roles") or 0), s.get("Company", "")), reverse=True)

    # Probe active ATS/curated career URLs (exclude JS-gated ycombinator.com#jobs anchor URLs)
    probe_urls = [
        str(s.get("Career Link") or "")
        for s in startups
        if str(s.get("Career Link") or "").startswith(("http://", "https://"))
        and "ycombinator.com/companies/" not in str(s.get("Career Link") or "")
    ]
    lh = check_links_health(probe_urls, LINK_HEALTH_PATH) if check_links else _load_link_health()
    url_map = lh.get("urls") or {}
    for s in startups:
        s["link_status"] = (url_map.get(s.get("Career Link", "")) or {}).get("status", "unchecked")

    write_csv(STARTUPS_CSV, STARTUP_FIELDS, startups)
    write_csv(JOBS_CSV, JOB_FIELDS, jobs)

    enriched_jobs = [
        {
            **j,
            "salary_min_k": parse_min_salary_k(j.get("Salary / Equity", "")),
            "is_founding_builder": is_effective_founding(j),
        }
        for j in jobs
    ]
    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total_startups": len(startups),
        "total_jobs": len(jobs),
        "founding_count": sum(1 for j in enriched_jobs if j["is_founding_builder"]),
        "early_team_jobs": sum(1 for j in jobs if "True Founding" in j.get("Size Tier", "") or "Early Seed" in j.get("Size Tier", "")),
        "oss_jobs_count": sum(1 for j in jobs if bool((j.get("OSS Repo") or "").strip())),
        "disclosed_comp_count": sum(1 for j in enriched_jobs if j["salary_min_k"] > 0),
        "track_counts": dict(Counter(j.get("Role Track", "") for j in jobs)),
        "size_tier_counts": dict(Counter(j.get("Size Tier", "") for j in jobs)),
        "link_health": {"checked_at": lh.get("checked_at", ""), "total_urls": lh.get("total_urls", 0), "summary": lh.get("summary", {})},
        "startups": startups,
        "jobs": enriched_jobs,
        "hn_threads": hn_threads,
        "funding_news": funding_news,
    }
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    JSON_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    generate_rss_feed(jobs)
    update_readme(startups, jobs, payload)
    payload["warnings"] = warnings
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Update Freshly-Funded-Startups-Hiring datasets and portal JSON.")
    parser.add_argument("--no-sync", action="store_true", help="Rebuild from CSVs without network API calls.")
    parser.add_argument("--check-links", action="store_true", help="Run HTTP link health verification.")
    args = parser.parse_args()
    res = run_update(sync_network=not args.no_sync, check_links=args.check_links)
    print(
        f"Synced {res['total_startups']} startups and {res['total_jobs']} live roles "
        f"({res['founding_count']} Founding Builders, {res['early_team_jobs']} in teams <=30, {res['oss_jobs_count']} OSS jobs, {res['disclosed_comp_count']} salary disclosed) | "
        f"Warnings: {len(res['warnings'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
