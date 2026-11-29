"""CLI filter for Freshly-Funded-Startups-Hiring roles."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from sync_startups import is_effective_founding
from updater import JOBS_CSV, parse_min_salary_k


def load_jobs(csv_path: Path = JOBS_CSV) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def filter_jobs(
    rows: list[dict[str, str]],
    *,
    keyword: str = "",
    role_track: str = "",
    vc: str = "",
    stage: str = "",
    max_team: int = 0,
    min_salary_k: int = 0,
    anywhere_only: bool = False,
    founding_builder: bool = False,
    oss_only: bool = False,
) -> list[dict[str, str]]:
    out = rows
    if keyword:
        q = keyword.strip().lower()
        out = [r for r in out if any(q in str(v).lower() for v in r.values())]
    if role_track:
        rt = role_track.strip().lower()
        out = [r for r in out if rt in r.get("Role Track", "").lower() or rt in r.get("Role/Title", "").lower()]
    if vc:
        v = vc.strip().lower()
        out = [r for r in out if v in r.get("VC Backers", "").lower() or v in r.get("Batch / Round", "").lower()]
    if stage:
        st = stage.strip().lower()
        out = [r for r in out if st in r.get("Stage", "").lower() or st in r.get("Batch / Round", "").lower()]
    if max_team > 0:
        out = [r for r in out if r.get("Team Size", "").isdigit() and int(r["Team Size"]) <= max_team]
    if min_salary_k > 0:
        out = [r for r in out if parse_min_salary_k(r.get("Salary / Equity", "")) >= min_salary_k]
    if anywhere_only:
        out = [r for r in out if r.get("Geo Scope") == "Worldwide / Anywhere"]
    if founding_builder:
        out = [r for r in out if is_effective_founding(r)]
    if oss_only:
        out = [r for r in out if bool((r.get("OSS Repo") or "").strip())]
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Filter Freshly-Funded Startups open roles.")
    p.add_argument("-k", "--keyword", default="")
    p.add_argument("--role", default="", help="Role track e.g. Founding, AI, Systems")
    p.add_argument("--vc", default="", help="VC backer / batch e.g. YC, a16z, Sequoia, Peak XV")
    p.add_argument("--stage", default="", help="Seed, Series A, Series B")
    p.add_argument("--max-team", type=int, default=0, help="Max team size (e.g. 30)")
    p.add_argument("--min-salary", type=int, default=0, help="Min base salary $k (e.g. 150)")
    p.add_argument("--anywhere", action="store_true")
    p.add_argument("--founding-builder", action="store_true", help="Exact Founding titles + eng roles at teams <= 15")
    p.add_argument("--oss", action="store_true", help="Only startups with open-source GitHub repos")
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    res = filter_jobs(
        load_jobs(),
        keyword=args.keyword,
        role_track=args.role,
        vc=args.vc,
        stage=args.stage,
        max_team=args.max_team,
        min_salary_k=args.min_salary,
        anywhere_only=args.anywhere,
        founding_builder=args.founding_builder,
        oss_only=args.oss,
    )[: args.limit]
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    print(f"Found {len(res)} freshly funded startup roles:")
    for r in res:
        print(f"- [{r['Company']} | {r['Batch / Round']} | Team {r['Team Size']}] {r['Role/Title']} ({r['Salary / Equity'] or 'Equity'}) -> {r['Application Link']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
