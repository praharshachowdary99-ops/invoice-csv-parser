"""Validate synthetic invoice CSV data and calculate invoice totals."""
import csv
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

REQUIRED_COLUMNS = ["invoice_id", "date", "customer_code", "quantity", "unit_price", "tax_rate"]

def parse_invoices(input_path, output_path, log_path):
    input_path = Path(input_path)
    output_path = Path(output_path)
    log_path = Path(log_path)
    valid_rows = []
    errors = []

    if not input_path.exists() or not input_path.is_file():
        errors.append(f"ERROR: Input file not found: {input_path}")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(",".join(REQUIRED_COLUMNS + ["invoice_total"]) + "\n", encoding="utf-8")
        log_path.write_text("\n".join(errors) + "\n", encoding="utf-8")
        return 0, errors

    with input_path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or any(col not in reader.fieldnames for col in REQUIRED_COLUMNS):
            errors.append("ERROR: CSV is empty or missing one or more required columns.")
        else:
            for line_no, row in enumerate(reader, start=2):
                try:
                    for col in REQUIRED_COLUMNS:
                        if row.get(col) is None or not str(row[col]).strip():
                            raise ValueError(f"{col} is required")
                    quantity = int(row["quantity"])
                    if quantity <= 0:
                        raise ValueError("quantity must be a positive integer")
                    unit_price = Decimal(row["unit_price"])
                    tax_rate = Decimal(row["tax_rate"])
                    if unit_price < 0:
                        raise ValueError("unit_price cannot be negative")
                    if tax_rate < 0 or tax_rate > 100:
                        raise ValueError("tax_rate must be between 0 and 100")
                    subtotal = Decimal(quantity) * unit_price
                    total = (subtotal * (Decimal("1") + tax_rate / Decimal("100"))).quantize(
                        Decimal("0.01"), rounding=ROUND_HALF_UP
                    )
                    clean = {col: row[col].strip() for col in REQUIRED_COLUMNS}
                    clean["invoice_total"] = str(total)
                    valid_rows.append(clean)
                except (ValueError, InvalidOperation) as exc:
                    errors.append(f"Line {line_no}: {exc}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED_COLUMNS + ["invoice_total"])
        writer.writeheader()
        writer.writerows(valid_rows)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(errors) + ("\n" if errors else ""), encoding="utf-8")
    return len(valid_rows), errors

if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/invoices.csv")
    count, errors = parse_invoices(source, "output/valid_invoices.csv", "output/malformed_rows.log")
    print(f"Valid invoices written: {count}")
    print(f"Validation issues: {len(errors)}")
