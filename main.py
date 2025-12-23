from shopping_cart import ShoppingCart
from discount_strategies import PercentageDiscount, FixedAmountDiscount, TimeBasedDiscount

def main():
    base_price = 1000
    cart = ShoppingCart(base_price)

    # 1. Percentage discount (20%)
    cart.apply_discount(PercentageDiscount(20))

    # 2. Fixed discount (150)
    cart.apply_discount(FixedAmountDiscount(150))

    # 3. Time-based discount (hour=14 → 5%)
    cart.apply_discount(TimeBasedDiscount(current_hour=14))

    # 4. Time-based discount (hour=19 → 20%)
    cart.apply_discount(TimeBasedDiscount(current_hour=19))

if __name__ == "__main__":
    main()
