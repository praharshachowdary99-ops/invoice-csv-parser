import csv
import tempfile
import unittest
from pathlib import Path
from parser import parse_invoices

HEADERS = ["invoice_id", "date", "customer_code", "quantity", "unit_price", "tax_rate"]

class InvoiceParserTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.output = self.root / "valid.csv"
        self.log = self.root / "errors.log"

    def tearDown(self):
        self.temp.cleanup()

    def write_csv(self, rows):
        path = self.root / "input.csv"
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
            writer.writerows(rows)
        return path

    def test_T01_normal_input(self):
        path = self.write_csv([["INV0001", "01-01-2026", "CUST001", "2", "100.00", "18.00"]])
        count, errors = parse_invoices(path, self.output, self.log)
        self.assertEqual(count, 1)
        self.assertEqual(errors, [])
        with self.output.open(encoding="utf-8") as f:
            result = list(csv.DictReader(f))
        self.assertEqual(result[0]["invoice_total"], "236.00")

    def test_T02_missing_input_file(self):
        missing = self.root / "does_not_exist.csv"
        count, errors = parse_invoices(missing, self.output, self.log)
        self.assertEqual(count, 0)
        self.assertTrue(any("not found" in item for item in errors))

    def test_T03_constraint_violation(self):
        path = self.write_csv([["INV0002", "02-01-2026", "CUST002", "0", "100.00", "5.00"]])
        count, errors = parse_invoices(path, self.output, self.log)
        self.assertEqual(count, 0)
        self.assertTrue(any("positive integer" in item for item in errors))

if __name__ == "__main__":
    unittest.main()
