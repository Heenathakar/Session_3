def total_cart_amount(prices):
    total = float(prices[0]) + float(prices[1]) + float(prices[2])
    return total

result = total_cart_amount(['199.99', '49', '350.75'])
print(result)