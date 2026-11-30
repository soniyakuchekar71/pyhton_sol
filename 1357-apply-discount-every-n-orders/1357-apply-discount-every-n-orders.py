
class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.prices = {}

        for i in range(len(products)):
            self.prices[products[i]] = prices[i]

        self.count = 0

    def getBill(self, product, amount):
        total = 0

        for i in range(len(product)):
            total += self.prices[product[i]] * amount[i]

        self.count += 1

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total
