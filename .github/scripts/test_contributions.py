"""验证主页贡献图在缺失数据及零基数情况下仍能正确展示。"""
import unittest
from datetime import date, timedelta
from xml.etree import ElementTree

from contributions import render


class ChartTest(unittest.TestCase):
    def test_weeks(self):
        end = date(2026, 1, 1)
        days = {(end - timedelta(days=i)).isoformat(): 0 for i in range(49)}
        for prior, latest, expected in [(0, 0, "+0"), (0, 4, "+4"), (8, 4, "-50.0%")]:
            days[end.isoformat()] = latest
            days[(end - timedelta(days=7)).isoformat()] = prior
            svg = render(days, end)
            root = ElementTree.fromstring(svg)
            self.assertEqual(len(root.findall('.//*[@class="bar"]')), 7)
            self.assertEqual(''.join(n.text for n in root.findall('.//*[@class="digit"]')), str(prior + latest))
            self.assertIn(expected + " vs prior 7", svg)
        days.pop(end.isoformat())
        with self.assertRaises(KeyError):
            render(days, end)
