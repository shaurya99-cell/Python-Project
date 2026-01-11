#shri_ganehsaye_namah:

#simle ATM Project

print("Welcome to Krishna's ATM!")

balance = 2200000.00


def check_balance():
    print(f"Your current balance is : ₹{balance}")


def deposit(amount):
    global balance
    balance += amount
    print(f"₹{amount} deposited successfully.")
    check_balance()


def withdraw(amount):
        global balance
        if amount > balance:
            print("Insufficient funds!")
        else:
            balance -= amount
            print(f"₹{amount} withdrawn successfully.") 
            check_balance()


def atm_menu():
        while True:
            print("\n__________ATM Menu Of Krishna_pvt.ltd.________")
            print("1.Check Balance")
            print("2.Deposit")   
            print("3.Withdraw")
            print("4.Exit")

            choise = input("Enter your choise: (1/2/3/4):-- ")

            if choise == '1':
                 check_balance()

            elif choise=='2':
                 amount = float(input("Enter amount to deposit: "))
                 deposit(amount)  

            elif choise=='3':
                 amount = float(input("Enter amount to withdraw: "))
                 withdraw(amount)
            elif choise=='4':
                 print("Thank you for using krishna_pvt.ltd. ATM.आपका दिन शुभ हो!")    

                 break
            
            else:
                 
                 print("Invalid Input ! please try again.")

atm_menu()