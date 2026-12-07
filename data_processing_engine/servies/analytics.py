from collections import defaultdict
from decimal import Decimal


class SalesAnalytics:
    def __init__(self):
        self.completed_revenue = Decimal("0")
        self.total_revenue = Decimal("0")
        self.sales_count = 0
        self.units_sold = 0
        self.status_counts = defaultdict(int)
        self.revenue_by_category = defaultdict(lambda: Decimal("0"))
        self.units_by_product = defaultdict(int)
        self.revenue_by_product = defaultdict(lambda: Decimal("0"))

    def process_batch(self, batch) -> None:
        for sale in batch:
            self.sales_count += 1
            self.units_sold += sale.quantity
            self.status_counts[sale.status] += 1
            self.units_by_product[sale.product] += sale.quantity

            order_revenue = sale.revenue
            self.total_revenue += order_revenue

            if sale.status == "completed":
                self.completed_revenue += order_revenue
                self.revenue_by_category[sale.category] += order_revenue
                self.revenue_by_product[sale.product] += order_revenue

    @property
    def average_completed_order_value(self) -> Decimal:
        completed_orders = self.status_counts["completed"]
        if completed_orders == 0:
            return Decimal("0")
        return self.completed_revenue / Decimal(completed_orders)

    def top_products(self, limit: int = 3) -> list[tuple[str, int]]:
        sorted_items = sorted(
            self.units_by_product.items(),
            key=lambda item: item[1],
            reverse=True,
        )
        return sorted_items[:limit]

    def top_by_revenue(self, limit: int = 5) -> list[tuple[str, Decimal]]:
        sorted_items = sorted(
            self.revenue_by_product.items(),
            key=lambda item: item[1],
            reverse=True,
        )
        return sorted_items[:limit]

    def summary(self) -> dict:
        return {
            "sales_count": self.sales_count,
            "units_sold": self.units_sold,
            "completed_revenue": self.completed_revenue,
            "total_revenue": self.total_revenue,
            "average_completed_order_value": self.average_completed_order_value,
            "status_counts": dict(self.status_counts),
            "revenue_by_category": dict(self.revenue_by_category),
            "top_products": self.top_products(),
            "top_by_revenue": self.top_by_revenue(),
        }