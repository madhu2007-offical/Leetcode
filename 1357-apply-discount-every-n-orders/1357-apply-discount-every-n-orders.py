class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount_multiplier = (100 - discount) / 100.0
        self.customer_count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        self.customer_count += 1
        total = sum(self.price_map[p] * a for p, a in zip(product, amount))
        if self.customer_count % self.n == 0:
            total *= self.discount_multiplier
        return float(total)