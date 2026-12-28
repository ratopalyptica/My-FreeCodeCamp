class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        transaction = {
            "amount": amount,
            "description": description
        }
        self.ledger.append(transaction)

    def withdraw(self, amount, description=""):
        transaction = {
            "amount": -amount,
            "description": description
        }
        if self.check_funds(amount):
            self.ledger.append(transaction)
            return True
        else:
            return False

    def get_balance(self):
        balance = 0
        for transaction in self.ledger:
            balance += transaction["amount"]
        return balance

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            print(f"Transfer to: {destination.name}")
            self.withdraw(amount, f"Transfer to {destination.name}")
            destination.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True
        return False

    def __len__(self):
        return len(self.ledger)

    def __getitem__(self, indexes):
        return self.ledger[indexes]
    
    def __iter__(self):
        for item in self.ledger:
            yield item
    
    def __str__(self):
        output = f"{self.name[:30]:*^30}\n"
        total = self.get_balance()
        for transaction in self.ledger:
            line = f"{transaction['description'][:23]:<23}{transaction['amount']:>7.2f}"
            output += f"{line[:30]}\n"

        total_str = f"Total: {total:.2f}"
        output += f"{total_str:<30}"
        return output

def create_spend_summary(categories):
    summary = {}
    total_spending = 0.0
    for category in categories:
        summary[category.name] = 0.0

        if len(category) == 0:
            continue

        for transaction in category:
            if transaction["amount"] < 0:
                summary[category.name] -= transaction["amount"]
                total_spending += abs(transaction["amount"])

    for category in summary.keys():
        if summary[category] != 0:
            summary[category] = round(100 * (summary[category] /total_spending), 2)
    return summary  


food = Category('Food')
food.deposit(200)
food.withdraw(75)
clothing = Category('Clothing')
clothing.deposit(100)
clothing.withdraw(25)

print(create_spend_summary([food, clothing]))