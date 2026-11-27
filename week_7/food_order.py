# food_order.py
# Logic for calculating the total of a food order, with input validation.


def calculate_total(price, quantity):
    # Validate price: it must be a number (int or float) and greater than 0.
    if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
        return "invalid price"

    # Validate quantity: it must be a whole number (int) and at least 1.
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        return "invalid quantity"

    # Both inputs are valid, so return price x quantity.
    return price * quantity
