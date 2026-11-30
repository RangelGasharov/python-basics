class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.current_count = 0
        self.discount = discount
        self.product_prices = {}

        for i in range(len(products)):
            self.product_prices[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        current_amount = 0
        current_discount = 0
        self.current_count += 1

        if self.current_count == self.n:
            self.current_count = 0
            current_discount = self.discount

        for i in range(len(product)):
            current_amount += self.product_prices[product[i]] * amount[i]

        return current_amount * ((100 - current_discount) / 100)
