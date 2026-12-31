PIN = 417
TOTAL = 10000
Withdraw = []
Deposit = []
def pin_verification():
        incorrect_attempts = 0
        for i in range(0,3):
            pin = int(input("Enter your pin (max 3 attempts):"))
            if not pin.isdigit():
                print("Charecters are not supported, Enter valid PIN")
            elif pin != PIN :
                print("Incorrect PIN number, Try Again")
                incorrect_attempts += 1
            else:
                print("Verification Successfull")
                print("..... Entering into your Account.....")
                break
        if incorrect_attempts == 3:
            print("PIN verification Failed Try again in 1 hour")
            exit()
            

def atm_structure():
    print("\n")
    print("+" + "----------" * 5 + "+" , end = '')
    print("\n|" + "                    "  + "YOUR ACCOUNT" + "                  " "|", end = '')
    print("\n"+"+" + "----------" * 5 + "+" , end = '')

def check_balance():
    global TOTAL
    print("\nYour Total Balance:",TOTAL)
    
def cash_withdraw():
    global TOTAL
    amount = input("Enter the Amount to Withdrw:")
    if not amount.isdigit():
        print("Charecters are not supported")
    elif int(amount) > TOTAL:
        print("Insufficient Balance")
    elif int(amount) <= 0:
        print("Invalid amount")
    else:
        TOTAL  = TOTAL - int(amount)
        print("Withdraw successfull")
        print("\nNow Your Balance is :", TOTAL)
        Withdraw.append("-" + str(amount))
    
def money_deposit(): 
    global TOTAL
    deposit = input("Enter the money you want to Deposit:")
    if not deposit.isdigit():
        print("Charecters are not supported")
    elif int(deposit) <= 0:
        print("Invalid Input")
    elif int(deposit) > 0:
        TOTAL = TOTAL + int(deposit)
        print("Now Your Balance is:", TOTAL)
        Deposit.append("+"+ str(deposit))
        
def mini_statment():
    print("-------- MINI STATMENT --------")
    print("Withdrawal Amount:",Withdraw)
    print("Deposited Amount :",Deposit)
    
def exit_atm():
    print("THANK YOU")
    
def main_menu():
    
    while True:
        print("""
            1. Check Balance
            2. Withdraw Money
            3. Deposit Money
            4. Mini Statement
            5. Exit""")
        
        option = input("Enter your option:")
        if option == "1":
            check_balance()
        elif option == "2":
            cash_withdraw()
        elif option == "3":
            money_deposit()
        elif option == "4":
            mini_statment()
        elif option == "5":
            exit_atm()
            break
        else:
            print("Invalid Input, Enter the correct Choice")
            
pin_verification()
atm_structure()   
main_menu()
