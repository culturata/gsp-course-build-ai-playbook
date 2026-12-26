import unittest
from tools.check_card import check


class CardTests(unittest.TestCase):
    def setUp(self):
        self.header = ["HOLE", *map(str, range(1, 10)), "OUT", "",
                       *map(str, range(10, 19)), "IN", "TOTAL"]
        self.row = ["Par 3"] + ["100"] * 9 + ["900", ""] + ["120"] * 9 + ["1080", "1980"]

    def test_rounding(self):
        self.row[-2] = "1079.6"
        self.assertEqual(check([self.header, self.row]), [])

    def test_false_clean_total(self):
        self.row[-2] = "0"
        self.assertEqual(check([self.header, self.row]), ["Par 3 IN shows 0, holes sum to 1080"])

    def test_bad_total(self):
        self.row[-1] = "900"
        self.assertIn("TOTAL", check([self.header, self.row])[0])

    def test_missing_data(self):
        for rows in ([], [self.header], [self.header, self.row[:-1]]):
            with self.assertRaises(ValueError):
                check(rows)

    def test_invalid_distance(self):
        self.row[2] = "NaN"
        with self.assertRaises(ValueError):
            check([self.header, self.row])
