import yfinance as yf

print("===== STOCK PORTFOLIO TRACKER =====")

Total_money = 50000
Balance_money = []
total_orders = []
invested_money = []
stock = input("Enter stock ticker: ").upper()

data = yf.Ticker(stock)

history = data.history(period="1d")

if history.empty:
    print("Stock not found!")
else:
    open_price = history["Open"].iloc[-1]
    high_price = history["High"].iloc[-1]
    low_price = history["Low"].iloc[-1]
    close_price = history["Close"].iloc[-1]
    volume = history["Volume"].iloc[-1]
    
    
    print("\n----- MARKET DATA -----")
    print("Open:", round(open_price, 2))
    print("High:", round(high_price, 2))
    print("Low:", round(low_price, 2))
    print("Close:", round(close_price, 2))
    print("Volume:", volume)


    while True:
        print("\n----- TRADE -----")
        print("BUY")
        print("SELL")
        print("EXIT")
        print("1.See Executed Orders")
        print("2.See Portfolio")
        
        choice = input("Enter (buy/sell/exit/1/2):").upper()
        
        if choice == "BUY":
            quantity = int(input("Enter Quantity:"))
            print("Current_price:",round(close_price,2))
            print("Trade(BUY) executed Successfully")
            Buy_transaction = {"stock":stock,"Type":"BUY","Quantity":quantity,"Buy_Value":round(close_price,2)}
            Amount_B = round(close_price,2)*quantity
            print("Amount Used:",Amount_B)
            Buy_balance = Total_money - Amount_B
            total_orders.append(Buy_transaction)
            invested_money.append(Amount_B)
            
        
        elif choice == "SELL":
            quantity = int(input("Enter Quantity:"))
            print("Current_price:",round(close_price,2)) 
            print("Trade(SELL) Executed Successfully")   
            Sell_transaction = {"stock":stock,"Type":"SELL","Quantity":quantity,"Buy_Value":round(close_price,2)}
            Amount_S = round(close_price,2)*quantity
            print("Amount Used:",Amount_S)
            Sell_balance = Total_money - Amount_S
            total_orders.append(Sell_transaction)
            invested_money.append(Amount_S)
        
        elif choice == "1":
            print("Executed Orders:",total_orders)
        
        elif choice == "2":
            print("=======PORTFOLIO=======")
            print("Total Money",Total_money)
            print("Money Balance in Account:",Balance_money)
            print("Executed Orders:",total_orders)
            
            
    
        elif choice == "EXIT":
            print("Trade Exited Successfully")
            break
        
        else:
            print("Invalid Input")
            
    balance = Buy_balance + Sell_balance
    Balance_money.append(balance)        
        