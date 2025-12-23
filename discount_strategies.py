from abc import ABC, abstractmethod
from datetime import datetime

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate_discount(self, base_price: float) -> float:
        pass

class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage: float):
        self.percentage = percentage

    def calculate_discount(self, base_price: float) -> float:
        discount = base_price * self.percentage / 100
        saved = round(discount, 2)
        print(f"[DISCOUNT] Applied {self.percentage}% discount, saved: {saved}")
        return discount

class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount: float):
        self.amount = amount

    def calculate_discount(self, base_price: float) -> float:
        discount = min(self.amount, base_price)
        saved = round(discount, 2)
        print(f"[DISCOUNT] Applied fixed discount -{self.amount}, saved: {saved}")
        return discount

class TimeBasedDiscount(DiscountStrategy):
    def __init__(self, current_hour: int = None):
        self.current_hour = current_hour if current_hour is not None else datetime.now().hour

    def calculate_discount(self, base_price: float) -> float:
        if 18 <= self.current_hour <= 20:
            percentage = 20
        else:
            percentage = 5
        discount = base_price * percentage / 100
        saved = round(discount, 2)
        print(f"[DISCOUNT] Applied time-based discount (hour={self.current_hour}), saved: {saved}")
        return discount
