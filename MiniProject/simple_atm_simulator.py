
# Simple ATM Simulator

# Initial account details
correct_pin = "1234"
balance = 5000

# Function to check balance
def check_balance():
    print("\nYour Current Balance is: Rs.", balance)

# Function to deposit money
def deposit():
    global balance

    amount = float(input("Enter amount to deposit: Rs. "))

    if amount > 0:
        balance += amount
        print("Amount deposited successfully!")
        print("Updated Balance: Rs.", balance)
    else:
        print("Please enter a valid amount.")

# Function to withdraw money
def withdraw():
    global balance

    amount = float(input("Enter amount to withdraw: Rs. "))

    if amount <= 0:
        print("Please enter a valid amount.")

    elif amount > balance:
        print("Insufficient Balance!")

    else:
        balance -= amount
        print("Please collect your cash.")
        print("Remaining Balance: Rs.", balance)

# Function for ATM menu
def atm_menu():
    while True:
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid choice! Please try again.")

# Main program - PIN verification
print("====== WELCOME TO ATM ======")

pin = input("Enter your 4-digit PIN: ")

if pin == correct_pin:
    print("\nLogin Successful!")
    atm_menu()

else:
    print("\nIncorrect PIN!")
    print("Access Denied.")