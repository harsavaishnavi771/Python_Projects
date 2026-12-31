# Stock Portfolio Tracker – Python

## About
The Stock Portfolio Tracker is a beginner-level Python project that uses the Yahoo Finance (`yfinance`) library to retrieve stock market data and simulate basic stock trading operations.

Users can enter a stock ticker, view its market details, and perform simulated BUY and SELL transactions using a predefined amount of money.

## Features
- Fetch stock market data using Yahoo Finance.
- Display Open, High, Low, Close prices and trading Volume.
- Simulate BUY transactions.
- Simulate SELL transactions.
- Record executed transactions.
- View executed orders.
- View basic portfolio information.
- Exit the trading system.

## Technologies Used
- Python 3
- yfinance
- Yahoo Finance API

## Python Concepts Used
- Variables and data types
- Lists
- Dictionaries
- User input
- Conditional statements (`if`, `elif`, `else`)
- While loops
- Functions and library usage
- Basic financial calculations

## Installation

Install the required library:

```bash
pip install yfinance
```

## How to Run

1. Clone or download this repository.
2. Open the project folder.
3. Install the required library.
4. Run the Python file:

```bash
python stock_portfolio_tracker.py
```

5. Enter a valid stock ticker symbol, such as `AAPL` or `MSFT`.
6. View market data and choose BUY, SELL, or other menu options.

## Available Operations

| Option | Description |
|---|---|
| BUY | Simulate purchasing shares |
| SELL | Simulate selling shares |
| 1 | View executed orders |
| 2 | View portfolio information |
| EXIT | Close the tracker |

## Initial Investment
The project starts with a predefined amount of ₹50,000 (or 50,000 units of the chosen currency).

## Disclaimer
This is an educational stock trading simulation project. It does not execute real stock market transactions or provide financial advice.

## Project Status
Beginner-level Python project developed for learning stock market data retrieval, transaction tracking, and basic portfolio management.