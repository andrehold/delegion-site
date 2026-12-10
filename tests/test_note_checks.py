import tempfile
import unittest
from pathlib import Path

from note_checks import note_problems

SVG = '<svg aria-hidden="true"><path d="M0 0h1"/></svg>'
MORE = f'<section id="more"><div class="visual">{SVG}</div></section>'
GOOD = f"""<!doctype html>
<html lang="en"><head><title>A note · Delegion</title><meta name="description" content="What it says."></head>
<body><nav><a href="index.html#top">Delegion</a><a href="index.html#how">How it works</a></nav>
<main id="top" class="note">
<header class="note-head"><h1>A claim.</h1><figure class="visual">{SVG}</figure></header>
<section id="short"><div class="visual">{SVG}</div></section>
<section id="problem"><div class="visual">{SVG}</div></section>
<section id="rule"><div class="visual"><svg class="wide" role="img" aria-label="The line"></svg><svg class="tall" role="img" aria-label="The line"></svg></div></section>
<section id="evidence"><div class="visual">{SVG}</div></section>
<section id="start"><ol class="blank visual"><li>One</li></ol></section>
{MORE}
<section id="contact"><h2>Talk</h2></section>
</main></body></html>"""


def problems(html):
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "note.html"
        page.write_text(html, encoding="utf-8")
        return note_problems(str(page))


class NoteChecks(unittest.TestCase):
    def assertFlagged(self, old, new, message):
        self.assertIn(old, GOOD)
        found = problems(GOOD.replace(old, new, 1))
        self.assertEqual(len(found), 1, found)
        self.assertIn(message, found[0])

    def test_good_page(self):
        self.assertEqual(problems(GOOD), [])

    def test_more_is_optional(self):
        self.assertEqual(problems(GOOD.replace(MORE, "")), [])

    def test_part_without_visual(self):
        self.assertFlagged('id="rule"><div class="visual">', 'id="rule"><div>', "rule")

    def test_header_without_visual(self):
        self.assertFlagged('<figure class="visual">', "<figure>", "header")

    def test_more_without_visual(self):
        self.assertFlagged('id="more"><div class="visual">', 'id="more"><div>', "more")

    def test_missing_part(self):
        self.assertFlagged('id="evidence"', 'id="other"', "order")

    def test_parts_out_of_order(self):
        swapped = GOOD.replace('id="problem"', 'id="x"').replace('id="rule"', 'id="problem"').replace('id="x"', 'id="rule"')
        self.assertTrue(problems(swapped))

    def test_h1_outside_header(self):
        self.assertFlagged("<h1>A claim.</h1>", "", "h1")
        self.assertFlagged("<h2>Talk</h2>", "<h1>Talk</h1>", "h1")

    def test_unlabelled_svg(self):
        self.assertFlagged('<svg aria-hidden="true">', "<svg>", "svg")
        self.assertFlagged('role="img" aria-label="The line"', 'role="img" aria-label=" "', "svg")

    def test_wide_without_tall(self):
        self.assertFlagged('class="tall"', 'class="other"', "tall")

    def test_forbidden_markup(self):
        for bad in ("<script>1</script>", '<img src="a.png" alt="">', '<p style="color:red">x</p>'):
            self.assertFlagged("<h2>Talk</h2>", bad, "not allowed")

    def test_title_and_description(self):
        self.assertFlagged("<title>A note · Delegion", "<title>Delegion", "title")
        self.assertFlagged("<title>A note · Delegion", "<title> · Delegion", "title")
        self.assertFlagged('content="What it says."', 'content=""', "description")

    def test_nav_leads_home(self):
        self.assertFlagged('href="index.html#how"', 'href="#how"', "nav")


if __name__ == "__main__":
    unittest.main()
