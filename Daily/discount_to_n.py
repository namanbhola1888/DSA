class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.customers = 0
        self.price_map = dict(zip(products, prices))
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        bill = 0

        for i in range(len(product)):
            bill += self.price_map[product[i]] * amount[i]

        if self.customers % self.n == 0:
            return bill * (100 - self.discount) / 100

        return float(bill)



obj = Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100])

print(obj.getBill([1,2],[1,2]))
print(obj.getBill([3,7],[10,10]))
print(obj.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1]))