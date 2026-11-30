class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n, self.discount = n, discount
        self.price = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        bill = 0
        for i in range(len(amount)):
            bill+=self.price[product[i]] * amount[i] 
        if self.customers % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        return bill