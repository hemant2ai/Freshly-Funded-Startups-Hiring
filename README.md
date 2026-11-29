# Freshly-Funded Startups Hiring (Seed / Series A / YC Radar)

![Freshly-Funded Startups Hiring Banner](assets/startup_banner.svg)

<div align="center">

[![Launch Live Radar Portal](https://img.shields.io/badge/LAUNCH%20LIVE%20RADAR-Open%20Web%20Portal-0284c7?style=for-the-badge&logo=googlechrome&logoColor=white)](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/)
[![Founding Engineer Roles](https://img.shields.io/badge/Filter-Founding%20Engineer-a855f7?style=for-the-badge)](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/?chip=founding)
[![Lean Teams <= 30](https://img.shields.io/badge/Lean%20Teams-30%20People%20Max-22c55e?style=for-the-badge)](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/?chip=t30)
[![RSS 2.0 Alerts](https://img.shields.io/badge/RSS%202.0-Early--Stage%20Alerts-f59e0b?style=for-the-badge)](assets/feed.xml)

</div>

Skip the **1,500-applicant LinkedIn black hole**. Callbacks are dramatically higher at startups that just raised **Seed / Series A** or launched in recent **YC batches (`2025–2027`)** — before recruiter bottlenecks form.

This repository **auto-updates every 6 hours** using free public ATS APIs, `yc-oss/api`, Hacker News `Who Is Hiring`, and live VC funding news RSS feeds.

---

## Live Snapshot

<!-- RADAR_STATS:START -->
- **Last Auto-Sync:** `2026-11-29T13:54:44Z`
- **Tracked Fresh Startups Hiring:** `466` startups (**426** lean teams ≤30 people)
- **Live Startup Openings:** `1520` active roles (**110** Effective Founding / Team ≤15 Eng • **794** with salary disclosed)
- **Role Tracks:** Generalist / Ops (`681`), GTM & Growth (`328`), Systems & Infra (`194`), Product & Full-Stack (`163`), AI / ML & Agents (`110`)
- **Team Size Tiers:** Series A/B (31–100) (`1278`), True Founding (1–10) (`153`), Early Seed (11–30) (`89`)
<!-- RADAR_STATS:END -->

---

## What Makes This More Than Another List
1. **YC OSS + ATS Auto-Resolver (`sync_startups.py`):** Pulls hiring **YC 2025–2027 startups** (`team_size <= 80`) and automatically resolves small-team (`<= 45` staff) **Ashby** career feeds into live open roles alongside curated **a16z, Sequoia, Accel, Peak XV, Lightspeed & Founders Fund** startups.
2. **True Founding Stage vs. Title Inflation:** Separates **`True Founding (1–10)`** and **`Early Seed (11–30)`** from 90-person Series B+ companies calling everyone a "Founding Engineer".
3. **Interactive Equity Red-Flag & Dilution Simulator ([index.html](index.html)):** Audit any offer for the **90-day ISO exercise trap**, **missing double-trigger acceleration**, low Seed equity `<1.0%`, and post-Series C dilution payouts (`$50M` / `$250M` / `$1B`).
4. **Day-0 Funding Signals + HN Founder Outreach:** Pulls **TechCrunch Venture, Inc42, Sifted & EU-Startups** funding rounds + direct CTO/founder comments & emails from **HN Who Is Hiring**.
5. **Zero External Dependencies:** Pure Python standard library (`updater.py`, `filter.py`, `link_checker.py`) + GitHub Pages web portal (`assets/feed.xml` RSS 2.0).

---

## Quick Start
- **Web Portal:** [https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/)
- **CLI Filtering:**
  ```bash
  # Sync live YC, Ashby, Greenhouse, HN & VC RSS feeds
  python updater.py

  # Find Founding Builders (exact Founding title OR engineering roles at teams <= 15)
  python filter.py --founding-builder

  # Find startups with open-source GitHub repos (PR Backdoor track)
  python filter.py --oss --max-team 30

  # Find Worldwide / Anywhere roles backed by YC
  python filter.py --vc YC --anywhere

  # Preview webhook digest (Slack/Discord via WEBHOOK_URL)
  python notify_webhooks.py

  # Run unit tests
  python -m unittest discover -s tests -v
  ```

---

## Latest Open Startup Roles (Auto-Updated)

<!-- RADAR_TABLE:START -->
| Startup | Role | Signal | Batch / Backers | Team | Comp / Equity | Mode | Apply |
|---|---|---|---|---:|---|---|---|
| **Render** | Software Engineer, Cloud Infrastructure | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $230k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/a22230e6-803d-4e2e-82f8-ff5f500cdc3d) |
| **Icarus** | Founding Recruiter | `Exact Founding Title` | Fall 2025 (Y Combinator) | 50 | $130k–$170k + Equity | Onsite | [Apply](https://job-boards.greenhouse.io/icarus/jobs/5475662008) |
| **Render** | Software Engineer, Platform Security (All Levels) | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $170k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/566c3a20-bfc3-4ba0-a6f4-d378e05a5525) |
| **Parameter** | Member of Technical Staff, Engineering | `Early Builder (Team 14)` | Winter 2026 (Y Combinator) | 14 | $200k–$300k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/parameter/571cfba3-938d-42fa-815e-8743b5dfa2c6) |
| **Render** | Software Engineer, Application Security (all levels) | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $170k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/9c7e862a-c9fe-48a8-aaf8-26f8e25c66f5) |
| **E2B** | Site Reliability Engineer - Platform | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $250k–$350k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/2a86d352-77a2-4b32-9b36-7a0cef76262f) |
| **Litmus** | Founding Business Operations | `Exact Founding Title` | Summer 2026 (Y Combinator) | 4 | $70k–$90k | Onsite | [Apply](https://jobs.ashbyhq.com/litmushiring/2555a8fb-a7a2-421e-a97c-9949c2f10cff) |
| **E2B** | Software Engineer, Infrastructure | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $250k–$350k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/b183352f-bfbb-42fa-9e8f-a03f42162b74) |
| **E2B** | Software Engineer, Systems | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $250k–$350k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/98c4b5ca-05c0-4456-9b86-78fa4922d448) |
| **Firecrawl (Mendable)** | Platform Partnerships Lead, AI Labs & Agents | `Early Builder (Team 15)` | YC (Y Combinator / Nexus) | 15 | $222k–$240k + Equity | Remote | [Apply](https://jobs.ashbyhq.com/firecrawl/2f8789ea-d359-4e07-9e07-f4935a404f62) |
| **Litmus** | Founding MTS | `Exact Founding Title` | Summer 2026 (Y Combinator) | 4 | $120k–$180k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/litmushiring/7693e9a2-bc0f-4b43-a5dc-cb2bb27683b3) |
| **Firecrawl (Mendable)** | Founding Security Engineer | `Exact Founding Title` | YC (Y Combinator / Nexus) | 15 | $241k–$266k + Equity | Remote | [Apply](https://jobs.ashbyhq.com/firecrawl/08461a33-1f61-4418-8f7c-fcafbb62e834) |
| **Limrun** | Founding Designer | `Exact Founding Title` | Spring 2026 (Y Combinator) | 1 | Seed Equity | Remote | [Apply](https://limrun.com/careers?gh_jid=4508199009) |
| **Brumby** | Machine Learning Engineer | `Early Builder (Team 3)` | Winter 2026 (Y Combinator) | 3 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/Brumby/2ba9af39-7de2-46b4-a6cc-25d06d1506a1) |
| **Render** | Brand Designer | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $158k–$194k | Remote | [Apply](https://jobs.ashbyhq.com/render/e95722d4-2c08-42d7-840c-3f718cb515fd) |
| **Render** | Staff Brand Designer | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $218k–$268k | Remote | [Apply](https://jobs.ashbyhq.com/render/5a36070b-69a7-49c4-a955-8d4447b7d7b4) |
| **Trigger.dev** | Senior Backend Engineer (Europe) | `Early Builder (Team 12)` | YC W23 (Y Combinator) | 12 | Equity Disclosed | Remote | [Apply](https://jobs.ashbyhq.com/triggerdev/6f0f1783-fb08-4ec6-97d1-3f2c26005faf) |
| **Trigger.dev** | Compliance & Security Lead | `Early Builder (Team 12)` | YC W23 (Y Combinator) | 12 | Equity Disclosed | Remote | [Apply](https://jobs.ashbyhq.com/triggerdev/d6edd660-0996-4067-8df3-99095476ae76) |
| **E2B** | Trust & Safety Engineer | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $230k–$290k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/3cbcdcca-41e3-4791-958e-6ab02b82ab19) |
| **Asimov** | Staff Data Engineer, Lab Data Platform | `Early Builder (Team 3)` | Winter 2026 (Y Combinator) | 3 | $200k–$235k | Remote | [Apply](https://jobs.ashbyhq.com/asimov/477de901-d839-4bbd-b32e-01eaaf093dd8) |
| **Render** | Engineering Manager, Security | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $200k–$275k | Remote | [Apply](https://jobs.ashbyhq.com/render/73a4d651-dd12-4c12-a695-36593041be63) |
| **E2B** | Backend Software Engineer - Enterprise | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $175k–$350k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/ad6febd3-7e17-403a-9449-fef78a8bb163) |
| **Render** | Software Engineer, Network Infrastructure | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $236k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/88cb74a4-bc28-40b1-b792-d3041e3e17d3) |
| **Render** | Staff/Principal Design Systems Lead | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $218k–$307k | Remote | [Apply](https://jobs.ashbyhq.com/render/05215536-110a-4c96-a03f-a4568c2176dc) |
| **Parameter** | Technical Content Creator (Security) | `Early Builder (Team 14)` | Winter 2026 (Y Combinator) | 14 | $120k–$170k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/parameter/719aad87-2787-43ae-9ed0-3260b8b6c8e3) |
| **Pocket** | Founding Account Executive | `Exact Founding Title` | Winter 2026 (Y Combinator) | 35 | $100k–$250k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/pocket/d4f2f5e9-d96b-489d-a641-227169d5b321) |
| **Pocket** | Founding Account Manager | `Exact Founding Title` | Winter 2026 (Y Combinator) | 35 | $100k–$200k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/pocket/c2453e39-8e17-4f09-9329-30d497c015ec) |
| **Pocket** | Founding Content Creator | `Exact Founding Title` | Winter 2026 (Y Combinator) | 35 | $120k–$160k | Onsite | [Apply](https://jobs.ashbyhq.com/pocket/363e7a15-cbac-4388-95bf-2b96e6134b12) |
| **Pocket** | Founding Growth Marketer, B2B | `Exact Founding Title` | Winter 2026 (Y Combinator) | 35 | $150k–$200k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/pocket/75eb72cc-996e-4851-a776-a4e7b85c6e21) |
| **Autumn** | Founding Engineering Lead | `Exact Founding Title` | Winter 2026 (Y Combinator) | 4 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/autumn/2a0dc8a3-69e9-4dcc-9d68-6b18225ef269) |

*Showing 30 of 1520 live startup roles. Explore all roles, OSS Backdoors, Funding RSS, & Equity Red-Flag Simulator in the [Live Web Portal](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/) or [`Startup_Jobs.csv`](Startup_Jobs.csv).*
<!-- RADAR_TABLE:END -->
