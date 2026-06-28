# Stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 320,
    "AMZN": 140
}

total = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        value = stocks[name] * qty
        total = total + value
        print("Value of", name, "=", value)
    else:
        print("Stock not found")

print("Total Investment Value =", total)

file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total))
file.close()

print("Result saved in portfolio.txt")
