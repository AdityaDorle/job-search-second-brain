"""Regression tests for repeat imports, refresh failure and handoff to the tracker."""
import tempfile
import unittest
from pathlib import Path

from discovery import Inbox, eligibility_notes, evidence, identity, parse_board, priority, refresh_start
from tracker import Database, JOBS, SETTINGS


def posting(**changes):
    raw = {"title":"Junior Data Scientist", "jobUrl":"https://jobs.example.test/123",
           "location":"Bengaluru","descriptionPlain":"New graduates. Python and SQL.",
           "publishedAt":"2026-12-10T10:30:00Z","isListed":True}
    return {**raw,**changes}


class ExperienceTests(unittest.TestCase):
    def test_range_starts_at_the_lower_bound(self):
        for phrase in (
            "1 - 3 years of relevant Machine Learning experience",
            "2 to 7 years of hands-on ML engineering experience",
            "2–5 years in data science or a related field",
            "3—6 yrs in applied AI",
            "4+ years in ML engineering",
            "At least 2–3 years of research experience",
            "1 year of experience",
        ):
            with self.subTest(phrase=phrase):
                self.assertEqual(evidence("Junior AI Engineer", phrase),
                                 ("Check experience", phrase))

    def test_zero_minimum_is_not_the_upper_bound(self):
        for phrase in ("0-2 years of experience", "0 to 3 years in data science",
                       "0 – 1 yr of experience"):
            with self.subTest(phrase=phrase):
                self.assertEqual(evidence("AI Engineer", phrase)[0], "Early-career signal")

    def test_second_requirement_still_needs_review(self):
        text = "0–2 years of experience. At least 1 year in data science."
        self.assertEqual(evidence("AI Engineer", text),
                         ("Check experience", "At least 1 year in data science"))

    def test_separate_sentences_do_not_form_a_requirement(self):
        text = "Our team doubled in 3 years. Experience is optional."
        self.assertEqual(evidence("Junior Data Analyst", text)[0], "Early-career signal")


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Database(Path(self.temp.name)/"test.sqlite3")
        self.addCleanup(self.store.db.close)
        self.inbox = Inbox(self.store)
        self.board = next(b for b in self.inbox.boards() if b["provider"]=="Ashby")

    def refresh(self,entries):
        count, matches = parse_board(self.board,{"jobs":entries})
        return self.inbox.finish(self.board["id"],refresh_start(),count,matches)

    def test_refresh_failure_absence_reappearance(self):
        self.assertEqual(self.refresh([posting()]),1)
        self.assertEqual(self.refresh([posting()]),0)
        self.inbox.finish(self.board["id"],refresh_start(),error="network offline")
        self.assertTrue(self.inbox.leads()[0]["available"])
        self.refresh([])
        self.assertFalse(self.inbox.leads()[0]["available"])
        with self.assertRaises(ValueError): self.inbox.promote(self.inbox.leads()[0]["id"])
        self.assertEqual(self.refresh([posting()]),0)
        self.assertTrue(self.inbox.leads()[0]["available"])

    def test_stale_response_and_tracking(self):
        old = refresh_start()
        self.refresh([posting()])
        self.inbox.finish(self.board["id"],old,0,[])
        item = self.inbox.leads()[0]
        self.assertTrue(item["available"])
        record = self.inbox.promote(item["id"])
        job = self.store.snapshot()[JOBS][0]
        self.assertEqual(job["Competition score (1–5)"],"")
        job["Next action"]="Contact recruiter"
        self.store.save(JOBS,job,record,job["_version"])
        self.refresh([posting(descriptionPlain="New qualification")])
        self.assertEqual(self.inbox.promote(item["id"]),record)
        self.assertEqual(self.store.snapshot()[JOBS][0]["Next action"],"Contact recruiter")

    def test_market_title_and_link_rules(self):
        self.refresh([posting(),posting(title="Enterprise Sales, AI"),posting(location="Austin"),
                      posting(isListed=False)])
        self.assertEqual(len(self.inbox.leads()),1)
        self.assertEqual(identity("https://x.test/jobs?a=4&utm_source=board#top"),"https://x.test/jobs?a=4")
        self.assertNotEqual(identity("https://x.test/job?id=3"),identity("https://x.test/job?id=4"))
        data=self.inbox.leads()[0]["job"].copy()
        data["URL"]+="?utm_source=other"
        with self.assertRaises(ValueError): self.inbox.capture(data)

    def test_greenhouse_preserves_unknowns_and_evidence(self):
        board={"company":"Test","provider":"Greenhouse"}
        count,leads=parse_board(board,{"jobs":[{"title":"Graduate AI Engineer (Emirati National)",
            "location":{"name":"Dubai"},"absolute_url":"https://jobs.example.test/8",
            "content":"&lt;p&gt;New graduates. SQL.&lt;/p&gt;","updated_at":"2026-12-11"}]})
        self.assertEqual(count,1)
        self.assertEqual(leads[0]["Date posted"],"")
        self.assertEqual(leads[0]["Job description"],"New graduates. SQL.")
        self.assertTrue(eligibility_notes(leads[0]))
        self.assertEqual(evidence("Junior Data Analyst","3+ years of experience required")[0],"Check experience")
        self.assertLess(priority(leads[0],SETTINGS), priority({**leads[0],"Role":"Senior AI Engineer"},SETTINGS))

    def test_manual_capture_and_duplicate_pipeline(self):
        _,matches=parse_board(self.board,{"jobs":[posting()]})
        data=matches[0]
        self.inbox.capture(data)
        tracked=self.store.save(JOBS,{**data,"URL":data["URL"]+"?utm_source=x","Status":"Applied"})
        item=self.inbox.leads()[0]
        self.assertTrue(item["tracked"])
        self.assertEqual(self.inbox.promote(item["id"]),tracked)
        self.inbox.dismiss(item["id"])
        self.refresh([posting()])
        self.assertTrue(self.inbox.leads()[0]["dismissed"])


if __name__=="__main__":
    unittest.main()
