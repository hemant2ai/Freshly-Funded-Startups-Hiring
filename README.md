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
- **Last Auto-Sync:** `2026-11-29T13:43:35Z`
- **Tracked Fresh Startups Hiring:** `466` startups (**426** lean teams ≤30 people)
- **Live Startup Openings:** `1352` active roles (**7** Founding Engineer • **679** with salary disclosed)
- **Role Tracks:** Generalist / Ops (`687`), GTM & Growth (`319`), Systems & Infra (`167`), Product & Full-Stack (`106`), AI / ML & Agents (`66`)
- **Team Size Tiers:** Series A/B (31–100) (`1234`), Early Seed (11–30) (`74`), True Founding (1–10) (`44`)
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

  # Find Founding Engineer roles at teams <= 30 people
  python filter.py --role Founding --max-team 30

  # Find Worldwide / Anywhere roles backed by YC
  python filter.py --vc YC --anywhere

  # Run unit tests
  python -m unittest discover -s tests -v
  ```

---

## Latest Open Startup Roles (Auto-Updated)

<!-- RADAR_TABLE:START -->
| Startup | Role | Track | Batch / Backers | Team | Comp / Equity | Mode | Apply |
|---|---|---|---|---:|---|---|---|
| **Firecrawl (Mendable)** | Founding Security Engineer | `Founding Engineer` | YC (Y Combinator / Nexus) | 15 | $241k–$266k + Equity | Remote | [Apply](https://jobs.ashbyhq.com/firecrawl/08461a33-1f61-4418-8f7c-fcafbb62e834) |
| **Klarify** | Founding Product Manager | `Founding Engineer` | Spring 2026 (Y Combinator) | 3 | $150k–$200k + Equity | Remote | [Apply](https://jobs.ashbyhq.com/klarify/f39656b9-75b3-4b62-a99b-7caa2d650d17) |
| **Cognition (Devin)** | Founding Recruiting Operations Coordinator - APJ | `Founding Engineer` | Series A (Founders Fund / Khosla) | 45 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/cognition/02a11025-60b3-4c06-8bb5-c6c34ddaa878) |
| **Cognition (Devin)** | Founding GTM Recruiter - Japan | `Founding Engineer` | Series A (Founders Fund / Khosla) | 45 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/cognition/44f70079-6740-42e5-b683-be748fd2f23a) |
| **Composio** | Founding BDR | `Founding Engineer` | Seed (Elevation / Lightspeed) | 28 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/composio/dd954895-f921-4aeb-b281-8514b1a2516e) |
| **Composio** | Founding Customer Success Manager | `Founding Engineer` | Seed (Elevation / Lightspeed) | 28 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/composio/0fb566df-a97a-407f-aac6-62433859b719) |
| **Composio** | Founding Talent Architect | `Founding Engineer` | Seed (Elevation / Lightspeed) | 28 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/composio/45ecceb2-03c3-4b9e-99eb-7c50b3d1c401) |
| **ElevenLabs** | B2B Marketing - France | `GTM & Growth` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/ec95ed66-4bf5-4821-bc69-96e0b1b54c16) |
| **Harvey** | Associate Commercial Counsel | `Generalist / Ops` | Series B (Sequoia / OpenAI) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/harvey/95d7c087-8283-4e17-937d-2ee363ec95ef) |
| **Cognition (Devin)** | Regional Sales Director - Enterprise Australia | `GTM & Growth` | Series A (Founders Fund / Khosla) | 45 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/cognition/d5268384-d994-46aa-ac20-e1aee1ffa550) |
| **Cognition (Devin)** | Regional Sales Director - Thailand | `GTM & Growth` | Series A (Founders Fund / Khosla) | 45 | $180k–$220k | Onsite | [Apply](https://jobs.ashbyhq.com/cognition/dcb48772-f652-4bde-b215-e06bdd4775c3) |
| **Cognition (Devin)** | Regional Sales Director - South East Asia | `GTM & Growth` | Series A (Founders Fund / Khosla) | 45 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/cognition/8dd3718a-ac33-4292-ada9-e9b82351b6eb) |
| **Cognition (Devin)** | Regional Sales Director - Digital Native | `GTM & Growth` | Series A (Founders Fund / Khosla) | 45 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/cognition/e36cb07d-a3ea-4468-9ccd-c9e3d913f981) |
| **ElevenLabs** | Workplace Experience - New York | `Generalist / Ops` | Series B (a16z / Sequoia) | 95 | Seed Equity | Onsite | [Apply](https://jobs.ashbyhq.com/ElevenLabs/d2443707-b19e-49c2-b2ec-de0c4c889089) |
| **ElevenLabs** | Developer Advocate | `GTM & Growth` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/969bbf7d-037c-4965-812e-442105ce58c1) |
| **ElevenLabs** | Company Operations Lead | `Generalist / Ops` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/4aaebda4-53be-424c-8246-cde77ff853bb) |
| **Grafana Labs** | Enterprise Account Executive, Acquisition \| New York \| Remote | `GTM & Growth` | Sequoia (Lightspeed / Sequoia) | 95 | $280k–$310k + Equity | Remote | [Apply](https://job-boards.greenhouse.io/grafanalabs/jobs/6240857004) |
| **Grafana Labs** | Senior Backend Software Engineer - Loki \| NASA \| Remote | `Systems & Infra` | Sequoia (Lightspeed / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://job-boards.greenhouse.io/grafanalabs/jobs/6229352004) |
| **Grafana Labs** | Senior Backend Software Engineer - Loki \| US \| Remote | `Systems & Infra` | Sequoia (Lightspeed / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://job-boards.greenhouse.io/grafanalabs/jobs/6229350004) |
| **Harvey** | Strategic Account Executive, DACH | `GTM & Growth` | Series B (Sequoia / OpenAI) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/harvey/c34ee114-fd2d-4507-9888-711397e037bd) |
| **PostHog** | Site Reliability Engineer (US - Pacific/mountain time) | `Generalist / Ops` | YC W20 (Y Combinator / GV) | 65 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/PostHog/1464036f-94d5-4dbd-aef8-fe99246a26d4) |
| **Supabase** | Platform Engineer - Database | `Systems & Infra` | YC S20 (Y Combinator / Coatue / Peak XV) | 95 | Equity Disclosed | Remote | [Apply](https://jobs.ashbyhq.com/supabase/e1880633-5d58-4f38-833e-1bdef24d0bf9) |
| **ElevenLabs** | Sales Development - UK/I | `GTM & Growth` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/ab51c926-63fe-43ff-b7f1-7859e6032b12) |
| **ElevenLabs** | Field Marketing Manager, Digital Natives | `GTM & Growth` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/73818bfa-8a36-4b28-b250-5acaf72e099e) |
| **ElevenLabs** | Product Marketing - Agents | `AI / ML & Agents` | Series B (a16z / Sequoia) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/ElevenLabs/945abd50-09e6-4adb-b59b-0f0d17b9d507) |
| **Harvey** | Customer Success Leader, Singapore | `Generalist / Ops` | Series B (Sequoia / OpenAI) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/harvey/0078cf37-4076-47ac-acaa-37a83334b43c) |
| **Harvey** | Head of Commercial & SMB, APAC | `Generalist / Ops` | Series B (Sequoia / OpenAI) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/harvey/eaa58e64-f64e-4c80-850f-c0bb9972a90b) |
| **Harvey** | Legal Engineer, Custom Solutions | `GTM & Growth` | Series B (Sequoia / OpenAI) | 95 | Seed Equity | Remote | [Apply](https://jobs.ashbyhq.com/harvey/acfe78ba-48f7-4668-b990-44c39f95a8c0) |
| **Modal Labs** | Customer Engineer | `Generalist / Ops` | Series A/B (Redpoint / Amplify) | 45 | $150k–$200k | Onsite | [Apply](https://jobs.ashbyhq.com/modal/44b57790-528e-4f97-8613-03564316be8a) |
| **E2B** | Business Analytics Engineer | `Generalist / Ops` | YC (Y Combinator / Angels) | 12 | $200k–$250k | Onsite | [Apply](https://jobs.ashbyhq.com/e2b/825c8398-7d2f-4614-85c9-1fdc6e86b06b) |

*Showing 30 of 1352 live startup roles. Explore all roles, Funding RSS, & Equity Red-Flag Simulator in the [Live Web Portal](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/) or [`Startup_Jobs.csv`](Startup_Jobs.csv).*
<!-- RADAR_TABLE:END -->
