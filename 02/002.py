from decimal import Decimal, InvalidOperation


class Product:
    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def _value_name(self, value):
        if not isinstance(value, str) or not value.strip():
            print("Назва продукту має бути непорожнім рядком.")
            return None
        return value.strip()

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        cleaned = self._value_name(value)
        if cleaned is not None:
            self._name = cleaned
        elif not hasattr(self, "_name"):
            self._name = "Без назви"

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        fallback = getattr(self, "_price", Decimal("0"))

        if isinstance(value, bool):
            print("Ціна не може бути булевим значенням.")
            self._price = fallback
            return

        if isinstance(value, (int, float, Decimal)):
            parsed = Decimal(str(value))
        elif isinstance(value, str):
            cleaned = value.strip().replace(",", ".")
            if not cleaned:
                print("Ціна не може бути порожнім рядком.")
                self._price = fallback
                return
            try:
                parsed = Decimal(cleaned)
            except InvalidOperation:
                print(f"Некоректний формат ціни: '{value}'. Очікується число.")
                self._price = fallback
                return
        else:
            print(f"Непідтримуваний тип ціни: {type(value).__name__}.")
            self._price = fallback
            return

        if not parsed.is_finite():
            print("Ціна має бути скінченним числом.")
            self._price = fallback
            return

        if parsed < 0:
            print("Ціна не може бути від'ємною.")
            self._price = fallback
            return

        self._price = parsed

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        fallback = getattr(self, "_quantity", 0)

        if isinstance(value, int) and not isinstance(value, bool):
            self._quantity = value
        else:
            print(f"Непідтримуваний тип кількості: {type(value).__name__}.")
            self._quantity = fallback
            return

        if self._quantity < 0:
            print("Кількість не може бути від'ємною.")
            self._quantity = fallback

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        fallback = getattr(self, "_category", "Без категорії")
        if not isinstance(value, str) or not value.strip():
            print("Категорія продукту має бути непорожнім рядком.")
            self._category = fallback
        else:
            self._category = value.strip()

    def increase_stock(self, amount):
        if isinstance(amount, int) and not isinstance(amount, bool) and amount > 0:
            self._quantity += amount
        else:
            print("Кількість для збільшення має бути додатнім цілим числом.")

    def decrease_stock(self, amount):
        if isinstance(amount, int) and not isinstance(amount, bool) and amount > 0:
            if amount <= self._quantity:
                self._quantity -= amount
            else:
                print("Недостатньо товару на складі для зменшення.")
        else:
            print("Кількість для зменшення має бути додатнім цілим числом.")

    def calculate_total_value(self):
        return self._price * self._quantity

    def __str__(self):
        return (
            f"Продукт: {self._name}, Ціна: {self._price}, "
            f"Кількість: {self._quantity}, Категорія: {self._category}"
        )

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (
            self._name == other._name
            and self._price == other._price
            and self._quantity == other._quantity
            and self._category == other._category
        )

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self._price < other._price

    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.calculate_total_value() + other.calculate_total_value()

    def __mul__(self, multiplier):
        if isinstance(multiplier, bool) or not isinstance(multiplier, (int, float, Decimal)):
            return NotImplemented
        dec_mul = Decimal(str(multiplier))
        if not dec_mul.is_finite():
            return NotImplemented
        return self.calculate_total_value() * dec_mul
