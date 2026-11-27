# utils.py
# Logic functions for the cafe billing program.

# Prices of each item in RM (fixed menu).
COFFEE_PRICE = 8.50
TEA_PRICE = 6.00
SANDWICH_PRICE = 12.00


# this is a function for calculating
def calculate_total(coffee, tea, sandwich):
    # Multiply each quantity by its price, then add the three subtotals together.
    total = (coffee * COFFEE_PRICE) + (tea * TEA_PRICE) + (sandwich * SANDWICH_PRICE)
    return total


# this is a function for printing the receipt
def print_receipt(name, coffee, tea, sandwich, total):
    print("\n===== RECEIPT =====")
    # Show the customer's name and the quantity of each item.
    print("Customer :", name)
    print("Coffee   :", coffee)
    print("Tea      :", tea)
    print("Sandwich :", sandwich)
    print("-------------------")
    # Show the total with 2 decimal places, e.g. RM 67.50
    print(f"Total = RM {total:.2f}")
