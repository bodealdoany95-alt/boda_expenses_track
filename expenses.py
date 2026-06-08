import os

FILE_NAME = "my_expenses.txt"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()
            if lines:
                balance = float(lines[0].strip())
                expenses = [float(x) for x in lines[1].strip().split(",") if x]
                return balance, expenses
    return 1000.0, []

def save_data(balance, expenses):
    with open(FILE_NAME, "w") as file:
        file.write(f"{balance}\n")
        expenses_str = ",".join(map(str, expenses))
        file.write(f"{expenses_str}\n")

balance, expenses = load_data()

while True:
    print("\n--- boda Expenses Tracker ---")
    print("1- Add Expense")
    print("2- Show Expenses")
    print("3- Show Balance")
    print("4- Exit & Save")
    
    choice = input("Choose: ")
    
    if choice == "1":
        amount = float(input("Enter expense amount: "))
        if amount <= balance:
            balance -= amount
            expenses.append(amount)
            print(f"Success! Added {amount}")
        else:
            print("No enough balance!")
            
    elif choice == "2":
        print("Expenses:", expenses)
        
    elif choice == "3":
        print("Balance:", balance)
        
    elif choice == "4":
        save_data(balance, expenses)
        print("Data saved successfully. Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
