from abc import ABC, abstractmethod
from decimal import Decimal, InvalidOperation


class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass


class BasicPayment(Payment):
    def __init__(self, amount, description):
        if isinstance(amount, bool):
            raise ValueError("Сума не може бути булевим значенням.")

        if not isinstance(amount, (int, float, Decimal, str)):
            raise ValueError("Сума має бути числом або рядком, що представляє число.")

        try:
            dec_amount = Decimal(str(amount))
        except InvalidOperation:
            raise ValueError("Некоректний формат суми. Очікується число.")

        if not dec_amount.is_finite() or dec_amount <= 0:
            raise ValueError("Сума має бути скінченним додатнім числом.")

        self.amount = dec_amount

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Опис має бути непорожнім рядком.")
        self.description = description.strip()

    def get_amount(self):
        return self.amount

    def get_description(self):
        return self.description

    def process(self):
        print(f"Процес обробки платежу: {self.amount}")


class PaymentDecorator(Payment):
    def __init__(self, payment: Payment):
        if not isinstance(payment, Payment):
            raise ValueError("payment має бути екземпляром класу Payment.")
        self._payment = payment

    def get_amount(self):
        return self._payment.get_amount()

    def get_description(self):
        return self._payment.get_description()

    def process(self):
        return self._payment.process()


class CommissionDecorator(PaymentDecorator):
    def get_amount(self):
        base = self._payment.get_amount()
        return base + base * Decimal("2") / Decimal("100")

    def get_description(self):
        return f"{self._payment.get_description()} (+ комісія 2%)"

    def process(self):
        base = self._payment.get_amount()
        new_amount = self.get_amount()
        self._payment.process()
        print(f"{base} + 2% комісія = {new_amount}")


class TaxDecorator(PaymentDecorator):
    def get_amount(self):
        base = self._payment.get_amount()
        return base + base * Decimal("5") / Decimal("100")

    def get_description(self):
        return f"{self._payment.get_description()} (+ податок 5%)"

    def process(self):
        base = self._payment.get_amount()
        new_amount = self.get_amount()
        self._payment.process()
        print(f"{base} + 5% податок = {new_amount}")


class InsuranceDecorator(PaymentDecorator):
    def get_amount(self):
        return self._payment.get_amount() + Decimal("20")

    def get_description(self):
        return f"{self._payment.get_description()} (+ страхування 20)"

    def process(self):
        base = self._payment.get_amount()
        new_amount = self.get_amount()
        self._payment.process()
        print(f"{base} + 20 страхування = {new_amount}")


class LoggingDecorator(PaymentDecorator):
    def process(self):
        self._payment.process()
        print(f"Лог: підсумкова сума платежу {self.get_amount()}")


class NotificationDecorator(PaymentDecorator):
    def process(self):
        self._payment.process()
        print(f"Надіслано повідомлення про платіж; сума до сплати - {self.get_amount()}")
