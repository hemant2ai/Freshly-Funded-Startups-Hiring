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
- **Last Auto-Sync:** `2026-12-10T11:59:05Z`
- **Tracked Fresh Startups Hiring:** `466` startups (**426** lean teams ≤30 people)
- **Live Startup Openings:** `1607` active roles (**147** Effective Founding / Team ≤15 Eng • **801** with salary disclosed)
- **Role Tracks:** Generalist / Ops (`505`), GTM & Growth (`413`), Operations & People (`197`), Systems & Infra (`192`), Product & Full-Stack (`132`)
- **Team Size Tiers:** Series A/B (31–100) (`1151`), True Founding (1–10) (`290`), Early Seed (11–30) (`134`), Seed / Early (`32`)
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
| **Hypercubic** | Founding Software Engineer (Backend) - Intern | `Exact Founding Title` | Fall 2025 (Y Combinator) | 7 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/hypercubic/3eccd189-8e95-4279-abf5-b790534fca2f) |
| **Amboras** | Founding AI Engineer | `Exact Founding Title` | Spring 2026 (Y Combinator) | 3 | $200k–$400k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/amboras/79f6e872-09ed-40b4-bd09-cd481d5b4f1c) |
| **E2B** | Backend Product Software Engineer - San Francisco | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $175k–$350k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/96b26fcc-daa1-4311-9ae2-a38426119dfa) |
| **Render** | Software Engineer, Build Performance | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $173k–$250k | Remote | [Apply](https://jobs.ashbyhq.com/render/73de6dd2-1c55-4061-ae71-275e6dead00d) |
| **Lapel** | Backend Engineer, Primitives | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/27f7ad54-00cd-46d1-b6d3-21d3a1cd974e) |
| **Lapel** | Backend Engineer, Core Platform | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/816f75ac-0b96-4fb6-b477-71ab23c708fb) |
| **Lapel** | Backend Engineer, Agents | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/6465f8a0-9b13-4027-9b96-ec6c86b29c10) |
| **Lapel** | Backend Engineer, Generalist | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/0ecdf39e-f040-45b3-988b-be1b9f3ff414) |
| **Lapel** | Design Engineer | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/926ec5bd-8772-42fa-94f4-8ec45e8aeaa6) |
| **Lapel** | Product Engineer | `Early Builder (Team 14)` | Spring 2025 (Y Combinator) | 14 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/lapel/b213d089-85db-422a-8c67-0116f619950a) |
| **E2B** | Security Engineer | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $130k–$220k | Remote | [Apply](https://jobs.ashbyhq.com/e2b/c4743f3a-333a-4d6c-8c50-0378f3bb7dac) |
| **E2B** | Backend SWE – Enterprise | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $175k–$350k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/ad6febd3-7e17-403a-9449-fef78a8bb163) |
| **Revion** | Founding Engineer | `Exact Founding Title` | Winter 2026 (Y Combinator) | 10 | $150k–$275k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/revion/c8caf99b-c916-4754-83d0-0aafb9de62e2) |
| **Frontier Computing** | Founding Senior/Staff Voice AI Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | $180k–$300k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/frontier/cc34ac2b-e325-4b22-84f1-1d31293e4f32) |
| **Frontier Computing** | Founding Senior/Staff Android Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | $140k–$230k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/frontier/75fb486a-52d9-4239-9d73-cda15807eafb) |
| **Frontier Computing** | Founding Senior/Staff Hardware/Firmware Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | $130k–$220k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/frontier/7fcba6b9-6510-4b87-a51b-91217e9cb5f6) |
| **Frontier Computing** | Founding Senior/Staff Full Stack Software Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | $160k–$260k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/frontier/b91fd540-28cc-4f91-9d66-a09e6f8edd72) |
| **Frontier Computing** | Founding Sr./Staff AI/ML Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | $180k–$300k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/frontier/9428ff55-3ef2-46da-a43c-32686dc26da8) |
| **Render** | Software Engineer, Cloud Infrastructure | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $230k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/a22230e6-803d-4e2e-82f8-ff5f500cdc3d) |
| **Cosmic Robotics** | Robotics Software Engineer - Core/System | `Early Builder (Team 8)` | Summer 2026 (Y Combinator) | 8 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/cosmic-robotics/f3fd6f58-3ded-4858-b881-c16f0b14ab60) |
| **Render** | Software Engineer, Platform Security (All Levels) | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $170k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/566c3a20-bfc3-4ba0-a6f4-d378e05a5525) |
| **Parameter** | Member of Technical Staff, Engineering | `Early Builder (Team 14)` | Winter 2026 (Y Combinator) | 14 | $200k–$300k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/parameter/571cfba3-938d-42fa-815e-8743b5dfa2c6) |
| **Praxis Robotics** | Founding Operations Lead | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/praxisrobotics/0223884e-dc56-4fb0-ac31-df8f9c7dec8d) |
| **Render** | Software Engineer, Application Security (all levels) | `Early Builder (Team 3)` | Winter 2027 (Y Combinator) | 3 | $170k–$290k | Remote | [Apply](https://jobs.ashbyhq.com/render/9c7e862a-c9fe-48a8-aaf8-26f8e25c66f5) |
| **Praxis Robotics** | Founding Robotics Perception Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/praxisrobotics/e5e43fe8-eecb-4760-8d80-a63a68b873c2) |
| **Praxis Robotics** | Founding Engineering Lead, Data Platform | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/praxisrobotics/37314868-3ecd-469f-a1e7-e41d8e652485) |
| **Praxis Robotics** | Founding Member of Technical Staff, Product Engineer | `Exact Founding Title` | Summer 2026 (Y Combinator) | 3 | Equity Disclosed | Onsite | [Apply](https://jobs.ashbyhq.com/praxisrobotics/53be4334-271d-4437-b774-db1b648b345f) |
| **Reacher** | Product Lead, Brand Platform | `Early Builder (Team 10)` | Summer 2025 (Y Combinator) | 10 | $135k–$165k + Equity | Remote | [Apply](https://jobs.ashbyhq.com/reacher/fa27c9e9-5e48-4a94-819e-493b1b4e13b1) |
| **E2B** | Site Reliability Engineer - Platform | `Early Builder (Team 12)` | YC (Y Combinator / Angels) | 12 | $250k–$350k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/2a86d352-77a2-4b32-9b36-7a0cef76262f) |
| **AgentMail** | Founding Strategy & Operations Lead | `Exact Founding Title` | Summer 2025 (Y Combinator) | 10 | $110k–$175k + Equity | Onsite | [Apply](https://jobs.ashbyhq.com/AgentMail/6eec5550-db2b-4d8a-ad58-63a5891f1626) |

*Showing 30 of 1607 live startup roles. Explore all roles, OSS Backdoors, Funding RSS, & Equity Red-Flag Simulator in the [Live Web Portal](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/) or [`Startup_Jobs.csv`](Startup_Jobs.csv).*
<!-- RADAR_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
