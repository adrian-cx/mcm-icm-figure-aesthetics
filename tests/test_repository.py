import io
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import matplotlib.pyplot as plt
from matplotlib.backends.backend_agg import FigureCanvasAgg
import yaml

from examples.model_comparison.plot import draw_figure


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "mcm-icm-figure-aesthetics"
EXAMPLE = ROOT / "examples" / "model_comparison"
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6} (.+)$", re.MULTILINE)


class DistributionTest(unittest.TestCase):
    def test_frontmatter_and_local_links(self):
        skill = ROOT / "SKILL.md"
        opening, frontmatter, _ = skill.read_text(encoding="utf-8").split("---", 2)
        self.assertEqual(opening, "")
        metadata = yaml.safe_load(frontmatter)
        self.assertEqual(metadata["name"], SKILL_NAME)
        self.assertTrue(metadata["description"].strip())

        for document in [*ROOT.glob("*.md"), *(ROOT / "references").rglob("*.md")]:
            for link in LINK.findall(document.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(document=document.name, link=link):
                    target = document.parent / unquote(url.path) if url.path else document
                    self.assertTrue(target.is_file(), f"Missing link target {target}")
                    if url.fragment:
                        anchors = {
                            re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                            for title in HEADING.findall(target.read_text(encoding="utf-8"))
                        }
                        self.assertIn(unquote(url.fragment), anchors)

    def test_archive_matches_the_committed_skill(self):
        files = ["SKILL.md", *sorted(path.relative_to(ROOT).as_posix()
                 for path in (ROOT / "references").rglob("*.md"))]
        prefix = f"{SKILL_NAME}/"
        archive = subprocess.check_output(
            ["git", "archive", "--format=zip", f"--prefix={prefix}", "HEAD", "--",
             "SKILL.md", "references/"], cwd=ROOT,
        )
        with ZipFile(io.BytesIO(archive)) as package:
            self.assertEqual(sorted(entry.filename for entry in package.infolist()
                                    if not entry.is_dir()),
                             sorted(prefix + name for name in files))
            for name in files:
                expected = subprocess.check_output(["git", "show", f"HEAD:{name}"], cwd=ROOT)
                self.assertEqual(package.read(prefix + name), expected, name)


class ExampleTest(unittest.TestCase):
    def test_legend_clearance_and_signed_labels(self):
        figure = draw_figure()
        self.addCleanup(plt.close, figure)
        canvas = FigureCanvasAgg(figure)
        canvas.draw()
        renderer = canvas.get_renderer()
        levels, errors = figure.axes

        self.assertTrue(levels.get_shared_x_axes().joined(levels, errors))
        self.assertEqual((levels.get_xlabel(), errors.get_xlabel()), ("", "Year"))
        legend_gap = levels.get_legend().get_window_extent(renderer).y0 - levels.bbox.y1
        self.assertAlmostEqual(legend_gap * 72 / figure.dpi, 7.5)

        zero_y = errors.transData.transform((0, 0))[1]
        labels = {item.get_text(): item.get_window_extent(renderer) for item in errors.texts}
        self.assertLess(labels["−0.70"].y1, zero_y)
        self.assertGreater(labels["−0.70"].y0, errors.bbox.y0)
        self.assertGreater(labels["+0.40"].y0, zero_y)

    def test_png_and_vector_pdf_export_at_the_same_size(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            subprocess.run([sys.executable, str(EXAMPLE / "plot.py"),
                            "--output-dir", directory], check=True,
                           env={**os.environ, "MPLBACKEND": "Agg"})
            self.assertEqual(sorted(path.name for path in output.iterdir()),
                             ["model-comparison.pdf", "model-comparison.png"])
            for png in (output / "model-comparison.png", EXAMPLE / "model-comparison.png"):
                header = png.read_bytes()[:24]
                self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(struct.unpack(">II", header[16:24]), (1860, 1200))

            pdf = (output / "model-comparison.pdf").read_bytes()
            self.assertTrue(pdf.startswith(b"%PDF-"))
            self.assertIn(b"/FontFile2", pdf)
            self.assertNotIn(b"/Subtype /Image", pdf)
            media_box = re.search(rb"/MediaBox\s*\[([^]]+)\]", pdf)
            self.assertIsNotNone(media_box)
            left, bottom, right, top = map(float, media_box[1].split())
            self.assertAlmostEqual((right - left) / 72, 6.2)
            self.assertAlmostEqual((top - bottom) / 72, 4.0)
