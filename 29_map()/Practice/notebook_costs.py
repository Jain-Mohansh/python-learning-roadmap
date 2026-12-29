# Combine map() with lambda.

prices = [25, 40, 15]
quantities = [2, 1, 3]

costs = map(lambda price, count: price * count, prices, quantities)
print(list(costs))
