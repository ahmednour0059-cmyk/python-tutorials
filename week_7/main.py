# main.py
# Main program: reads the price and quantity from the customer,
# then uses calculate_total() from food_order.py to get the total payment.

from food_order import calculate_total


def main():
    # Input: read price and quantity. try/except stops the program from
    # crashing when the user types letters or symbols (ValueError).
    try:
        price = float(input("Price (RM): "))
        quantity = int(input("Quantity: "))
    except ValueError:
        print("Error: please enter a number for price and a whole number for quantity.")
        return

    # Process: calculate the total (also checks for negative or zero values).
    total = calculate_total(price, quantity)

    # Output: if calculate_total() returned an error message, show it instead of the total.
    if isinstance(total, str):
        print("Error:", total)
    else:
        print(f"Total Payment = RM {total:.2f}")


# Run main() only when this file is executed directly (not when it is imported).
if __name__ == "__main__":
    main()
