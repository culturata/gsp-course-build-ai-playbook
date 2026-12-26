"""Offline checks for the playbook's cross-references and lesson index."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def anchors(path):
    titles = re.findall(r"^#+ +(.+)$", path.read_text(encoding="utf-8"), re.M)
    return {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in titles}


class GuideTests(unittest.TestCase):
    def test_relative_links(self):
        for folder in ("", "docs", "templates"):
            for page in (ROOT / folder).glob("*.md"):
                body = page.read_text(encoding="utf-8")
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    with self.subTest(page=page.name, link=link):
                        if link.startswith("https://"):
                            continue
                        name, _, anchor = link.partition("#")
                        target = (page.parent / name).resolve() if name else page
                        self.assertTrue(target.is_relative_to(ROOT))
                        self.assertTrue(target.is_file())
                        if anchor:
                            self.assertIn(anchor, anchors(target))

    def test_lesson_ids_and_field_notes(self):
        index = (ROOT / "docs/lessons.md").read_text(encoding="utf-8")
        ids = re.findall(r"^\| (L[0-9]+) \|", index, re.M)
        self.assertTrue(ids)
        self.assertEqual(len(ids), len(set(ids)))
        refs = set(re.findall(r"\(field-notes\.md#([^)]+)\)", index))
        headings = anchors(ROOT / "docs/field-notes.md")
        self.assertEqual(refs, headings - {"what-a-clean-scan-can-miss"})

    def test_video_index(self):
        page = (ROOT / "docs/videos.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", page)
        urls = [link for link in links if link.startswith("https://")]
        self.assertTrue(urls)
        self.assertEqual(len(urls), len(set(urls)))
        for url in urls:
            self.assertRegex(url, r"^https://www\.youtube\.com/watch\?v=[\w-]{11}$")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"{len(urls)} public lessons", readme)
