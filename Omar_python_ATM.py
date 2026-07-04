pin = "9067"
attempts = 0
balance = 1000

while attempts < 3:

    user_pin = input("Enter your PIN: ")

    if user_pin == pin:
        print("Login Successful")

        while True:

            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Change PIN")
            print("5. Exit")

            choice = input("Enter an option: ")

            if choice == "1":
                print("Your balance is:", balance)

            elif choice == "2":
                amount = float(input("Enter deposit amount: "))

                if amount > 0:
                    balance += amount
                    print("Deposit successful.")
                    print("New balance:", balance)
                else:
                    print("Please enter a valid amount.")

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))

                if amount <= 0:
                    print("Please enter a valid amount.")

                elif amount <= balance:
                    balance -= amount
                    print("Withdrawal successful.")
                    print("New balance:", balance)

                else:
                    print("Insufficient balance.")

            elif choice == "4":

                current_pin = input("Enter current PIN: ")

                if current_pin == pin:
                    new_pin = input("Enter new PIN: ")
                    pin = new_pin
                    print("PIN changed successfully.")
                else:
                    print("Incorrect current PIN.")

            elif choice == "5":
                print("Thank you for using our ATM.")
                break

            else:
                print("Invalid choice. Please try again.")

        break

    else:
        attempts += 1
        print("Incorrect PIN")
        print("Remaining attempts:", 3 - attempts)

if attempts == 3:
    print("Your account has been locked.")