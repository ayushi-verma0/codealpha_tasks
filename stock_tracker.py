stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

total_investment = 0

stock_name = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stock_prices:
    total_investment = stock_prices[stock_name] * quantity
    print("Total Investment Value:", total_investment)

    file = open("portfolio.txt", "w")
    file.write("Stock: " + stock_name + "\n")
    file.write("Quantity: " + str(quantity) + "\n")
    file.write("Total Value: " + str(total_investment))
    file.close()
else:
    print("Stock not found!")