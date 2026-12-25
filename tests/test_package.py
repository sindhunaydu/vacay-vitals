"""Check this project's minimal metadata format and its published install archive."""

import io
import re
import unittest
from zipfile import ZipFile

from tools.build import NAME, OUTPUT, ROOT, SOURCE, build


class PackageTests(unittest.TestCase):
    def test_portable_frontmatter(self):
        # Keep simple, one-line YAML scalars so pasting the file also works.
        text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        header = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", text)
        self.assertIsNotNone(header)
        self.assertEqual(header[1], SOURCE.name)
        self.assertEqual(header[1], NAME)
        self.assertLessEqual(len(header[1]), 64)
        self.assertRegex(NAME, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertTrue(header[2].strip())
        self.assertLessEqual(len(header[2]), 1024)
        self.assertNotRegex(header[2], r"[<>]|: | #")
        self.assertNotIn("TODO", text)

    def test_seven_topics(self):
        text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^(\d+)\. \*\*(.*?)\*\*", text, re.M), [
            ("1", "Entry and visas"),
            ("2", "Temperatures"),
            ("3", "Seasonal hazards"),
            ("4", "Elevation and air quality"),
            ("5", "Vaccines and medication"),
            ("6", "Places to visit"),
            ("7", "Local food"),
        ])

    def test_command_and_download(self):
        ui = (SOURCE / "agents/openai.yaml").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"${NAME} ", ui)
        self.assertIn(f"@{NAME} ", readme)
        self.assertIn(f"dist/{NAME}.zip", readme)

    def test_install_contents(self):
        with ZipFile(io.BytesIO(build())) as archive:
            self.assertIsNone(archive.testzip())
            expected = {
                f"{NAME}/SKILL.md": SOURCE / "SKILL.md",
                f"{NAME}/agents/openai.yaml": SOURCE / "agents/openai.yaml",
                f"{NAME}/references/sources.md": SOURCE / "references/sources.md",
                f"{NAME}/assets/logo.png": SOURCE / "assets/logo.png",
                f"{NAME}/LICENSE": ROOT / "LICENSE",
                f"{NAME}/VERSION": ROOT / "VERSION",
            }
            self.assertCountEqual(archive.namelist(), expected)
            for member, path in expected.items():
                self.assertEqual(archive.read(member), path.read_bytes())
                self.assertFalse((archive.getinfo(member).external_attr >> 16) & 0o111)

    def test_download_is_current(self):
        self.assertEqual(build(), OUTPUT.read_bytes(), "Run python3 tools/build.py")
