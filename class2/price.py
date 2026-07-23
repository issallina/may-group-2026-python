discount = 0


def calculate_tax (price):
    tax = price * 0.1 
    return tax


def applyDiscount (price, discount_percenrage):
    discount = price * (discount_percenrage / 100)
    return discount

price = float(input("Enter the price: "))
tax = calculate_tax(price)


if price > 100 and price <= 200:
    discount = applyDiscount(price, 10)
elif price > 200:
    discount = applyDiscount(price, 20)



total_price = (price - discount) + tax

print("Total:", total_price) 









