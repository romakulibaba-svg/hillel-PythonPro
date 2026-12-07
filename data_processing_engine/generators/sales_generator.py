import csv
from pathlib import Path
from data_processing_engine.models.sale import Sale


def read_sales(file_path: str, batch_size: int = 20):
    path = Path(file_path)
    batch = []

    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                sale = Sale(
                    sale_id=row["id"],
                    product=row["product"],
                    category=row["category"],
                    quantity=row["quantity"],
                    price=row["price"],
                    status=row["status"],
                )
            except (KeyError, ValueError, TypeError) as exc:
                print(f"[SKIP] Некоректний рядок ({row}): {exc}")
                continue

            batch.append(sale)

            if len(batch) >= batch_size:
                yield batch
                batch = []

    if batch:
        yield batch