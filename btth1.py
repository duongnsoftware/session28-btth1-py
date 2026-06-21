from abc import ABC, abstractmethod

# ================= Base Abstract Class =================
class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number! Must be 10 digits.")
        self.account_number = account_number
        self.owner_name = owner_name.strip().upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    def _update_balance(self, amount):
        self.__balance += amount

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    # Operator Overloading
    def __add__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance + other.balance
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance < other.balance
        return NotImplemented


# ================= Savings Account =================
class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self._update_balance(amount)

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee
        if self.balance >= total:
            self._update_balance(-total)
            print(f"Withdraw successful! Fee: {fee}")
        else:
            print("Insufficient balance!")

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._update_balance(interest)
        print(f"Interest applied: {interest}")


# ================= Credit Account =================
class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit):
        super().__init__(account_number, owner_name)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._update_balance(amount)

    def withdraw(self, amount):
        if self.balance - amount >= -self.credit_limit:
            self._update_balance(-amount)
            print("Withdraw successful! (Overdraft allowed)")
        else:
            raise ValueError("Exceeded credit limit!")


# ================= Digital Premium Mixin =================
class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5_000_000:
            cashback = amount * 0.01
            self._update_balance(cashback)
            print(f"[Premium Cashback]: {cashback} VND credited!")


# ================= Hybrid Account =================
class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def deposit(self, amount):
        super().deposit(amount)
        self.cashback_reward(amount)


# ================= Duck Typing Payment Gateways =================
class VNPayGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)
        print("[VNPay] Payment executed successfully!")

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)
        print("[ViettelMoney] Payment executed successfully!")

def process_payment(payment_gateway, account, amount):
    try:
        payment_gateway.execute_pay(account, amount)
    except AttributeError:
        print("Invalid payment gateway!")


# ================= Edge Cases Demo =================
if __name__ == "__main__":
    try:
        acc = BaseAccount("0123456789", "Test")  # Trap 1
    except TypeError:
        print("Cannot instantiate abstract class BaseAccount!")

    sa = SavingsAccount("0123456789", "hoang van duc", 0.06)
    sa.deposit(10_000_000)
    sa.withdraw(1_000_000)
    sa.apply_interest()

    ca = CreditAccount("1111111111", "tran thi binh", 20_000_000)
    ca.withdraw(5_000_000)

    ha = HybridAccount("2222222222", "nguyen van a", 0.05)
    ha.deposit(6_000_000)

    # Operator Overloading
    print("Compare:", sa < ca)
    print("Total:", sa + ca)

    # Duck Typing
    process_payment(VNPayGateway(), sa, 500_000)
