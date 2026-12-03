class Cashier(object):

    def __init__(self, n, discount, products, prices):

        self.n = n
        self.discount = discount

        self.product_prices = {}

        for product, price in zip(products, prices):
            self.product_prices[product] = price

        self.customer_count = 0

    def getBill(self, product, amount):

        self.customer_count += 1

        total = 0

        for i in range(len(product)):

            total += self.product_prices[product[i]] * amount[i]

        if self.customer_count % self.n == 0:

            total = total * (100 - self.discount) / 100.0

        return float(total)