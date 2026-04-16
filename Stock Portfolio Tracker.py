# 1. Hardcoded dictionary for stock prices
stock_prices = {
    "TATA": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 170
}

portfolio = {}
total_investment = 0

print("--- Stock Portfolio Tracker ---")
print(f"Available Stocks: {', '.join(stock_prices.keys())}")

# 2. User Input: Stock names and quantities
while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock_name == 'DONE':
        break
    
    if stock_name in stock_prices:
        try:
            quantity = float(input(f"Enter quantity for {stock_name}: "))
            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        except ValueError:
            print("Invalid quantity. Please enter a number.")
    else:
        print("Stock not found in database.")

# 3. Calculate and Display total investment
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares @ ${price} = ${value:.2f}")

print("-" * 25)
print(f"Total Portfolio Value: ${total_investment:.2f}")