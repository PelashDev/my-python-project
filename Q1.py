#Personal Budget Tracker

food = 0
transport = 0
education = 0
airtime = 0


income = int(input("Enter your monthly income: "))

while True:
    print("\nExpense Categories")
    print("1. Food")
    print("2. Transportation")
    print("3. Education")
    print("4. Airtime/Data")


    choice = input("Choose a category: ")
    amount = int(input("Enter amount spent: "))

    if choice == "1":
        food += amount
    elif choice == "2":
        transport += amount
    elif choice == "3":
        education += amount
    elif choice == "4":
        airtime += amount
    else:
        print("Invalid category")
    

    again = input("Do you want to enter another expense? (yes/no): ")

    if again == "no":
        break

total = food + transport + education + airtime
balance = income - total

print("\n  BUDGET!!!!")
print("Monthly Income:", income)
print("Food:", food)
print("Transportation:", transport)
print("Education:", education)
print("Airtime/Data:", airtime)

print("Total Spent:", total)
print("Balance Remaining:", balance)

if total > income:
    print("WARNING: Your expenditure has exceeded your income.")
else:
    print("Your expenditure is within your income.")