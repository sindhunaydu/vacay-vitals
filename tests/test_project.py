"""Offline checks for release metadata, trip examples and documentation."""

from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from html.parser import HTMLParser
import json
import re
import unittest
from urllib.parse import urlsplit

from tools.build import ROOT, SOURCE


MODES = {"standard", "quick", "compare", "discover", "budget", "visa", "checklist", "best-time"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.modes = []
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if "id" in fields:
            self.ids.append(fields["id"])
        if tag == "input" and fields.get("name") == "mode":
            self.modes.append(fields["value"])
        if tag in {"a", "img", "link"}:
            self.links.append(fields.get("href") or fields.get("src"))


class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        cls.site = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        cls.page = Page()
        cls.page.feed(cls.site)
        cls.cases = json.loads((ROOT / "tests/cases.json").read_text(encoding="utf-8"))
        cls.guide = (ROOT / "tests/scenarios.md").read_text(encoding="utf-8")
        cls.examples = (ROOT / "docs/examples.md").read_text(encoding="utf-8")

    def test_release_version(self):
        self.assertRegex((ROOT / "VERSION").read_text().strip(), r"^\d+\.\d+\.\d+$")
        self.assertIn("vacay-vitals.zip", (ROOT / "RELEASE.md").read_text(encoding="utf-8"))

    def test_modes_agree_across_surfaces(self):
        skill_modes = re.findall(r"^\| ([a-z][a-z-]*) \|", self.skill, re.M)
        self.assertCountEqual(skill_modes, MODES)
        self.assertCountEqual(self.page.modes, MODES)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for mode in MODES:
            self.assertIn(f"| **{mode}** |", readme)
            self.assertRegex(self.site, rf'(?m)^\s*"?{mode}"?:\s+')

    def test_evidence_labels(self):
        for label in ("Official", "Estimate", "Unverified", "Conflict"):
            self.assertIn(f"| {label} |", self.skill)
            self.assertIn(f"**{label}**", self.guide)

    def test_scored_prompts(self):
        seen = set()
        for case in self.cases:
            self.assertEqual(set(case), {"id", "mode", "prompt", "expect", "avoid"})
            self.assertRegex(case["id"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertNotIn(case["id"], seen)
            seen.add(case["id"])
            self.assertTrue(case["prompt"].strip())
            self.assertIn(case["mode"], MODES)
            for field in ("expect", "avoid"):
                self.assertIsInstance(case[field], list)
                self.assertTrue(case[field])
                self.assertTrue(all(isinstance(s, str) and s.strip() for s in case[field]))
        counts = Counter(c["mode"] for c in self.cases)
        self.assertTrue(all(counts[m] >= 3 for m in MODES))
        self.assertIn(f"{len(seen)} fictional prompts", self.guide)

    def test_passport_regressions(self):
        cases = {c["id"]: c for c in self.cases}
        for case_id in ("air-vs-land", "status-vs-stamp", "transit-two-passports",
                        "conflicting-proofs", "untrusted-source"):
            self.assertEqual(cases[case_id]["mode"], "visa")
        self.assertEqual(cases["two-passport-comparison"]["mode"], "compare")
        self.assertEqual(cases["offline-residence"]["mode"], "standard")

    def test_budget_examples_reconcile(self):
        chicago = 2 * 350 + 4 * 150 + 2 * 5 * 45 + 120
        for doc in (self.guide, self.examples):
            for amount in (chicago, chicago // 2, 2000 - chicago):
                self.assertIn(f"{amount:,}", doc)
        eur = 2 * 3 * 100 + 3 * 4 * 30 + 240
        usd = Decimal("1.10") * eur
        self.assertIn(f"EUR {eur:,} × 1.10 = USD {usd:,.0f}", self.guide)
        porto = 2 * 180 + 4 * 125 + 2 * 5 * 45
        lisbon = 2 * 140 + 4 * 150 + 2 * 5 * 45
        for total in (porto, lisbon):
            self.assertIn(f"**{total:,}**", self.examples)
        self.assertIn(f"below EUR {150 - (lisbon - porto) // 4}", self.examples)

    def test_date_shift_examples(self):
        for month, day, label in ((3, 23, "April"), (12, 22, "January")):
            begin = date(2027, month, day) + timedelta(days=14)
            end = begin + timedelta(days=6)
            window = f"{begin.day}–{end.day} {label}"
            self.assertIn(window, self.guide)
            if month == 12:
                self.assertIn(f"{window} {end.year}", self.examples)

    def test_country_directory(self):
        directory = SOURCE / "references/sources.md"
        self.assertIn("(references/sources.md)", self.skill)
        rows = [line for line in directory.read_text(encoding="utf-8").splitlines()
                if line.startswith("| ")][2:]
        self.assertGreaterEqual(len(rows), 20)
        self.assertEqual(len({row.split("|")[1] for row in rows}), len(rows))
        for row in rows:
            for cell in row.split("|")[2:4]:
                self.assertRegex(cell, r"\(https://[^ )]+\)")

    def test_project_links(self):
        for doc in ROOT.rglob("*.md"):
            if ".git" in doc.parts:
                continue
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not urlsplit(link).scheme:
                    self.assertTrue((doc.parent / urlsplit(link).path).exists(), (doc, link))
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        for link in self.page.links:
            if link.startswith("#"):
                self.assertIn(link[1:], self.page.ids)
            elif not urlsplit(link).scheme:
                self.assertTrue((ROOT / "docs" / link).exists(), link)
        self.assertIn("https://github.com/sindhunaydu/vacay-vitals/raw/refs/heads/main/dist/vacay-vitals.zip",
                      self.page.links)

    def test_brand_consistency(self):
        logo = (SOURCE / "assets/logo.png").read_bytes()
        self.assertTrue(logo.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(logo, (ROOT / "docs/logo.png").read_bytes())
        self.assertIn("./assets/logo.png", (SOURCE / "agents/openai.yaml").read_text())
