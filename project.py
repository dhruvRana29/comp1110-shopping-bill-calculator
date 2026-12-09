"""A simple shopping bill calculator."""


def calculate_subtotal(totals):
    """Calculate the subtotal of all products."""
    return sum(totals)


def calculate_discount(subtotal):
    """Calculate the discount if the subtotal is at least $100."""
    if subtotal >= 100:
        return round(subtotal * 0.10, 2)
    else:
        return 0


def calculate_tax(amount):
    """Calculate a simulated 5% sales tax."""
    return round(amount * 0.05, 2)


def main():
    """Collect product quantities and display the receipt."""
    print("Welcome to the Shopping Bill Calculator!")

    # Store product names and prices.
    products = ["Milk", "Bread", "Rice"]
    prices = [5, 3, 15]

    quantities = []
    totals = []

    # Collect the quantity of each product.
    for i in range(len(products)):
        print(f"{products[i]} - ${prices[i]:.2f}")
        quantity = input("Enter quantity (0-999): ")

        # Validate the user input.
        while not quantity.isdecimal() or len(quantity) > 3:
            quantity = input("Enter a whole number from 0 to 999: ")

        quantity = int(quantity)
        quantities.append(quantity)
        totals.append(prices[i] * quantity)

    # Calculate the subtotal, discount, tax and final bill.
    subtotal = calculate_subtotal(totals)
    discount = calculate_discount(subtotal)
    amount = subtotal - discount
    tax = calculate_tax(amount)
    final_total = round(amount + tax, 2)

    # Display the receipt.
    print("\n----- RECEIPT -----")

    for i in range(len(products)):
        print(f"{products[i]} x {quantities[i]}: ${totals[i]:.2f}")

    print(f"Total items: {sum(quantities)}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: ${discount:.2f}")
    print(f"After discount: ${amount:.2f}")
    print(f"Tax (5%): ${tax:.2f}")
    print(f"Final total: ${final_total:.2f}")
    print("Thank you for shopping!")


if __name__ == "__main__":
    main()