"""
PROJECT 1 - EXPENSE TRACKER
SoftGrowTech Internship Task 1
Tools: Python, File Handling
"""

import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    print("\n--- Add New Expense ---")
    category = input("Category (e.g. Food, Transport, Bills): ").strip()
    description = input("Description: ").strip()
    try:
        amount = float(input("Amount (PKR): ").strip())
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    expense = {
        "id": len(expenses) + 1,
        "category": category,
        "description": description,
        "amount": amount,
        "date": date
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Expense of PKR {amount:.2f} added successfully!")

def display_summary(expenses):
    if not expenses:
        print("\n⚠️  No expenses recorded yet.")
        return
    print("\n========== EXPENSE SUMMARY ==========")
    print(f"{'ID':<5} {'Date':<20} {'Category':<15} {'Description':<20} {'Amount (PKR)':<12}")
    print("-" * 75)
    total = 0
    category_totals = {}
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<20} {e['category']:<15} {e['description']:<20} {e['amount']:<12.2f}")
        total += e['amount']
        category_totals[e['category']] = category_totals.get(e['category'], 0) + e['amount']
    print("-" * 75)
    print(f"\n💰 Total Spent: PKR {total:.2f}")
    print("\n📊 Spending by Category:")
    for cat, amt in category_totals.items():
        print(f"   {cat}: PKR {amt:.2f}")

def delete_expense(expenses):
    display_summary(expenses)
    try:
        eid = int(input("\nEnter Expense ID to delete: "))
        for e in expenses:
            if e['id'] == eid:
                expenses.remove(e)
                save_expenses(expenses)
                print(f"✅ Expense ID {eid} deleted.")
                return
        print("❌ Expense ID not found.")
    except ValueError:
        print("Invalid input.")

def main():
    print("=" * 40)
    print("   💸 EXPENSE TRACKER - SoftGrowTech")
    print("=" * 40)
    expenses = load_expenses()
    while True:
        print("\n📌 MENU:")
        print("  1. Add Expense")
        print("  2. View Summary")
        print("  3. Delete Expense")
        print("  4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            display_summary(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            print("👋 Goodbye! Keep tracking your expenses.")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
