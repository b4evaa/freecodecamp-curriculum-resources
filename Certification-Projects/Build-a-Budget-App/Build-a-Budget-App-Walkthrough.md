# Budget App — Python Project Walkthrough

**Certification Project | freeCodeCamp Python Certification**

## 1. Project Overview

The Budget App project introduces Object-Oriented Programming (OOP) through the creation of a budgeting system.

The program allows users to create budget categories, record deposits and withdrawals, transfer funds between categories, calculate balances, and generate a visual spending chart.

The implementation consists of two main components:

- `Category` — a class that manages individual budget categories and their transactions.
- `create_spend_chart()` — a function that calculates spending percentages and generates a vertical spending chart.

The project demonstrates how Python classes, objects, methods, dictionaries and string formatting can work together to build a practical application.

---

## 2. The Category Class

```python
class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
```

The `Category` class acts as a blueprint for creating budget categories.

For example, a user might create categories such as Food, Clothing and Auto.

### Understanding the constructor

The `__init__()` method is a special method that runs automatically whenever a new instance of the class is created.

- `self` refers to the particular object being created.
- `name` is the name supplied when creating the category.
- `self.name` stores the category name as an instance attribute.
- `self.ledger` creates an empty list that will store the category's financial transactions.

Each category gets its own name and ledger.

**Example:**

```python
food = Category("Food")
clothing = Category("Clothing")
```

These are two separate instances of the same class.

---

## 3. The Deposit Method

```python
def deposit(self, amount, description=""):
    self.ledger.append({
        'amount': amount,
        'description': description
    })
```

The `deposit()` method records money being added to a category.

It accepts two parameters:

- `amount` — the amount of money deposited.
- `description` — an optional explanation of the transaction.

The description defaults to an empty string if none is provided.

The transaction is stored as a dictionary containing two key-value pairs:

- `'amount'` stores the deposited amount.
- `'description'` stores the transaction description.

The `.append()` method adds this dictionary to the category's ledger list.

**Example:**

```python
food.deposit(1000, "initial deposit")
food.deposit(50)
```

The first deposit includes a description, while the second uses the default empty description.

---

## 4. The Withdraw Method

```python
def withdraw(self, amount, description=""):
    if not self.check_funds(amount):
        return False

    self.ledger.append({
        'amount': -amount,
        'description': description
    })
    return True
```

The `withdraw()` method records money being removed from a category.

Before recording the withdrawal, it checks whether sufficient funds are available.

### Understanding the logic

1. `self.check_funds(amount)` checks whether the category has enough money.
2. The `not` operator reverses the result of that check.
3. If there are insufficient funds, the method returns `False`.
4. Otherwise, the withdrawal is added to the ledger.
5. The amount is stored as a negative number to represent money leaving the category.
6. The method returns `True` to indicate that the withdrawal succeeded.

**Example:**

```python
food.withdraw(10.15, "groceries")
```

A successful withdrawal is recorded as `-10.15`.

This approach allows deposits and withdrawals to be combined when calculating the balance.

---

## 5. The Get Balance Method

```python
def get_balance(self):
    return sum(item['amount'] for item in self.ledger)
```

This method calculates the current balance of a category.

It uses:

- `sum()` to add the transaction amounts.
- A generator expression to retrieve the `'amount'` value from each dictionary in the ledger.

Since deposits are positive and withdrawals are negative, adding all transactions produces the remaining balance.

**Example:**

If the ledger contains:

```python
[
    {'amount': 1000, 'description': 'initial deposit'},
    {'amount': -100, 'description': 'groceries'}
]
```

The resulting balance is `900`.

---

## 6. The Transfer Method

```python
def transfer(self, amount, transfer_category):
    if not self.check_funds(amount):
        return False

    self.withdraw(amount, f"Transfer to {transfer_category.name}")
    transfer_category.deposit(amount, f"Transfer from {self.name}")
    return True
```

The `transfer()` method moves money from one budget category to another.

It accepts:

- `amount` — the amount being transferred.
- `transfer_category` — the destination category object.

### Understanding the process

1. The method checks whether the source category has sufficient funds.
2. If the funds are insufficient, it returns `False`.
3. It withdraws the specified amount from the current category.
4. It deposits the same amount into the destination category.
5. Both transactions receive descriptions identifying the other category.
6. It returns `True` when the transfer succeeds.

**Example:**

