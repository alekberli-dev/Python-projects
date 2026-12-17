print("---Expense Tracker---\n")

expenses = []
total = []

with open("ExpenseTracker.txt", "r") as file:
    expenses = file.read().splitlines()
with open("ExpenseTrackerm.txt", "r") as file:
    total = [float(line) for line in file.read().splitlines()]

def check():
    if len(expenses) == 0:
        print("Your list is empty.")
    for i in range(len(expenses)):
        print(str(i + 1) + "." + expenses[i])
def add():
    name = input("Enter expense category name: ")
    price = float(input("Enter price: "))
    total.append(price)
    result = name + " - " + str(price) + " "
    return expenses.append(result)
def remove():
    if len(expenses) == 0:
        print("Your list is empty. ")
    else:
        for i in range(len(expenses)):
            print(str(i + 1) + "." + expenses[i])
        delete = int(input("\nEnter a number of expense category to remove: "))
        if delete > len(expenses) or delete <= 0:
            print("\n!!!You must enter a valid number that matches with your expenses list!!!\n")
        else:
            print("Category deleted")
            total.pop(delete - 1)
            return expenses.pop(delete - 1)
def sum():
    if len(expenses) == 0:
        print("\nYour list is empty\n")
    else:
        summ = 0
        for i in range(len(total)):
            summ += total[i]
        return summ
def leave(expense, total1):
    file = open("ExpenseTracker.txt", "w")
    for i in range(len(expenses)):
        file.write(f"{expense[i]}\n")
        i += 1
    file.close()
    file = open("ExpenseTrackerm.txt", "w")
    for i in range(len(total1)):
        total1[i] = str(total1[i])
        file.write(f"{total1[i]}\n")
        i += 1
    file.close()
    print("Escaping...")
    return exit()
def clear(expense, total1):
    expense.clear()
    total1.clear()


while True:
    try:
        print("\n1. Show expense(s)")
        print("2. Add expense")
        print("3. Remove expense")
        print("4. Total expenses")
        print("5. Quit")
        print("6. Clear expense(s)\n")
        user_input = int(input("Enter a category number: "))
        print("\n")
        if user_input == 1:
            check()
        elif user_input == 2:
            add()
        elif user_input == 3:
            remove()
        elif user_input == 4:
            if len(expenses) != 0:
                summa = sum()
                print(f"\nYour total is {summa}\n")
            else:
                print("\nYour list is empty\n")
        elif user_input == 5:
            leave(expenses, total)
        elif user_input == 6:
            clear(expenses, total)
            print("Cleared\n")
        else:
            print("Enter 1/2/3/4/5/6\n")
    except ValueError:
        print("\nEnter a valid number")