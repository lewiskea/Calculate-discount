# Function to calculate final price after applying discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:  # Check if discount is 20% or more
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied


# Prompt user for input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(price, discount_percent)

    if final_price < price:
        print(f"The final price after applying a {discount_percent}% discount is: ${final_price:.2f}")
    else:
        print(f"No discount applied. The price remains: ${price:.2f}")
except ValueError:
    print("Please enter valid numeric values for price and discount percentage.")