```python
food.transfer(50, clothing)
```

This creates two corresponding transactions:

- Food records a withdrawal of 50.
- Clothing records a deposit of 50.

The transfer therefore changes the distribution of money without creating or destroying money.

---

## 7. The Check Funds Method

```python
def check_funds(self, amount):
    return amount <= self.get_balance()
```

This method determines whether a category has enough money for a requested transaction.

It compares the requested amount with the current balance.

- If the requested amount is less than or equal to the balance, it returns `True`.
- Otherwise, it returns `False`.

The method is reused by both `withdraw()` and `transfer()`, avoiding the need to repeat the same balance-checking logic.

---

## 8. The String Representation Method

```python
def __str__(self):
    title = f"{self.name:*^30}\n"
    entries = ""

    for item in self.ledger:
        description = item["description"][:23]
        amount = f"{item['amount']:.2f}"

        entries += f"{description:<23}{amount:>7}\n"

    total = f"Total: {self.get_balance():.2f}"

    return title + entries + total
```

The `__str__()` method controls how a category object is displayed when converted into a string or passed to `print()`.

### Formatting the category heading

```python
title = f"{self.name:*^30}\n"
```

This uses formatted string syntax to centre the category name within 30 characters, filling the remaining space with asterisks.

- `*` specifies the padding character.
- `^` centres the text.
- `30` specifies the total width.

### Formatting the ledger entries

```python
for item in self.ledger:
    description = item["description"][:23]
    amount = f"{item['amount']:.2f}"

    entries += f"{description:<23}{amount:>7}\n"
```

The loop iterates through each transaction in the ledger.

- `[:23]` limits the description to 23 characters.
- `:.2f` formats the amount to two decimal places.
- `<23` left-aligns the description within 23 characters.
- `>7` right-aligns the amount within seven characters.
- `\n` adds a new line after each transaction.

Finally, the method calculates the balance and combines the heading, transaction entries and total into one string.

---

## 9. The Create Spend Chart Function

```python
def create_spend_chart(categories):
    spending = []
```

This function generates a vertical chart showing how spending is distributed across the supplied budget categories.

It accepts a list of category objects.

The `spending` list will store the total amount spent in each category.

### 9.1 Calculating spending per category

```python
for category in categories:
    category_spending = 0

    for item in category.ledger:
        if item["amount"] < 0:
            category_spending += abs(item["amount"])

    spending.append(category_spending)
```

The outer loop iterates through each category.

The inner loop examines every transaction in that category's ledger.

The condition:

```python
if item["amount"] < 0:
```

identifies withdrawals because withdrawals are stored as negative values.

The `abs()` function converts the negative amount into a positive value before adding it to the spending total.

The completed spending amount is then appended to the `spending` list.

### 9.2 Calculating total spending

```python
total_spending = sum(spending)
percentages = []
```

The `sum()` function calculates the combined spending across all categories.

An empty list called `percentages` is created to store each category's percentage of the total spending.

### 9.3 Calculating percentages

```python
for amount in spending:
    if total_spending > 0:
        percentage = int((amount / total_spending) * 100)
        percentage = (percentage // 10) * 10
    else:
        percentage = 0

    percentages.append(percentage)
```

Each category's spending is divided by the total spending and multiplied by 100.

The `int()` function converts the percentage into an integer.

The following expression rounds the result down to the nearest multiple of 10:

```python
percentage = (percentage // 10) * 10
```

For example:

- 89% becomes 80%.
- 65% becomes 60%.
- 32% becomes 30%.

The `if total_spending > 0` condition prevents division by zero when no money has been spent.

Each calculated percentage is appended to the `percentages` list.

### 9.4 Creating the chart heading

```python
chart = "Percentage spent by category\n"
```

This initialises the chart with its heading.

### 9.5 Generating the percentage axis

```python
for level in range(100, -1, -10):
    chart += f"{level:>3}|"

    for percentage in percentages:
        if percentage >= level:
            chart += " o "
        else:
            chart += "   "

    chart += " \n"
```

The outer loop generates percentage levels from 100 down to 0, in intervals of 10.

The `range()` function uses:

- `100` as the starting value.
- `-1` as the stopping boundary.
- `-10` as the step.

The `level` value represents the percentage currently being drawn.

For every category, the inner loop checks whether its spending percentage reaches that level.

