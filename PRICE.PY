def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        D_amount = (discount_percent / 100) * price
        amount = price - D_amount
        return amount
    else:
        return price 

    initial_price = float(input("Please enter the original price: "))
    discount_percent = float(input("Please enter the discount percentage: "))

    total_amount = calculate_discount(original_price, discount_percent)

    if discount_percent >= 20:
        print(f"Total amount after {discount_percent}% discount: {total_amount:.2f}")
    else:
        print(f"No discount awarded! Total amount is: {total_amount:.2f}")


