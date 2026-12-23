class Category:
    def __init__(self,name):
        self.name = name    
        self.ledger = []

    def deposit(self,amount,description=""):
        self.ledger.append({
            'amount': amount,
            'description': description
            })
        

    def withdraw (self,amount,description=""):
        if not self.check_funds(amount):
            return False

        self.ledger.append({
            'amount': -amount,
            'description': description
        })
        return True

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self,amount,transfer_category):
        if not self.check_funds(amount):
            return False
        
        self.withdraw(amount, f"Transfer to {transfer_category.name}")
        transfer_category.deposit(amount,f"Transfer from {self.name}")
        return True

    def check_funds(self,amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f"{self.name:*^30}\n"
        entries = ""

        for item in self.ledger:
            description = item["description"][:23]
            amount = f"{item['amount']:.2f}"

            entries += f"{description:<23}{amount:>7}\n"

        total = f"Total: {self.get_balance():.2f}"

        return title + entries + total

def create_spend_chart(categories):
    spending = []

    for category in categories:
        category_spending = 0
        for item in category.ledger:
            if item["amount"] < 0:
                category_spending += abs(item["amount"])
        spending.append(category_spending)

    total_spending = sum(spending)
    percentages = []

    for amount in spending:
        if total_spending > 0:
            percentage = int((amount / total_spending) * 100)
            percentage = (percentage // 10) * 10
        else:
            percentage = 0

        percentages.append(percentage)

    chart = "Percentage spent by category\n"

    for level in range(100,-1,-10):
        chart += f"{level:>3}|"
        for percentage in percentages:
            if percentage >= level:
                chart += " o "
            else:
                chart += "   "

        chart += " \n"

    chart += "    " + "-"*(len(categories)*3+1) + "\n"

    max_length = max(
        (len(category.name) for category in categories),
        default = 0
)

    for i in range(max_length):
        chart += "     "

        for category in categories:
            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "

        chart += "\n"

    return chart.rstrip("\n")

#Testing the code
# 1. Setup categories & test deposits
food = Category("Food")
food.deposit(1000, "initial deposit")
food.deposit(50)  # Default empty description

# 2. Test withdrawals & check_funds
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")
overdraft_attempt = food.withdraw(2000, "expensive dinner")  # Should be False

# 3. Test transfers
clothing = Category("Clothing")
transfer_success = food.transfer(50, clothing)  # Should be True
transfer_fail = clothing.transfer(500, food)    # Should be False

# 4. Additional category & spending for chart testing
clothing.withdraw(25.55)
auto = Category("Auto")
auto.deposit(1000, "initial deposit")
auto.withdraw(15)

# 5. Print verification results
print("--- BOOLEAN & BALANCE CHECKS ---")
print(f"Overdraft prevented: {overdraft_attempt == False}")
print(f"Valid transfer succeeded: {transfer_success == True}")
print(f"Invalid transfer prevented: {transfer_fail == False}")
print(f"Food balance: {food.get_balance():.2f}")
print(f"Clothing balance: {clothing.get_balance():.2f}\n")

print("--- CATEGORY LEDGER PRINT ---")
print(food)
print()

print("--- SPEND CHART OUTPUT ---")
chart = create_spend_chart([food, clothing, auto])
print(chart)
print()

print("--- EXACT LINE LENGTH CHECK (TESTS 21 & 24) ---")
lines = chart.split("\n")
for idx, line in enumerate(lines):
    print(f"Line {idx:02d} (len {len(line)}): {repr(line)}")
