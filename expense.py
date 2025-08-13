import matplotlib.pyplot as plt
from datetime import datetime
expenses = []
def add_expense():
    print("\n Add Expense")
    while True:
        try:
            amount = float(input("Enter amount: $"))
            break
        except:
            print("Invalid amount!")
    categories = ['GYM', 'Transport', 'GAMING', 'Bills', 'INTERNET', 'Other']
    print("\nCategories:")
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")
    while True:
        try:
            choice = int(input("Choose category (1-6): "))
            if 1 <= choice <= 6:
                category = categories[choice-1]
                break
            print("Choose 1-6!")
        except:
            print("Invalid choice!")
    description = input("Description (optional): ") or f"{category} expense"
    expense = {
        'amount': amount,
        'category': category,
        'description': description,
        'date': datetime.now().strftime("%Y-%m-%d")
    }
    expenses.append(expense)
    print(f"Added: ${amount:.2f}-{category}")
def view_expenses():
    if not expenses:
        print("\n No expenses recorded!")
        return
    print("\n All Expenses:")
    print("-" * 60)
    total = 0
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ${exp['amount']:.2f} | {exp['category']} | {exp['description']}")
        total += exp['amount']
    print("-" * 40)
    print(f"Total: ${total:.2f}")
def show_summary():
    if not expenses:
        print("\n No expenses recorded!")
        return
    category_totals = {}
    for exp in expenses:
        cat = exp['category']
        category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
    total = sum(category_totals.values())
    print("\nSummary:")
    print("-" * 30)
    for cat, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100
        print(f"{cat}: ${amount:.2f} ({percentage:.1f}%)")
    print("-" * 30)
    print(f"Total: ${total:.2f}")

def show_chart():
    if not expenses:
        print("\nNo expenses recorded!")
        return
    category_totals = {}
    for exp in expenses:
        cat = exp['category']
        category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
    categories = list(category_totals.keys())
    amounts = list(category_totals.values())
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
    plt.figure(figsize=(8, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', 
            colors=colors[:len(categories)], startangle=90)
    plt.title('Expense Breakdown by Category', fontsize=14, fontweight='bold')
    plt.axis('equal')
    plt.show()
def main():
    print(" Simple Expense Tracker")
    print("=" * 30)
    while True:
        print("\nMenu:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Summary")
        print("4. Show Chart")
        print("5. Exit") 
        choice = input("\nEnter choice (1-5): ")
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            show_summary()
        elif choice == '4':
            show_chart()
        elif choice == '5':
            print("\nGoodbye!")
            break
        else:
            print("Please choose 1-5!")
if "name"== "_main_":
    main()