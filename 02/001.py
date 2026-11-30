from decimal import Decimal, InvalidOperation


class BankAccount:
    def __init__(self, owner, account_number, _balance=0):
        self.owner = owner
        self.account_number = account_number
        parsed_balance = self._parse_amount(_balance)
        if parsed_balance is None or parsed_balance < 0:
            if parsed_balance is not None and parsed_balance < 0:
                print("Баланс не може бути від'ємним, встановлено 0.")
            parsed_balance = Decimal("0")
        self._balance = parsed_balance

    @staticmethod
    def _parse_amount(amount):
        if isinstance(amount, bool):
            print("Сума не може бути логічним значенням (bool).")
            return None

        if isinstance(amount, (int, float, Decimal)):
            parsed = Decimal(str(amount))
        elif isinstance(amount, str):
            cleaned = amount.strip().replace(",", ".")
            if not cleaned:
                print("Сума не може бути порожнім рядком.")
                return None
            try:
                parsed = Decimal(cleaned)
            except InvalidOperation:
                print(f"Некоректний формат суми: '{amount}'. Очікується число.")
                return None
        else:
            print(f"Непідтримуваний тип суми: {type(amount).__name__}.")
            return None

        if not parsed.is_finite():
            print("Сума має бути скінченним числом.")
            return None

        return parsed

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        amount_dec = self._parse_amount(amount)
        if amount_dec is None:
            return False
        if amount_dec <= 0:
            print("Сума депозиту має бути додатньою.")
            return False
        self._balance += amount_dec
        return True

    def withdraw(self, amount):
        amount_dec = self._parse_amount(amount)
        if amount_dec is None:
            return False
        if amount_dec <= 0:
            print("Сума зняття має бути додатньою.")
            return False
        if amount_dec > self._balance:
            print("Недостатньо коштів на рахунку.")
            return False
        self._balance -= amount_dec
        return True

    def transfer(self, amount, target_account):
        if not isinstance(target_account, BankAccount):
            print("Цільовий рахунок має бути об'єктом BankAccount.")
            return False
        amount_dec = self._parse_amount(amount)
        if amount_dec is None:
            return False
        if self is target_account or self.account_number == target_account.account_number:
            print("Неможливо перевести кошти на той самий рахунок.")
            return False
        if amount_dec <= 0:
            print("Сума переказу має бути додатньою.")
            return False

        available_funds = self._balance + getattr(self, "overdraft_limit", Decimal("0"))
        if amount_dec > available_funds:
            print("Недостатньо коштів на рахунку для переказу.")
            return False

        self._balance -= amount_dec
        target_account._balance += amount_dec
        return True

    def __str__(self):
        return f"Власник: {self.owner}, Номер рахунку: {self.account_number}, Баланс: {self._balance:.2f}"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance


class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, _balance=0, interest_rate=0):
        super().__init__(owner, account_number, _balance)
        parsed_rate = self._parse_amount(interest_rate)
        if parsed_rate is None or parsed_rate < 0:
            if parsed_rate is not None and parsed_rate < 0:
                print("Відсоткова ставка не може бути від'ємною, встановлено 0.")
            parsed_rate = Decimal("0")
        self.interest_rate = parsed_rate

    def add_interest(self):
        if self.interest_rate <= 0:
            print("Відсоткова ставка має бути більшою за 0.")
            return False
        if self._balance <= 0:
            print("Недостатньо коштів на рахунку для нарахування відсотків.")
            return False
        interest = self._balance * (self.interest_rate / Decimal("100"))
        self._balance += interest
        return True


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, _balance=0, overdraft_limit=0):
        super().__init__(owner, account_number, _balance)
        parsed_limit = self._parse_amount(overdraft_limit)
        if parsed_limit is None or parsed_limit < 0:
            if parsed_limit is not None and parsed_limit < 0:
                print("Ліміт овердрафту не може бути від'ємним, встановлено 0.")
            parsed_limit = Decimal("0")
        self.overdraft_limit = parsed_limit

    def withdraw(self, amount):
        amount_dec = self._parse_amount(amount)
        if amount_dec is None:
            return False
        if amount_dec <= 0:
            print("Сума зняття має бути додатньою.")
            return False
        if amount_dec > (self._balance + self.overdraft_limit):
            print("Перевищено ліміт овердрафту.")
            return False
        self._balance -= amount_dec
        return True


if __name__ == "__main__":
    acc1 = BankAccount("Олександр", "UA1001", 500)
    acc2 = BankAccount("Марія", "UA1002", 200)
    savings = SavingsAccount("Олександр", "UA2001", 1000, interest_rate=10)
    business = BusinessAccount("ТОВ Лідер", "UA3001", 300, overdraft_limit=700)

    print("--- Початковий стан ---")
    print(acc1)
    print(acc2)
    print(savings)
    print(business)

    print("\n--- Операції ---")
    acc1.deposit(250)
    acc2.withdraw(50)
    acc1.transfer(150, acc2)
    savings.add_interest()
    business.withdraw(800)

    print(acc1)
    print(acc2)
    print(savings)
    print(business)

    print("\n--- Порівняння ---")
    print("acc1 == acc2:", acc1 == acc2)
    print("acc1 < acc2:", acc1 < acc2)

    print("\n--- Заборонені дії ---")
    acc1.deposit(-100)
    acc1.withdraw(10000)
    acc1.transfer(50, acc1)
    business.withdraw(500)