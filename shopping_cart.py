from discount_strategies import DiscountStrategy

class ShoppingCart:
    def __init__(self, base_price: float):
        self.base_price = base_price

    def apply_discount(self, strategy: DiscountStrategy) -> float:
        discount = strategy.calculate_discount(self.base_price)
        final_price = self.base_price - discount
        print(f"Original price: {self.base_price}, Final price: {round(final_price, 2)}\n")
        return round(final_price, 2)
