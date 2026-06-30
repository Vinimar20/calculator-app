expenses = [10, 25, 5, 40]
total_spent = 0
for item in expenses:
    total_spent += item
    print(f"Added {item} to the total. Current total is:{total_spent}")
print("--")
print(f"Grand Total Spent: ${total_spent}")    