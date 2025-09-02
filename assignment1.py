def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    else:
        return price
    

price = input("Enter the price: ")
discount_percent = input("Enter the discount percentage: ")
final_price = calculate_discount(float(price), float(discount_percent))
print("The final price after discount is: " + str(final_price))

