def calculate_discount(price, discount_percentage):
    if discount_percentage >= 20:
        discount_amount = (discount_percentage / 100) * price
        return price - discount_amount
    else:
        return price

price = float(input("Enter price: "))
discount_percentage = float(input("Enter discount percent: "))

final = calculate_discount(price, discount_percentage)

print("Final price is", final)
