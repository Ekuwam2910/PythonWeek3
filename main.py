def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

try:
    original_price = float(input("$300000: $"))
    discount_percentage = float(input("30: "))
    
    final_price = calculate_discount(original_price, discount_percentage)
    
    if discount_percentage >= 20:
        print(f"Discount applied: {discount_percentage}%")
        print(f"Final price after discount: ${final_price:.2f}")
    else:
        print(f"No discount applied (discount must be 20% or higher)")
        print(f"Final price: ${final_price:.2f}")
        
except ValueError:
    print("Please enter valid numbers for price and discount percentage.")