# Stock Portfolio Tracker

import csv 

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")


# Store the user's selected stocks
portfolio = {}

while True:
    stock = input("\nEnter a stock symbol (or 'done' to finish): ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available. Please choose from the listed stocks.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        print(f"Added {quantity} shares of {stock}!")

    except ValueError:
        print("Please enter a valid whole number.")


# Calculate portfolio value
total_value = 0

print("\n================================")
print("       PORTFOLIO SUMMARY")
print("================================")

if not portfolio:
    print("Your portfolio is empty.")

else:
    print("\nStock      Quantity    Price      Total")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        stock_value = quantity * price

        total_value += stock_value

        print(f"{stock:<10} {quantity:<11} ${price:<10.2f} ${stock_value:<10.2f}")

    print("--------------------------------")
    print(f"Total Investment Value: ${total_value:.2f}")

# Save portfolio to CSV
if portfolio:
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Total Value"])

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            stock_value = quantity * price

            writer.writerow([stock, quantity, price, stock_value])

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total_value])

    print("\nPortfolio successfully saved to portfolio.csv!")
else:
    print("\nNo stocks to save. Your portfolio is empty.")
