import csv
expenses = []
while True:
    print("\n-----Expense Tracker -----")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter Date: ")
        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))

        expense = {"Date" : date,
                    "Category": category,
                    "Amount": amount}
        expenses.append(expense)
        with open("expenses.csv","a",newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date,category,amount])
        print("Expense Added Successfully")
    elif choice == "2":
        if len(expenses) == 0:
            print("No Expenses Found")
        else:
            for item in expenses:
                print(f"Date: {item['Date']}")
                print(f"Category: {item['Category']}")
                print(f"Amount: {item['Amount']}")
                print("-" * 20)   
    elif choice == "3":
        total = 0
        for item in expenses:
            total += item["Amount"]
        print("Total Expense:",total) 
    elif choice == "4":       
        print("Thank you!")
        break
    else:
        print("Invalid choice")     
            
    