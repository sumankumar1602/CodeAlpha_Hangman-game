"""
Stock Portfolio Tracker
A simple tracker that calculates total investment based on manually defined
(hardcoded) stock prices.

Key Concepts Used: dictionary, input/output, basic arithmetic, file handling.
"""

import csv
from datetime import datetime

# Hardcoded dictionary of stock prices (price per share, in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 415,
}


def show_available_stocks():
    """Display the list of stocks available for tracking."""
    print("\nAvailable stocks and their prices (per share):")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")


def get_portfolio_input():
    """
    Collect stock names and quantities from the user.
    Returns a list of dicts: [{"symbol": "AAPL", "quantity": 10, "price": 180, "value": 1800}, ...]
    """
    portfolio = []

    print("\nEnter your stock holdings one at a time.")
    print("Type 'done' as the stock symbol when you're finished.\n")

    while True:
        symbol = input("Stock symbol (e.g., AAPL): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' is not in our price list. Please choose from the available stocks.\n")
            continue

        quantity_input = input(f"Quantity of {symbol}: ").strip()

        # Basic input validation for quantity
        if not quantity_input.isdigit() or int(quantity_input) <= 0:
            print("Please enter a valid positive whole number for quantity.\n")
            continue

        quantity = int(quantity_input)
        price = STOCK_PRICES[symbol]
        value = quantity * price

        # If the stock was already entered, combine it instead of duplicating
        existing = next((item for item in portfolio if item["symbol"] == symbol), None)
        if existing:
            existing["quantity"] += quantity
            existing["value"] = existing["quantity"] * existing["price"]
            print(f"Updated {symbol}: now {existing['quantity']} shares (${existing['value']:.2f})\n")
        else:
            portfolio.append({
                "symbol": symbol,
                "quantity": quantity,
                "price": price,
                "value": value
            })
            print(f"Added {quantity} share(s) of {symbol} (${value:.2f})\n")

    return portfolio


def display_summary(portfolio):
    """Print a formatted summary of the portfolio and total investment."""
    if not portfolio:
        print("\nNo stocks were added to your portfolio.")
        return 0

    print("\n" + "=" * 45)
    print("PORTFOLIO SUMMARY")
    print("=" * 45)
    print(f"{'Symbol':<10}{'Quantity':<12}{'Price':<10}{'Value':<12}")
    print("-" * 45)

    total_investment = 0
    for item in portfolio:
        print(f"{item['symbol']:<10}{item['quantity']:<12}${item['price']:<9}${item['value']:<11.2f}")
        total_investment += item["value"]

    print("-" * 45)
    print(f"TOTAL INVESTMENT: ${total_investment:.2f}")
    print("=" * 45)

    return total_investment


def save_to_file(portfolio, total_investment):
    """Optionally save the portfolio summary to a .txt or .csv file."""
    choice = input("\nWould you like to save this summary to a file? (y/n): ").lower().strip()

    if choice != "y":
        print("Summary not saved.")
        return

    file_format = input("Choose format - 'txt' or 'csv': ").lower().strip()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if file_format == "csv":
        filename = f"portfolio_summary_{timestamp}.csv"
        with open(filename, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Value"])
            for item in portfolio:
                writer.writerow([item["symbol"], item["quantity"], item["price"], f"{item['value']:.2f}"])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", f"{total_investment:.2f}"])
        print(f"Saved to {filename}")

    elif file_format == "txt":
        filename = f"portfolio_summary_{timestamp}.txt"
        with open(filename, mode="w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            f.write("=" * 45 + "\n")
            f.write(f"{'Symbol':<10}{'Quantity':<12}{'Price':<10}{'Value':<12}\n")
            f.write("-" * 45 + "\n")
            for item in portfolio:
                f.write(f"{item['symbol']:<10}{item['quantity']:<12}${item['price']:<9}${item['value']:<11.2f}\n")
            f.write("-" * 45 + "\n")
            f.write(f"TOTAL INVESTMENT: ${total_investment:.2f}\n")
        print(f"Saved to {filename}")

    else:
        print("Unrecognized format. Summary not saved.")


def main():
    print("Welcome to the Stock Portfolio Tracker!")
    show_available_stocks()

    portfolio = get_portfolio_input()
    total_investment = display_summary(portfolio)

    if portfolio:
        save_to_file(portfolio, total_investment)

    print("\nThanks for using the Stock Portfolio Tracker. Goodbye!")


if __name__ == "__main__":
    main()
