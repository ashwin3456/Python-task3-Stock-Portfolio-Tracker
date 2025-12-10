def stock_portfolio_tracker():
    print("=== Stock Portfolio Tracker ===")

    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "MSFT": 300,
        "GOOGL": 140,
        "AMZN": 130
    }

    total_investment = 0
    print("\nAvailable Stocks:", list(stock_prices.keys()))

    while True:
        stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("Stock not found. Try again!")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Invalid quantity. Enter a number.")
            continue

        cost = quantity * stock_prices[stock]
        total_investment += cost

        print(f"Added: {quantity} shares of {stock} → ₹{cost}")

    print("\n=== Final Summary ===")
    print("Total Investment:", total_investment)


# Run program
stock_portfolio_tracker()
