import re
import unittest
from fnmatch import fnmatch

from tests.helpers import ROOT, css


def local_files() -> set[str]:
    found = set()
    for page in [*ROOT.glob("*.html"), *ROOT.glob("*.css")]:
        text = page.read_text(encoding="utf-8")
        refs = re.findall(r"""url\(\s*["']?([^"')]*)""", text)
        if page.suffix == ".html":
            refs += re.findall(r"""\b(?:href|src)\s*=\s*["']([^"']*)""", text)
        for ref in refs:
            ref = ref.strip()
            if ref.startswith(("#", "//")) or re.match(r"[a-zA-Z][\w+.-]*:", ref):
                continue
            path = re.sub(r"^(\./|/)", "", re.split(r"[?#]", ref)[0])
            if path:
                found.add(path)
    return found


class HowAssets(unittest.TestCase):
    def test_every_referenced_file_is_published(self):
        lines = (ROOT / ".assetsignore").read_text(encoding="utf-8").splitlines()
        allowed = [line[2:] for line in lines if line.startswith("!/")]
        files = local_files()
        self.assertIn("board-fade.svg", files)
        for path in sorted(files):
            first = path.split("/")[0]
            self.assertTrue(any(fnmatch(first, p) for p in allowed), f"{path} is not published")

    def test_board_frame_can_shrink(self):
        rule = re.search(r"#how \.board-frame\s*\{([^}]*)\}", css())
        self.assertRegex(rule[1], r"(^|;)\s*min-width:\s*0\s*(;|$)")


if __name__ == "__main__":
    unittest.main()
