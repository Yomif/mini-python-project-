# ATM System

balance = 50000

print("Welcome to Python Bank ATM")

pin = int(input("Enter your PIN: "))

if pin == 1234:
    print("Access Granted")

    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")

    choice = int(input("Choose an option: "))

    if choice == 1:
        print("Your balance is:", balance)

    elif choice == 2:
        deposit = int(input("Enter amount to deposit: "))
        balance += deposit
        print("New balance:", balance)

    elif choice == 3:
        withdraw = int(input("Enter amount to withdraw: "))
        if withdraw <= balance:
            balance -= withdraw
            print("Withdrawal successful. New balance:", balance)
        else:
            print("Insufficient funds.")

    else:
        print("Invalid option.")

else:
    print("Incorrect PIN. Access denied.")