# Stock Portfolio Tracker
# CodeAlpha Task 2

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}

print("========================================")
print("       STOCK PORTFOLIO TRACKER")
print("========================================")
print()
print("Available stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print()

# Get number of stocks
number_of_stocks = int(input("How many different stocks do you want to buy? "))

total_investment = 0

# Get stock name and quantity
for i in range(number_of_stocks):

    stock_name = input(f"\nEnter stock name #{i + 1}: ").upper()

    if stock_name not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))

    # Calculate investment for this stock
    investment = stock_prices[stock_name] * quantity

    total_investment += investment

    print(
        f"{quantity} shares of {stock_name} = ${investment:.2f}"
    )

# Display total investment
print()
print("========================================")
print(f"Total Investment: ${total_investment:.2f}")
print("========================================")