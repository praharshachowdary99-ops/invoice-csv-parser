# Invoice CSV Parser and Validator

## Project Overview

This project is developed to read invoice details from a CSV file and check whether the data is valid or not.

The project contains 160 sample invoice records. All the data used in this project is synthetic and created only for practice purposes.

## Project Files

- `data/invoices.csv` – Contains 160 sample invoice records.
- `parser.py` – Reads the CSV file, checks the data and calculates invoice totals.
- `tests/test_parser.py` – Contains test cases to check the program.
- `output/valid_invoices.csv` – Stores valid invoice records.
- `output/malformed_rows.log` – Stores validation errors.

## Requirements

- Python 3.9 or above
- Visual Studio Code
- No additional Python packages are required.

## How to Run the Project

1. Open the project folder in VS Code.
2. Open Terminal.
3. Run the following command:

```bash
python parser.py
```

4. Check the generated files inside the `output` folder.

## How to Run Test Cases

Run this command in the terminal:

```bash
python -m unittest discover -s tests -v
```

## Validation Rules

The program checks the following conditions:

- All required columns must be available.
- Invoice ID and customer code are treated as text.
- Quantity must be a positive integer.
- Unit price must not be negative.
- Tax rate must be between 0 and 100.
- Date is retained in DD-MM-YYYY format.
- Invoice total is calculated using Decimal.
- Final money values are rounded to two decimal places.

## Test Cases

| Test ID | Test Description | Expected Result |
|---|---|---|
| T01 | Normal invoice input | Valid invoice and correct total |
| T02 | Missing input file | File not found error |
| T03 | Quantity value is zero | Record rejected |

## Execution Results

After running the program:

- Total input records: 160
- Valid records: 160
- Validation issues: 0
- Unit tests passed: 3

## Limitations

- This project uses sample data only.
- Date format is checked only for its supplied format and is not validated as a real calendar date.
- Currency symbols are not included in the calculated totals.
- This project is developed for learning and practice purposes.

## Conclusion

The project successfully reads and validates 160 sample invoice records. It also calculates invoice totals and passes all three test cases.