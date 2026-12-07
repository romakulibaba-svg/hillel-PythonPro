from pathlib import Path

from data_processing_engine.generators.sales_generator import read_sales
from data_processing_engine.reports.summary_report import print_sales_report
from data_processing_engine.servies.analytics import SalesAnalytics


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "data" / "sales.csv"

    analytics = SalesAnalytics()

    for batch in read_sales(str(csv_path), batch_size=20):
        analytics.process_batch(batch)

    print_sales_report(analytics.summary(), analytics.top_by_revenue(5))


if __name__ == "__main__":
    main()