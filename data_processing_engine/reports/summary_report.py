from decimal import Decimal, ROUND_HALF_UP


def _fmt_money(value: Decimal) -> str:
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def print_sales_report(summary: dict, top_by_revenue: list[tuple[str, Decimal]]) -> None:
    top_product = (
        max(summary["top_products"], key=lambda x: x[1])[0]
        if summary["top_products"]
        else "-"
    )
    top_category = (
        max(summary["revenue_by_category"].items(), key=lambda x: x[1])[0]
        if summary["revenue_by_category"]
        else "-"
    )

    print("============ SALES ANALYTICS ============")
    print(f"Total sales: {summary['sales_count']}")
    print(f"Total revenue: {_fmt_money(summary['completed_revenue'])}")
    print(f"Average check: {_fmt_money(summary['average_completed_order_value'])}")
    print()
    print(f"Most popular product: {top_product}")
    print(f"Highest revenue category: {top_category}")
    print()
    print("Top 5 products:")
    for idx, (product, amount) in enumerate(top_by_revenue[:5], start=1):
        print(f"{idx}. {product} - {_fmt_money(amount)}")
    print("=========================================")