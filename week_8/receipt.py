# receipt.py
# Receipt module: calculates the charges and prints the receipt.


def print_receipt(name, food, quantity, price, delivery_charges):
    # Calculations
    subtotal = quantity * price                 # cost of the food only
    service_charge = subtotal * 0.05            # 5% service charge
    grand_total = subtotal + service_charge + delivery_charges

    print("\n========== RECEIPT ==========")

    # Order details
    print(f"Customer : {name}")
    print(f"Food     : {food}")
    print(f"Quantity : {quantity}")
    print(f"Price    : RM {price:.2f}")
    print("-----------------------------")

    # Charges
    print(f"Subtotal : RM {subtotal:.2f}")
    print(f"Service Charge (5%) : RM {service_charge:.2f}")
    print(f"Delivery Charge : RM {delivery_charges:.2f}")
    print("-----------------------------")

    print(f"TOTAL    : RM {grand_total:.2f}")
    print("=============================")
