# Week 8 – Food Delivery Receipt Generator

A small backend component of a **Food Delivery System** that collects a customer's order and prints a receipt with the subtotal, a 5% service charge, an optional delivery charge and the grand total.

---

## 1. Purpose of the Application

The UI team has not finished the graphical interface yet, so this program provides the **backend receipt generator** that the interface will use later. It:

- Collects the customer's name, the food ordered (Cake/Muffin), the quantity, the price per item, and whether they want delivery.
- Calculates the **subtotal** (quantity × price), a **5% service charge**, and a **RM 5.00 delivery charge** (only if delivery is chosen).
- Prints a clear, formatted receipt with the **grand total**.

Following industry practice, each responsibility is placed in its own module instead of writing everything in one file:

| Module | Responsibility |
|---|---|
| `customer.py` | `get_customer()` – reads the customer's order and decides the delivery charge (if-else) |
| `receipt.py` | `print_receipt()` – calculates subtotal, service charge and grand total, then prints the receipt |
| `main.py` | `main()` – the entry point that imports both modules and connects them |

---

## 2. Tech Stack

| Technology | Use |
|---|---|
| **Python 3** | Programming language |
| **Python modules** (`import`) | Splitting the program into `customer`, `receipt` and `main` |
| **Command line / terminal** | Running the program and entering input |
| **Git & GitHub** | Version control and submission |

No external libraries are needed; the program uses only built-in Python features (`input()`, `print()`, f-strings).

---

## 3. How to Use

1. Make sure **Python 3** is installed:
   ```bash
   python --version
   ```
2. Open a terminal inside the `week_8` folder. All three `.py` files must be in the same folder.
3. Run the program:
   ```bash
   python main.py
   ```
4. Enter the order details when asked:

   | Prompt | Example |
   |---|---|
   | Customer Name | `izzad` |
   | Food Ordered (Cake/Muffin) | `Cake` |
   | Quantity | `2` |
   | Price per Item (RM) | `3.00` |
   | Delivery (Y/N) | `Y` (adds RM 5.00) or `N` (no delivery charge) |

5. The receipt is printed automatically.

### How the total is calculated

```
subtotal        = quantity × price
service_charge  = subtotal × 0.05
grand_total     = subtotal + service_charge + delivery_charges
```

Example: 2 × RM 3.00 = **RM 6.00** → service charge **RM 0.30** → delivery **RM 5.00** → total **RM 11.30**.

---

## 4. Demonstration

![Demo of the receipt generator](demo.gif)

### Sample input
```
=== Customer Information ===
Customer Name : izzad
Food Ordered (Cake/Muffin) : Cake
Quantity : 2
Price per Item (RM): 3.00
Delivery (Y/N): Y
```

### Sample output
```
========== RECEIPT ==========
Customer : izzad
Food     : Cake
Quantity : 2
Price    : RM 3.00
-----------------------------
Subtotal : RM 6.00
Service Charge (5%) : RM 0.30
Delivery Charge : RM 5.00
-----------------------------
TOTAL    : RM 11.30
=============================
```
