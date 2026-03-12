expenses = []
with open("Expenses.txt","r") as f:
    for j in f:
        line = j.strip()
        parts = line.split('_')
        name = parts[0]
        amount = int(parts[1])
        expense = {"Name": name,"Amount": amount}
        expenses.append(expense)
while True:
    print()
    print("Welcome to your personal Expenses Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Exit")
    x = int(input("Enter what would you like to do (1,2,3,4) : "))
    if x == 1:
        print("Sure, Adding Expense")
        a = input("Expense Name : ")
        b = int(input("Expense Amount : "))
        expense = {"Name":a,"Amount":b}
        expenses.append(expense)
        with open("Expenses.txt","a") as f:
            f.write(a + "_" + str(b) + "\n")
        print("Expense added Successfully !")
    elif x == 2:
        print("Sure, Viewing Expenses")
        if len(expenses) == 0:
            print("No Expenses Added Yet")
        else:
            for i in expenses:
                print(i["Name"],"-",i["Amount"])
            print("Expenses Viewed Successfully !")
    elif x == 3:
        print("Sure, Showing Total")
        total = 0
        for i in expenses:
            total = total + i["Amount"]
        print(f"Total is {total}")
        print("Shown Total Successfully !")
    elif x == 4:
        print("Sure, Exit Program")
        break
    else:
        print("Sorry ! Invalid Choice. Please Select 1-4")
        


    

