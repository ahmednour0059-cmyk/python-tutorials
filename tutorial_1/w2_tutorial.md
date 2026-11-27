# Tutorial 1 – Movie Theater Admission Policy

## Scenario

A movie theater lets a person enter if:

- The user is **13 years old or older**, **OR**
- The user is **accompanied by an adult**, **AND**
- The user **must have a valid ticket**.

Boolean expression:

```
allowed = (age >= 13 OR accompanied_by_adult) AND has_valid_ticket
```

The ticket is required in every case. Age and adult company are the two alternatives, so only one of them needs to be true.

---

## 1. Identify the Components

### 1.1 Inputs

| Input | Data type | Description |
|---|---|---|
| `age` | Integer | The user's age in years |
| `accompanied_by_adult` | Boolean (True/False) | Whether an adult is with the user |
| `has_valid_ticket` | Boolean (True/False) | Whether the user has a valid ticket |

### 1.2 Process

1. Check whether `age >= 13` (call this **A**).
2. Check whether the user is accompanied by an adult (**B**).
3. Combine them with **OR**: `A OR B`.
4. Check whether the user has a valid ticket (**C**).
5. Combine the result with **AND**: `(A OR B) AND C`.
6. If the result is True, allow entry. Otherwise, deny entry.

### 1.3 Output

A message saying either **"Entry allowed"** or **"Entry denied"**.

---

## 2. Design the Algorithm

### 2.1 Diagram (Flowchart)

```mermaid
flowchart TD
    S([Start]) --> I[/Input age, accompanied_by_adult, has_valid_ticket/]
    I --> T{has_valid_ticket?}
    T -- No --> D[/Output: Entry denied/]
    T -- Yes --> A{age >= 13?}
    A -- Yes --> OK[/Output: Entry allowed/]
    A -- No --> B{accompanied_by_adult?}
    B -- Yes --> OK
    B -- No --> D
    OK --> E([End])
    D --> E
```

> The same flowchart can be redrawn in draw.io or Canva and exported as an image if your lecturer wants a picture file.

### 2.2 Truth Table

- **A** = age >= 13
- **B** = accompanied by adult
- **C** = has valid ticket

| A (age ≥ 13) | B (with adult) | C (valid ticket) | A OR B | (A OR B) AND C | Result |
|:-:|:-:|:-:|:-:|:-:|---|
| F | F | F | F | **F** | Denied |
| F | F | T | F | **F** | Denied |
| F | T | F | T | **F** | Denied |
| F | T | T | T | **T** | Allowed |
| T | F | F | T | **F** | Denied |
| T | F | T | T | **T** | Allowed |
| T | T | F | T | **F** | Denied |
| T | T | T | T | **T** | Allowed |

Only **3 of the 8** combinations allow entry. Every one of them has a valid ticket.

### 2.3 Algorithm (Step-by-Step Solution)

1. Start.
2. Read the user's `age`.
3. Read whether the user is `accompanied_by_adult` (yes/no).
4. Read whether the user `has_valid_ticket` (yes/no).
5. Set `age_ok` to True if `age >= 13`, otherwise False.
6. Set `eligible` to `age_ok OR accompanied_by_adult`.
7. If `eligible AND has_valid_ticket` is True, display "Entry allowed".
8. Otherwise, display "Entry denied".
9. End.

### 2.4 Pseudocode

```
BEGIN
    INPUT age
    INPUT accompanied_by_adult      // True or False
    INPUT has_valid_ticket          // True or False

    age_ok   ← (age >= 13)
    eligible ← age_ok OR accompanied_by_adult

    IF eligible AND has_valid_ticket THEN
        OUTPUT "Entry allowed"
    ELSE
        OUTPUT "Entry denied"
    ENDIF
END
```

#### Python version (optional)

```python
age = int(input("Enter age: "))
accompanied_by_adult = input("Accompanied by an adult? (y/n): ").strip().lower() == "y"
has_valid_ticket = input("Have a valid ticket? (y/n): ").strip().lower() == "y"

if (age >= 13 or accompanied_by_adult) and has_valid_ticket:
    print("Entry allowed")
else:
    print("Entry denied")
```

---

## 3. Evaluate Expression

### 3.1 Test with Input Samples

| Test | age | with adult | valid ticket | (age ≥ 13 OR adult) AND ticket | Expected output |
|:-:|:-:|:-:|:-:|---|---|
| 1 | 15 | False | True | (T OR F) AND T = T | Entry allowed |
| 2 | 10 | True | True | (F OR T) AND T = T | Entry allowed |
| 3 | 10 | False | True | (F OR F) AND T = F | Entry denied |
| 4 | 20 | True | False | (T OR T) AND F = F | Entry denied |
| 5 | 13 | False | True | (T OR F) AND T = T | Entry allowed (boundary: exactly 13) |
| 6 | 12 | False | False | (F OR F) AND F = F | Entry denied |

Test 5 checks the boundary value: a 13-year-old is allowed because the rule is "13 **or older**" (`>=`), not "older than 13" (`>`).

---

## 4. Update Files Using Git & Push into Repository

```bash
git init                                   # only needed the first time
git status
git add tutorial_1/w2_tutorial.md
git commit -m "Add tutorial 1: movie theater admission algorithm"
git push
```
