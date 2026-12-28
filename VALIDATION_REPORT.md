# Validation Report

**Project:** Swynex Invoice CSV Parser  
**Dataset:** 160 synthetic invoice records  
**Language:** Python  
**Dependencies:** Python standard library only

## Validation approach
The parser reads the CSV using `csv.DictReader`, checks required fields, validates positive integer quantities and numeric price/tax ranges, then calculates invoice totals with `Decimal`. Invalid rows are excluded from the output and written to a log.

## Test evidence
Run `python -m unittest discover -s tests -v` to reproduce the three tests:
- T01 Normal input: verifies one valid invoice and a calculated total of 236.00.
- T02 Missing input: verifies graceful handling of a missing file.
- T03 Constraint violation: verifies that a zero quantity is rejected.

## Dataset note
All records in `data/invoices.csv` are generated synthetic practice data. They do not represent real customers or transactions.

## Reproducibility
Use Python 3.9+ and run the commands in `README.md`. No external packages or credentials are required.
