import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_trays, status


class TestPrinterPaperTrayStatusReporter(unittest.TestCase):
    def test_empty_at_zero(self):
        self.assertEqual(status(0), "EMPTY")

    def test_low_below_twenty(self):
        self.assertEqual(status(5), "LOW")
        self.assertEqual(status(19), "LOW")

    def test_ok_at_twenty(self):
        self.assertEqual(status(20), "OK")
        self.assertEqual(status(80), "OK")

    def test_negative_percent_is_empty(self):
        self.assertEqual(status(-3), "EMPTY")

    def test_trays_sorted_lowest_first(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("printer,tray,paper_size,paper_remaining_percent\n"
                    "P1,Tray 1,A4,60\nP2,Tray 1,A4,0\nP3,Tray 1,A4,15\n")
            path = f.name
        trays, skipped = load_trays(path)
        ordered = [t["printer"] for t in sorted(trays, key=lambda t: t["percent"])]
        self.assertEqual(ordered, ["P2", "P3", "P1"])
        self.assertEqual(skipped, 0)
        os.unlink(path)

    def test_invalid_percent_row_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("printer,tray,paper_size,paper_remaining_percent\nP1,Tray 1,A4,ok\n")
            path = f.name
        trays, skipped = load_trays(path)
        self.assertEqual(trays, [])
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
