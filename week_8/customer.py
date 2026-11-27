# customer.py
# Customer module: collects the customer's order details.


def get_customer():
    print("=== Customer Information ===")

    # Input: customer name, food, quantity, price per item and delivery choice.
    name = input("Customer Name : ")
    food = input("Food Ordered (Cake/Muffin) : ")
    quantity = int(input("Quantity : "))
    price = float(input("Price per Item (RM): "))
    delivery = input("Delivery (Y/N): ")

    # if-else: delivery costs RM 5.00 if the customer chooses Y, otherwise it is free.
    if delivery.strip().upper() == "Y":
        delivery_charges = 5.00
    else:
        delivery_charges = 0.00

    return name, food, quantity, price, delivery_charges
