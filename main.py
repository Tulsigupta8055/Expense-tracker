#EXPENSE TRACKER PROJECT

expensesList=[] #list of expenses in the form of dictionary
print("***WELCOME TO EXPENSE TRACKER***")

while True:
    print("===MENU===")
    print("1.ADD YOUR EXPENSES")
    print("2.VIEW ALL EXPENSES")
    print("3.VIEW TOTAL COST")
    print("4.EXIT")

    choice=int(input("Please enter your choice:"))

#ADD EXPENSE    
    if(choice==1):
        date=input("Enter the date of your expense:")
        category=input("Enter your expenses item(shopping,travel,food,book):")
        description=input("Enter expenses item in detail:")
        amount=float(input("Enter total cost of expenses:"))

        expense={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expensesList.append(expense)
        print("DONE BRO, EXPENSE IS ADDED SUCCESSFULLY ")
        
#VIEW ALL EXPENSES
    elif(choice==2):
        if(len(expense)==0):
            print("First you expense!!")
        else:
            print(">>> THIS IS YOUR EXPENSES <<<")
            count= 1
            for eachexpense in expensesList:
                print(f"Expense no. {count} -> {eachexpense["date"]}, {eachexpense["category"]}, {eachexpense["description"]}, {eachexpense["amount"]}")
                count=count+1
#VIEW TOTAL COST
    elif(choice==3):
        total=0
        for eachexpense in expensesList:
            total= total + eachexpense["amount"] 

        print("Total expenses amount = ",total)
#EXIT
    elif(choice==4):
        print("THANK YOU FOR USING OUR SYSTEM!")
        break

    else:
        print("!!!INVALID CHOICE,TRY AGAIN!")    