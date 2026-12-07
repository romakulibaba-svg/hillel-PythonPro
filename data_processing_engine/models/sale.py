from decimal import Decimal, InvalidOperation


class Sale:
    ALLOWED_STATUSES = {"completed", "pending", "cancelled"}

    total_items = 0
    created_count = 0

    def __init__(
        self,
        sale_id,
        product,
        category,
        quantity,
        price,
        status,
    ):
        Sale.total_items += 1

        try:
            parsed_id = int(str(sale_id).strip())
            parsed_quantity = int(str(quantity).strip())
            parsed_price = Decimal(str(price).strip())
        except (InvalidOperation, ValueError, TypeError) as exc:
            raise ValueError(f"Помилка конвертації числових полів: {exc}") from exc

        cleaned_product = str(product).strip() if product is not None else ""
        cleaned_category = str(category).strip() if category is not None else ""
        cleaned_status = str(status).strip() if status is not None else ""

        if parsed_id <= 0:
            raise ValueError("ID має бути більшим за 0.")

        if not cleaned_product:
            raise ValueError("Назва товару (product) не може бути порожньою.")

        if not cleaned_category:
            raise ValueError("Категорія (category) не може бути порожньою.")

        if parsed_quantity <= 0:
            raise ValueError("Quantity має бути більшим за 0.")

        if parsed_price <= Decimal("0"):
            raise ValueError("Price має бути більшою за 0.")

        if cleaned_status not in self.ALLOWED_STATUSES:
            raise ValueError(
                "Status має бути 'completed', 'pending' або 'cancelled'."
            )

        self.sale_id = parsed_id
        self.product = cleaned_product
        self.category = cleaned_category
        self.quantity = parsed_quantity
        self.price = parsed_price
        self.status = cleaned_status

        Sale.created_count += 1

    @property
    def revenue(self) -> Decimal:
        return Decimal(self.quantity) * self.price