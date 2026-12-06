import datetime as dt
import importlib.util
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("activity", ROOT/"scripts/render_activity.py")
activity=importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)

class ActivityTests(unittest.TestCase):
    def setUp(self):
        start=dt.date(2025,12,7)
        self.days=[(start+dt.timedelta(days=i), 0 if i==364 else 2) for i in range(365)]

    def test_metrics(self):
        self.assertEqual(activity.metrics(self.days),(728,364,364,364,10))

    def test_svg(self):
        text=activity.render(self.days,sample=True)
        root=ET.fromstring(text)
        self.assertIn("ILLUSTRATIVE SAMPLE",text)
        self.assertEqual(len(root.findall(".//{http://www.w3.org/2000/svg}g")),365)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            activity.render(self.days[:-1])

    def test_committed_cards_and_readme_links(self):
        import re
        for f in (ROOT/"cards").glob("*.svg"):
            ET.parse(f)
        for target in re.findall(r'\]\((cards/[^)]+)\)',(ROOT/"README.md").read_text()):
            self.assertTrue((ROOT/target).is_file(),target)

if __name__=="__main__":
    unittest.main()
