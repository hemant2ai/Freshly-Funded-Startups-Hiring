# Contributing to Freshly-Funded-Startups-Hiring

Want to add a recently funded Seed / Series A startup (or YC / a16z / Sequoia / Accel / Peak XV portfolio company) that is actively hiring?

1. **GitHub Issue Form (Automated):** Open a new issue using the **Suggest a Freshly-Funded Startup** template with an official `https://` careers / Ashby / Greenhouse URL.
2. **Pull Request:** Add its ATS slug to `sources.json` and run `python updater.py --no-sync` + `python -m unittest discover -s tests -v`.
