"""Ingest community-submitted freshly funded startups into Startups_Directory.csv."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from sync_startups import classify_size_tier
from updater import STARTUPS_CSV, STARTUP_FIELDS, load_csv, write_csv

SECTION_RE = re.compile(r"###\s+(.+?)\s*\n+([\s\S]*?)(?=\n###\s+|\Z)")


def parse_issue_body(body: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for heading, value in SECTION_RE.findall(body or ""):
        clean = value.strip()
        if clean and clean != "_No response_":
            parsed[heading.strip()] = clean
    return parsed


def ingest_startup_submission(body: str, *, csv_path: Path = STARTUPS_CSV) -> dict[str, str]:
    fields = parse_issue_body(body)
    company = fields.get("Startup Name", "").strip()
    round_str = fields.get("Batch / Funding Round", "").strip() or "Seed"
    vc = fields.get("VC / Accelerator Backers", "").strip() or "Angel / Seed"
    tsize_raw = fields.get("Team Size (approx.)", "").strip()
    tsize = int(re.search(r"\d+", tsize_raw).group(0)) if re.search(r"\d+", tsize_raw) else 0
    one_liner = fields.get("One-Liner (What They Build)", "").strip()
    link = fields.get("Official Careers / ATS Link (https://...)", "").strip()

    if not company:
        raise ValueError("Missing Startup Name.")
    if not link.startswith(("http://", "https://")):
        raise ValueError(f"Invalid careers link: {link!r}")

    existing = load_csv(csv_path) if csv_path.exists() else []
    if any(r["Company"].strip().lower() == company.lower() for r in existing):
        raise ValueError(f"Startup {company!r} already exists in Startups_Directory.csv.")

    entry = {
        "Company": company,
        "Batch / Round": round_str,
        "Stage": round_str,
        "VC Backers": vc,
        "Team Size": str(tsize) if tsize else "N/A",
        "Size Tier": classify_size_tier(tsize),
        "Industry": "Tech / AI Startup",
        "One-Liner": one_liner,
        "ATS Source": "Ashby" if "ashbyhq" in link else ("Greenhouse" if "greenhouse" in link else "Curated"),
        "Open Roles": "0",
        "OSS Repo": "",
        "Website": link,
        "Career Link": link,
        "Source URL": link,
    }
    existing.append(entry)
    write_csv(csv_path, STARTUP_FIELDS, existing)
    return entry


def main() -> int:
    body = os.environ.get("ISSUE_BODY", "")
    if not body and len(sys.argv) > 1:
        body = Path(sys.argv[1]).read_text(encoding="utf-8")
    added = ingest_startup_submission(body)
    print(f"Added startup: {added['Company']} ({added['Batch / Round']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
