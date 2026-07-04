# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified Trading Bot developed in Python that interacts with the Binance Futures Testnet (USDT-M). The application allows users to place both MARKET and LIMIT orders using a command-line interface (CLI). It is designed with clean code architecture, input validation, logging, and exception handling.

---

## Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL orders
* Command Line Interface (CLI) using argparse
* Input validation
* Error handling for invalid inputs and API exceptions
* Logging of API requests, responses, and errors
* Uses Binance Futures Testnet API
* Modular and reusable project structure

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── config.py
├── requirements.txt
├── README.md
└── .env
```

---

## Technologies Used

* Python 3.x
* python-binance
* python-dotenv
* argparse
* logging

---

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd trading_bot
```

### 2. Create a Virtual Environment

Windows

```bash
python -m venv venv
```

Activate Virtual Environment

PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

Git Bash

```bash
source venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root and add your Binance Futures Testnet API credentials.

```
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

---

## Running the Application

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 70000
```

---

## Example Output

```
Order Summary
---------------------
Symbol : BTCUSDT
Side   : BUY
Type   : MARKET
Qty    : 0.001

Order Response
-----------------------
Order ID : 18974902047
Status   : FILLED
Executed : 0.0010
Avg Price: 62514.200000

SUCCESS
```

---

## Logging

All API requests, responses, and errors are stored in:

```
logs/trading.log
```

Example log entry:

```
MARKET REQUEST | Symbol: BTCUSDT | Side: BUY | Qty: 0.001

Initial Response:
{...}

Updated Response:
{...}
```

---

## Error Handling

The application handles:

* Invalid order side
* Invalid order type
* Invalid quantity
* Missing price for LIMIT orders
* Binance API errors
* Network errors
* Invalid API credentials

---

## Assumptions

* User has a Binance Futures Testnet account.
* API Key and Secret are generated from Binance Futures Testnet.
* Python 3.x is installed.
* Internet connection is available.
* The trading symbol exists on Binance Futures Testnet.
* The account has sufficient test funds for order placement.

---

## Requirements

Install all required packages using:

```bash
pip install -r requirements.txt
```

Main libraries:

* python-binance
* python-dotenv

---

## Future Improvements

* Stop-Limit Order support
* OCO Orders
* Interactive CLI using Typer
* Rich terminal output
* Unit Testing with pytest
* Docker support
* Web Dashboard

---

## Author

**Payal Pawar**

Computer Engineering Student

Python | Web Development | Machine Learning | AI Enthusiast
