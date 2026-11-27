# main.py
# Main program: gets the customer's order, then uses the functions in utils.py
# to calculate the bill and print the receipt.

from utils import calculate_total, print_receipt

# Input: customer name and the quantity of each item.
name = input("Customer name: ")
coffee = int(input("Coffee quantity: "))
tea = int(input("Tea quantity: "))
sandwich = int(input("Sandwich quantity: "))

# Process: calculate the total bill.
total = calculate_total(coffee, tea, sandwich)

# Output: print the receipt.
print_receipt(name, coffee, tea, sandwich, total)
