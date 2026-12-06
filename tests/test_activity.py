import datetime as dt
import importlib.util
import json
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("activity",ROOT/"scripts/render_activity.py")
activity=importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)
NS="{http://www.w3.org/2000/svg}"

class ActivityTests(unittest.TestCase):
    def test_metrics(self):
        start=dt.date(2025,12,8)
        days=[(start+dt.timedelta(days=i),2 if i<363 else 0) for i in range(364)]
        self.assertEqual(activity.metrics(days),(726,363,12))
        self.assertEqual(len(ET.fromstring(activity.render(days)).findall(NS+"g")),364)
        with self.assertRaises(ValueError):
            activity.render(days[:-1])

    def test_snapshot(self):
        raw=json.loads((ROOT/"data/contributions.json").read_text())
        self.assertEqual(set(raw),{"schema_version","source","as_of","days"})
        self.assertEqual(raw["source"],"github")
        self.assertTrue(all(set(d)=={"date","count"} for d in raw["days"]))
        days=[(dt.date.fromisoformat(d["date"]),d["count"]) for d in raw["days"]]
        self.assertEqual(activity.payload(days),raw)
        svg=ET.parse(ROOT/"cards/contributions-3d-dark.svg").getroot()
        self.assertEqual(svg.find(NS+"desc").text,ET.fromstring(activity.render(days)).find(NS+"desc").text)
        self.assertEqual({g.find(NS+"title").text for g in svg.findall(NS+"g")},
                         {f"{d}: {c} contributions" for d,c in days})

    def test_cards_and_links(self):
        cards=list((ROOT/"cards").glob("*.svg"))
        self.assertEqual({p.name for p in cards},{"hero-dark.svg","engineering-metrics-dark.svg","contributions-3d-dark.svg"})
        for f in cards:
            ET.parse(f)
            self.assertNotIn("<script",f.read_text())
            self.assertNotIn("<foreignObject",f.read_text())
        md=(ROOT/"README.md").read_text()
        self.assertNotIn("<picture>",md)
        for path in re.findall(r"\]\((cards/[^)]+)\)",md):
            self.assertTrue((ROOT/path).is_file(),path)

if __name__=="__main__":
    unittest.main()