- If it does, the chart adds `" o "`.
- If it does not, the chart adds three blank spaces.

This creates the vertical columns of the spending chart.

The formatting expression:

```python
f"{level:>3}|"
```

right-aligns the percentage label within three characters before adding the vertical axis separator.

### 9.6 Drawing the horizontal line

```python
chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
```

This creates the horizontal separator beneath the percentage chart.

The multiplication operator repeats the hyphen character according to the number of categories.

Each category occupies three character positions in the chart.

### 9.7 Finding the longest category name

```python
max_length = max(
    (len(category.name) for category in categories),
    default=0
)
```

The `max()` function determines the length of the longest category name.

The generator expression:

```python
(len(category.name) for category in categories)
```

calculates the length of every category name.

`default=0` provides a fallback value if the categories list is empty.

### 9.8 Displaying category names vertically

```python
for i in range(max_length):
    chart += "     "

    for category in categories:
        if i < len(category.name):
            chart += category.name[i] + "  "
        else:
            chart += "   "

    chart += "\n"
```

This section prints the category names vertically beneath their respective chart columns.

The outer loop moves through the character positions of the longest category name.

The inner loop visits each category and retrieves the character at the current position using:

```python
category.name[i]
```

If a category name is shorter than the current position, blank spaces are added instead.

This keeps the names aligned with their corresponding spending columns.

Finally:

```python
return chart.rstrip("\n")
```

The `rstrip()` method removes the trailing newline character from the completed chart before returning it.

---

## 10. Testing the Implementation

The final section of the code creates sample categories and tests the methods.

### Creating categories and recording deposits

```python
food = Category("Food")
food.deposit(1000, "initial deposit")
food.deposit(50)
```

This creates a Food category and records two deposits.

### Testing withdrawals

```python
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")
overdraft_attempt = food.withdraw(2000, "expensive dinner")
```

The first two withdrawals should succeed.

The third withdrawal should fail because the requested amount exceeds the available balance.

### Testing transfers

```python
clothing = Category("Clothing")
transfer_success = food.transfer(50, clothing)
transfer_fail = clothing.transfer(500, food)
```

These statements test both a successful and an unsuccessful transfer.

### Testing another category

```python
clothing.withdraw(25.55)

auto = Category("Auto")
auto.deposit(1000, "initial deposit")
auto.withdraw(15)
```

An additional category is created to demonstrate how the spending chart handles multiple categories.

### Printing verification results

The remaining testing code prints:

- Whether overdrafts were prevented.
- Whether valid transfers succeeded.
- Whether invalid transfers were prevented.
- The current balances.
- The formatted category ledger.
- The spending chart.

The final line-length check examines the chart line by line:

```python
lines = chart.split("\n")

for idx, line in enumerate(lines):
    print(f"Line {idx:02d} (len {len(line)}): {repr(line)}")
```

Here:

- `split("\n")` separates the chart into individual lines.
- `enumerate()` supplies both the index and the line.
- `len()` measures each line's character count.
- `repr()` displays whitespace and special characters in a representation that makes them easier to inspect.

This is particularly useful when checking exact formatting requirements.

---

## 11. Python Concepts Demonstrated

| Concept | Application in the project |
|---|---|
| Classes | Creating the `Category` blueprint |
| Objects and instances | Creating Food, Clothing and Auto |
| Constructors | Initialising category attributes |
| Instance attributes | Storing names and ledgers |
| Methods | Managing category transactions |
| Dictionaries | Representing ledger entries |
| Lists | Storing transactions and spending totals |
| Nested loops | Processing categories and transactions |
| Conditional statements | Validating withdrawals and transfers |
| Generator expressions | Calculating balances and category-name lengths |
| String slicing | Limiting transaction descriptions |
| String formatting | Aligning ledger entries and chart labels |
| `range()` | Generating percentage levels |
| `enumerate()` | Inspecting chart lines |
| `abs()` | Converting withdrawal values into positive spending amounts |
| `rstrip()` | Removing trailing newline characters |

## 12. Key Takeaway

The Budget App project demonstrates how Object-Oriented Programming can be used to organise related data and behaviour into reusable structures.

Instead of managing every transaction independently, the `Category` class groups the category's information and operations together.

The spending chart then uses that information to produce a visual representation of financial activity.

**The bigger lesson:** Python can move beyond individual functions and simple scripts to create structured applications that model real-world systems.
