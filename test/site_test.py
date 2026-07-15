from pathlib import Path
import re
import unittest


HTML = (Path(__file__).parent.parent / "index.html").read_text(encoding="utf-8")


class SiteContentTests(unittest.TestCase):
    def test_required_support_and_legal_content_exists(self):
        required = (
            "<!doctype html>",
            'id="support"',
            'id="privacy"',
            'id="terms"',
            "jeffreyburns@me.com",
            "private iCloud database",
            "does not include advertising, third-party analytics, tracking",
            "does not claim ownership of, sponsorship by, affiliation with, or endorsement by Wowhead",
            "does not claim ownership of, sponsorship by, affiliation with, or endorsement by Blizzard Entertainment",
        )
        for item in required:
            with self.subTest(item=item):
                self.assertIn(item, HTML)

    def test_site_has_no_embedded_code_or_third_party_assets(self):
        self.assertNotRegex(HTML, r"<(?:script|iframe)\b")
        self.assertNotRegex(HTML, r"<(?:img|link)\b[^>]+https?://")
        self.assertNotRegex(HTML, r"https?://")

    def test_internal_navigation_targets_exist(self):
        targets = set(re.findall(r'\bid="([^"]+)"', HTML))
        internal_links = re.findall(r'<a\b[^>]*\bhref="#([^"]+)"', HTML)
        self.assertTrue(internal_links, "expected internal navigation links")
        self.assertTrue(set(internal_links).issubset(targets))


if __name__ == "__main__":
    unittest.main()
