from unittest import case


balance = 0
while True:
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter Your Choice: ")
    match choice:

        case "1":
              if balance == 0:
                   balance = 1000
                   print("Account created successfully")
                   print("minimum balance: Rs.",balance)
              else:
                   print("Account already exist")
        case "2":
           if balance == 0:
               print("Please create an account first.")
           else:
               amount = float(input("Enter deposit amount: "))
               if amount > 0:
                   balance += amount
                   print("Money deposited successfully!")
                   print("Current balance:", balance)
               else:
                   print("Enter a valid amount.")
        case"3":
    
           if balance == 0:
               print("Please create an account first.")
           else:
               amount = float(input("Enter withdrawal amount: "))
               if amount <= 0:
                   print("Enter a valid amount.")
               elif balance - amount >= 1000:
                   balance -= amount
                   print("Withdrawal successfull")
                   print("Remaining balance:", balance)
               else:
                print("Insufficient balance! Minimum balance is Rs. 1000.")
        case"4":
           if balance == 0:
               print("Please create an account first.")
           else:
               print("Your current balance is:", balance)
        case"5":
           print("Thank you for using Smart Banking System!")
           break
        case _:
           print("Invalid choice! Please select between 1 and 5.")
          