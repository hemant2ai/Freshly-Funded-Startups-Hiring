"""Targeted webhook digest builder for Founding Builder & Seed/Series A roles."""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path
from typing import Any

from updater import JSON_PATH


def build_digest(payload: dict[str, Any], *, max_roles: int = 8) -> str:
    jobs = payload.get("jobs", [])
    top_roles = [j for j in jobs if j.get("is_founding_builder") or j.get("salary_min_k", 0) >= 150][:max_roles]
    news = (payload.get("funding_news") or [])[:3]

    lines = [
        f"🚀 **Freshly-Funded Startups Hiring Digest** ({payload.get('as_of_date', '')})",
        f"Startups: **{payload.get('total_startups', 0)}** | Live Roles: **{payload.get('total_jobs', 0)}** | Founding Builders: **{payload.get('founding_count', 0)}**",
        "",
        "**Top Early-Stage Roles:**",
    ]
    for r in top_roles:
        comp = r.get("Salary / Equity") or "Seed Equity"
        lines.append(f"- **{r['Company']}** ({r['Batch / Round']} | Team {r['Team Size']}): {r['Role/Title']} — {comp} → {r['Application Link']}")
    if news:
        lines.append("\n**Fresh Day-0 Funding Announcements:**")
        for n in news:
            lines.append(f"- [{n.get('source', 'News')}] {n.get('title', '')} → {n.get('link', '')}")
    return "\n".join(lines)


def send_webhook(text: str, webhook_url: str) -> int:
    body = json.dumps({"content": text, "text": text}).encode("utf-8")
    req = urllib.request.Request(webhook_url, data=body, headers={"Content-Type": "application/json", "User-Agent": "StartupRadarBot/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return int(getattr(resp, "status", 200))


def main() -> int:
    data = json.loads(Path(JSON_PATH).read_text(encoding="utf-8"))
    msg = build_digest(data)
    hook = os.environ.get("WEBHOOK_URL", "").strip()
    if hook:
        status = send_webhook(msg, hook)
        print(f"Sent digest webhook ({status}).")
    else:
        print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
