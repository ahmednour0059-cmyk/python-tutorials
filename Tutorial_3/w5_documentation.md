# Tutorial 3 – Café Billing Program

## Scenario

A small café wants a simple program to calculate customer bills. The cashier currently calculates everything manually.

| Item | Price (RM) |
|---|:-:|
| Coffee | 8.50 |
| Tea | 6.00 |
| Sandwich | 12.00 |

---

## 1. Answer the Questions

### 1.1 Problem Statement

The café cashier calculates each customer's bill by hand, which is slow and can lead to mistakes. The café needs a Python program that takes the customer's name and the quantity of each item ordered, calculates the total bill automatically using the fixed menu prices, and prints a clear receipt.

### 1.2 Inputs

| Input | Data type | Example |
|---|---|---|
| Customer name | string | `Bobby` |
| Coffee quantity | integer | `3` |
| Tea quantity | integer | `3` |
| Sandwich quantity | integer | `2` |

### 1.3 Outputs

A receipt showing:
- The customer's name
- The quantity of coffee, tea and sandwich
- The total bill in RM, with 2 decimal places (e.g. `Total = RM 67.50`)

### 1.4 Typical Process Flow

1. Start the program.
2. Ask for the customer's name.
3. Ask for the quantity of coffee, tea and sandwich.
4. Calculate the total: `(coffee × 8.50) + (tea × 6.00) + (sandwich × 12.00)`.
5. Print the receipt with the name, quantities and total.
6. End.

```mermaid
flowchart TD
    A([Start]) --> B[/Input customer name/]
    B --> C[/Input coffee, tea, sandwich quantities/]
    C --> D["total = coffee×8.50 + tea×6.00 + sandwich×12.00"]
    D --> E[/Print receipt: name, quantities, total/]
    E --> F([End])
```

### 1.5 Constraints

- Prices are fixed: Coffee RM 8.50, Tea RM 6.00, Sandwich RM 12.00.
- Quantities must be whole numbers (integers) and cannot be negative.
- The menu has only these three items.
- The total must be shown in Ringgit Malaysia (RM) with 2 decimal places.
- The calculation logic must be in `utils.py`, and the program must be run from `main.py`.

---

## 2. Decomposition (Breaking the Problem into Smaller Tasks)

| Task | What it does | Where |
|---|---|---|
| 1. Get input | Ask for the customer name and the 3 quantities | `main.py` |
| 2. Store prices | Keep the price of each item as constants | `utils.py` |
| 3. Calculate total | Multiply each quantity by its price and add them up | `utils.py` → `calculate_total()` |
| 4. Print receipt | Display the name, quantities and total in receipt format | `utils.py` → `print_receipt()` |
| 5. Connect everything | Import the functions and call them in the right order | `main.py` |

Splitting the logic into functions makes each part easier to test, fix and reuse. For example, `calculate_total()` can be tested on its own without typing any input.

---

## 3. Pseudocode

```
FUNCTION calculate_total(coffee, tea, sandwich)
    total ← (coffee × 8.50) + (tea × 6.00) + (sandwich × 12.00)
    RETURN total
END FUNCTION

FUNCTION print_receipt(name, coffee, tea, sandwich, total)
    OUTPUT "===== RECEIPT ====="
    OUTPUT "Customer : " + name
    OUTPUT "Coffee   : " + coffee
    OUTPUT "Tea      : " + tea
    OUTPUT "Sandwich : " + sandwich
    OUTPUT "-------------------"
    OUTPUT "Total = RM " + total (2 decimal places)
END FUNCTION

BEGIN MAIN
    INPUT name
    INPUT coffee
    INPUT tea
    INPUT sandwich
    total ← calculate_total(coffee, tea, sandwich)
    print_receipt(name, coffee, tea, sandwich, total)
END MAIN
```

---

## 4. The Code

### 4.1 `utils.py` – logic functions

```python
COFFEE_PRICE = 8.50
TEA_PRICE = 6.00
SANDWICH_PRICE = 12.00


# this is a function for calculating
def calculate_total(coffee, tea, sandwich):
    total = (coffee * COFFEE_PRICE) + (tea * TEA_PRICE) + (sandwich * SANDWICH_PRICE)
    return total


# this is a function for printing the receipt
def print_receipt(name, coffee, tea, sandwich, total):
    print("\n===== RECEIPT =====")
    print("Customer :", name)
    print("Coffee   :", coffee)
    print("Tea      :", tea)
    print("Sandwich :", sandwich)
    print("-------------------")
    print(f"Total = RM {total:.2f}")
```

### 4.2 `main.py` – main program

```python
from utils import calculate_total, print_receipt

name = input("Customer name: ")
coffee = int(input("Coffee quantity: "))
tea = int(input("Tea quantity: "))
sandwich = int(input("Sandwich quantity: "))

total = calculate_total(coffee, tea, sandwich)
print_receipt(name, coffee, tea, sandwich, total)
```

Run it with:

```bash
python main.py
```

### Sample Run

**Input**
```
Customer name: Bobby
Coffee quantity: 3
Tea quantity: 3
Sandwich quantity: 2
```

**Output**
```
===== RECEIPT =====
Customer : Bobby
Coffee   : 3
Tea      : 3
Sandwich : 2
-------------------
Total = RM 67.50
```

Check: (3 × 8.50) + (3 × 6.00) + (2 × 12.00) = 25.50 + 18.00 + 24.00 = **RM 67.50**
