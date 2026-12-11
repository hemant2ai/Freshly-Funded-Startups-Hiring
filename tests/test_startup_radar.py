import tempfile
import unittest
from pathlib import Path

import filter as radar_filter
import issue_ingest
import link_checker
import notify_webhooks
import sync_startups
import updater


class TestStartupRadar(unittest.TestCase):
    def test_classifiers_and_comp_extraction(self) -> None:
        self.assertEqual(sync_startups.classify_size_tier(6), "True Founding (1–10)")
        self.assertEqual(sync_startups.classify_size_tier(22), "Early Seed (11–30)")
        self.assertEqual(sync_startups.classify_size_tier(70), "Series A/B (31–100)")

        self.assertEqual(sync_startups.classify_role_track("Founding Engineer (0 to 1)"), "Founding Engineer")
        self.assertEqual(sync_startups.classify_role_track("Applied AI / LLM Agent Engineer"), "AI / ML & Agents")
        self.assertEqual(sync_startups.classify_role_track("Distributed Systems Rust Engineer"), "Systems & Infra")
        self.assertEqual(sync_startups.classify_role_track("Founding Recruiter"), "Operations & People")
        self.assertEqual(sync_startups.classify_role_track("Founding Business Operations"), "Operations & People")
        self.assertEqual(sync_startups.classify_role_track("Founding Underwriter"), "Operations & People")
        self.assertEqual(sync_startups.classify_role_track("Founding Account Manager"), "GTM & Growth")
        self.assertEqual(sync_startups.classify_role_track("Platform Partnerships Lead"), "GTM & Growth")
        self.assertEqual(sync_startups.classify_role_track("Brand Designer"), "Design & UX")

        self.assertEqual(
            sync_startups.extract_comp("Equity included", {"summaryComponents": [{"compensationType": "Salary", "minValue": 0, "maxValue": 280000, "currencyCode": "USD"}]}),
            "Up to $280k + Equity",
        )

        self.assertTrue(sync_startups.is_effective_founding({"Role Track": "Systems & Infra", "Team Size": "8"}))
        self.assertFalse(sync_startups.is_effective_founding({"Role Track": "Systems & Infra", "Team Size": "50"}))
        self.assertFalse(sync_startups.is_effective_founding({"Role Track": "Operations & People", "Team Size": "5"}))
        self.assertFalse(sync_startups.is_effective_founding({"Role Track": "GTM & Growth", "Team Size": "5"}))
        self.assertEqual(sync_startups.extract_funding_company_hint("OrbitDB raises $8M Seed led by Accel"), "OrbitDB")
        self.assertEqual(sync_startups.extract_funding_amount_stage("OrbitDB raises $12.5M Series A led by Sequoia"), ("$12.5M", "Series A"))

        self.assertEqual(sync_startups.extract_comp("Base salary $180,000 - $230,000 plus meaningful equity."), "$180k–$230k + Equity")
        self.assertEqual(sync_startups.extract_comp("We offer a $2,000 home office stipend."), "")
        self.assertEqual(updater.parse_min_salary_k("$180k–$230k + Equity"), 180)

        mode, geo = sync_startups.infer_work_mode_geo("Anywhere", "", is_remote=True)
        self.assertEqual(mode, "Remote")
        self.assertEqual(geo, "Worldwide / Anywhere")
        mode_us, geo_us = sync_startups.infer_work_mode_geo("Remote (US)", "Must be eligible to work in the United States.")
        self.assertEqual(mode_us, "Remote")
        self.assertEqual(geo_us, "US Work Auth Only")

    def test_mocked_sync_filter_rss_links_and_ingest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            sources = tdir / "sources.json"
            sources.write_text(
                '{"ashby_boards":[{"slug":"e2b","organization":"E2B","vc_backers":"YC","stage":"Seed","batch":"YC W24","team_size":12,"github_repo":"https://github.com/e2b-dev/e2b"}],'
                '"greenhouse_boards":[{"slug":"vercel","organization":"Vercel","vc_backers":"Accel","stage":"Series C","batch":"Accel","team_size":95}],'
                '"yc_oss":{"enabled":true,"hiring_url":"https://yc.test/hiring.json","batches_include":["2026"],"max_team_size":50,"probe_ats_limit":5,"probe_team_size_cap":30},'
                '"hn_hiring":{"enabled":true,"search_url":"https://hn.test/search","item_url_template":"https://hn.test/item/{id}","max_items":5},'
                '"funding_rss":[{"name":"TC","url":"https://rss.test/vc","region":"US"}]}',
                encoding="utf-8",
            )

            def fake_json(url: str):
                if "ashbyhq.com" in url and "e2b" in url:
                    return {"jobs": [{"title": "Software Engineer", "jobUrl": "https://jobs.ashbyhq.com/e2b/1", "location": "Remote", "isRemote": True, "publishedAt": "2026-11-28", "descriptionPlain": "Salary $170k - $220k + equity."}]}
                if "greenhouse" in url and "vercel" in url:
                    return {"jobs": [{"title": "AI SDK Engineer", "absolute_url": "https://vercel.com/jobs/2", "location": {"name": "Remote, US"}, "updated_at": "2026-11-27", "content": "Authorized to work in the United States."}]}
                if "yc.test" in url:
                    return [{"id": 1, "name": "NanoAI", "slug": "nanoai", "batch": "Winter 2026", "team_size": 4, "stage": "Early", "industries": ["AI"], "one_liner": "Agentic infra", "website": "https://nanoai.dev", "launched_at": 1795800000}]
                if "greenhouse" in url and "nanoai" in url:
                    return {"jobs": [{"title": "Founding AI Engineer", "absolute_url": "https://boards.greenhouse.io/nanoai/jobs/9", "location": {"name": "Anywhere"}, "updated_at": "2026-11-29"}]}
                if "hn.test/search" in url:
                    return {"hits": [{"objectID": "999", "title": "Ask HN: Who is hiring? (November 2026)"}]}
                if "hn.test/item" in url:
                    return {"children": [{"id": 1001, "author": "cto_alice", "text": "NanoAI (YC W26) | Founding Engineer | Remote | founders@nanoai.dev", "created_at": "2026-11-20"}]}
                raise ValueError("not found")

            def fake_text(url: str):
                return '<?xml version="1.0"?><rss><channel><item><title>Acme AI raises $8M Seed led by Sequoia</title><link>https://techcrunch.com/acme-seed</link><pubDate>2026-11-28</pubDate></item></channel></rss>'

            res = sync_startups.sync_all_startups(sources, fetch_json=fake_json, fetch_text=fake_text)
            self.assertEqual(len(res["jobs"]), 3)
            self.assertEqual(len(res["hn_threads"]), 1)
            self.assertEqual(len(res["funding_news"]), 1)

            builders = radar_filter.filter_jobs(res["jobs"], founding_builder=True)
            self.assertEqual(len(builders), 2)
            oss_jobs = radar_filter.filter_jobs(res["jobs"], oss_only=True)
            self.assertEqual(len(oss_jobs), 1)
            anywhere = radar_filter.filter_jobs(res["jobs"], anywhere_only=True)
            self.assertEqual(len(anywhere), 2)

            digest = notify_webhooks.build_digest(
                {
                    "as_of_date": "2026-11-29",
                    "total_startups": 3,
                    "total_jobs": 3,
                    "founding_count": 2,
                    "jobs": [{**j, "is_founding_builder": sync_startups.is_effective_founding(j), "salary_min_k": 170} for j in res["jobs"]],
                    "funding_news": res["funding_news"],
                }
            )
            self.assertIn("E2B", digest)

            rss_p = tdir / "feed.xml"
            updater.generate_rss_feed(res["jobs"], rss_path=rss_p)
            self.assertIn("NanoAI", rss_p.read_text(encoding="utf-8"))

            lh = link_checker.check_links_health(
                ["https://e2b.dev", "https://dead.invalid/404"],
                tdir / "link_health.json",
                probe_fn=lambda u, t: {"status": "ok" if "e2b" in u else "broken", "code": 200 if "e2b" in u else 404},
            )
            self.assertEqual(lh["summary"]["ok"], 1)
            self.assertEqual(lh["summary"]["broken"], 1)

            csv_p = tdir / "Startups_Directory.csv"
            added = issue_ingest.ingest_startup_submission(
                "### Startup Name\nOrbitDB\n\n### Batch / Funding Round\nSeed ($4M)\n\n"
                "### VC / Accelerator Backers\nAccel\n\n### Team Size (approx.)\n7\n\n"
                "### One-Liner (What They Build)\nServerless edge vector DB\n\n"
                "### Official Careers / ATS Link (https://...)\nhttps://jobs.ashbyhq.com/orbitdb\n",
                csv_path=csv_p,
            )
            self.assertEqual(added["Size Tier"], "True Founding (1–10)")
            with self.assertRaises(ValueError):
                issue_ingest.ingest_startup_submission("### Startup Name\nOrbitDB\n\n### Official Careers / ATS Link (https://...)\nhttps://jobs.ashbyhq.com/orbitdb\n", csv_path=csv_p)

    def test_generated_csv_schemas_when_present(self) -> None:
        if updater.STARTUPS_CSV.exists():
            rows = updater.load_csv(updater.STARTUPS_CSV)
            self.assertGreater(len(rows), 20)
        if updater.JOBS_CSV.exists():
            jrows = updater.load_csv(updater.JOBS_CSV)
            self.assertGreater(len(jrows), 20)


if __name__ == "__main__":
    unittest.main()
