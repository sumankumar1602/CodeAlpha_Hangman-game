# Stock Portfolio Tracker

A simple stock tracker that calculates total investment value based on manually
defined (hardcoded) stock prices.

## Goal
Let a user enter stock symbols and quantities, then calculate and display the
total investment value — with an option to save the summary to a file.

## Features
- Hardcoded dictionary of stock prices (AAPL, TSLA, GOOGL, AMZN, MSFT)
- Enter as many stock/quantity pairs as you like, finishing with `done`
- Automatically combines repeated entries of the same stock
- Displays a formatted summary table with per-stock value and total investment
- Optional export to a timestamped `.txt` or `.csv` file

## Key Concepts Used
Dictionary, input/output, basic arithmetic, file handling (optional)

## How to Run
```bash
python3 stock_portfolio_tracker.py
```

## How to Use
1. Review the list of available stocks and their prices.
2. Enter a stock symbol (e.g., `AAPL`), then its quantity.
3. Repeat for as many stocks as you'd like.
4. Type `done` when finished to see your portfolio summary.
5. Choose whether to save the summary as a `.txt` or `.csv` file.

## Customization
Add or update stock prices by editing the `STOCK_PRICES` dictionary at the top
of `stock_portfolio_tracker.py`.
