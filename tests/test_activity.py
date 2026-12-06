import datetime as dt
import importlib.util
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("activity", ROOT/"scripts/render_activity.py")
activity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)
NS = "{http://www.w3.org/2000/svg}"
BENTO = ("vollens","risk-monitor","microstructure","inference-bench","docket","currently-building")
SIZES = {**{name:"0 0 440 185" for name in BENTO}, "hero":"0 0 900 185",
         "engineering-metrics":"0 0 900 115","pathforge":"0 0 900 190",
         "pathforge-benchmark":"0 0 900 240","contributions-3d":"0 0 900 345"}

class ProfileTests(unittest.TestCase):
    def setUp(self):
        start = dt.date(2025,12,7)
        self.days = [(start+dt.timedelta(days=i), 0 if i==364 else 2) for i in range(365)]

    def test_metrics(self):
        self.assertEqual(activity.metrics(self.days),(728,364,364,364,10))

    def test_both_generated_variants(self):
        roots = []
        for theme in ("dark","light"):
            text = activity.render(self.days,sample=True,theme=theme)
            root = ET.fromstring(text)
            roots.append(root)
            self.assertIn("ILLUSTRATIVE SAMPLE",text)
            self.assertEqual(len(root.findall(".//"+NS+"g")),365)
        self.assertEqual(roots[0].find(NS+"desc").text,roots[1].find(NS+"desc").text)
        self.assertNotEqual(ET.tostring(roots[0]),ET.tostring(roots[1]))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            activity.render(self.days[:-1])

    def test_cards_dimensions_xml_and_safety(self):
        expected = {f"{name}-{theme}.svg" for name in SIZES for theme in ("dark","light")}
        self.assertEqual({p.name for p in (ROOT/"cards").glob("*.svg")},expected)
        ids = set()
        for name,size in SIZES.items():
            for theme in ("dark","light"):
                f = ROOT/"cards"/f"{name}-{theme}.svg"
                root = ET.parse(f).getroot()
                self.assertEqual(root.get("viewBox"),size)
                self.assertNotIn("<foreignObject",f.read_text())
                self.assertNotIn("<script",f.read_text())
                for node in root.iter():
                    if node.get("id"):
                        self.assertNotIn(node.get("id"),ids)
                        ids.add(node.get("id"))
        cards = [ET.parse(ROOT/"cards"/f"contributions-3d-{t}.svg").getroot() for t in ("dark","light")]
        self.assertEqual(cards[0].find(NS+"desc").text,cards[1].find(NS+"desc").text)
        self.assertNotIn("ILLUSTRATIVE SAMPLE",ET.tostring(cards[0],encoding="unicode"))

    def test_picture_links(self):
        readme = (ROOT/"README.md").read_text()
        pictures = re.findall(r"<picture>(.*?)</picture>",readme,re.S)
        self.assertEqual(len(pictures),len(SIZES))
        names=set()
        for block in pictures:
            dark=re.search(r'prefers-color-scheme: dark\)" srcset="(cards/[^"?]+)-dark.svg\?v=2"',block)
            light=re.search(r'prefers-color-scheme: light\)" srcset="(cards/[^"?]+)-light.svg\?v=2"',block)
            self.assertIsNotNone(dark)
            self.assertIsNotNone(light)
            self.assertEqual(dark.group(1),light.group(1))
            names.add(dark.group(1).removeprefix("cards/"))
            self.assertIn(f'src="{dark.group(1)}-dark.svg?v=2"',block)
            for t in ("dark","light"):
                self.assertTrue((ROOT/f"{dark.group(1)}-{t}.svg").is_file())
        self.assertEqual(names,set(SIZES))

if __name__ == "__main__":
    unittest.main()
