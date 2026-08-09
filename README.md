# 📊 Stock Portfolio Tracker

A simple **Python-based Stock Portfolio Tracker** that allows users to enter stock names and quantities and calculates the total value of their investment using manually defined stock prices.

This project was created as part of **CodeAlpha Task 2** and focuses on practicing Python dictionaries, user input, basic arithmetic, loops, and conditional statements.

---

## 📌 Project Overview

The Stock Portfolio Tracker is a beginner-friendly console application.

Instead of connecting to a live stock market API, the application uses a **hardcoded dictionary** containing predefined stock prices.

The user:

1. Views the available stocks and their prices.
2. Enters the number of different stocks they want to purchase.
3. Enters a stock name.
4. Enters the quantity of that stock.
5. The program calculates the investment for each stock.
6. The program displays the **total investment value**.

### Basic calculation

```text
Investment = Stock Price × Quantity
```

For example:

```text
AAPL price = $180
Quantity = 5

Investment = 180 × 5
           = $900
```

---

## ✨ Features

* 📈 Predefined stock prices
* 📝 User input for stock names
* 🔢 User input for stock quantities
* 💰 Calculates individual investment values
* 📊 Calculates total portfolio investment
* 📚 Uses a Python dictionary for stock prices
* 🔄 Supports multiple stocks
* ⚠️ Checks whether the entered stock is available
* 💻 Simple console-based interface
* 🚫 No external API required
* 🚫 No database required
* 🚫 No external libraries required

---

## 🛠️ Technologies Used

| Technology         | Purpose                        |
| ------------------ | ------------------------------ |
| **Python**         | Main programming language      |
| **Dictionary**     | Stores stock names and prices  |
| **Input/Output**   | Gets information from the user |
| **Arithmetic**     | Calculates investment values   |
| **For Loop**       | Processes multiple stocks      |
| **If Statement**   | Checks stock availability      |
| **String Methods** | Handles stock names            |

---

## 📂 Project Structure

```text
CodeAlpha_StockPortfolioTracker/
│
├── stock_tracker.py
└── README.md
```

### `stock_tracker.py`

Contains the complete application, including:

* Stock price dictionary
* User input
* Stock validation
* Investment calculation
* Total investment calculation
* Console output

### `README.md`

Contains documentation and instructions for the project.

---

# 📋 Available Stocks

The application uses the following predefined stock prices:

| Stock | Price |
| ----- | ----: |
| AAPL  |  $180 |
| TSLA  |  $250 |
| MSFT  |  $420 |
| GOOGL |  $170 |
| AMZN  |  $190 |

These prices are **manually defined** and are not live market prices.

The dictionary is:

```python
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}
```

---

# ⚙️ How the Program Works

## 1. Define stock prices

The program starts with a dictionary containing stock symbols and their manually defined prices.

```python
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "AMZN": 190
}
```

---

## 2. Display available stocks

The program displays all available stocks and their prices.

Example:

```text
Available stocks:
AAPL: $180
TSLA: $250
MSFT: $420
GOOGL: $170
AMZN: $190
```

---

## 3. Ask how many stocks the user wants

The program asks:

```text
How many different stocks do you want to buy?
```

For example:

```text
2
```

This means the user wants to enter information for two different stocks.

---

## 4. Enter stock name

The user enters a stock symbol:

```text
Enter stock name #1: AAPL
```

The program converts the input to uppercase so that inputs such as:

```text
aapl
Aapl
AAPL
```

can all be recognized as:

```text
AAPL
```

---

## 5. Validate the stock

The program checks whether the entered stock exists in the dictionary.

```python
if stock_name not in stock_prices:
    print("Stock not available.")
```

If the stock isn't available, the program displays:

```text
Stock not available.
```

---

## 6. Enter quantity

The user enters how many shares they want:

```text
Enter quantity of AAPL: 5
```

---

## 7. Calculate investment

The program calculates:

```python
investment = stock_prices[stock_name] * quantity
```

For example:

```text
AAPL = $180
Quantity = 5

180 × 5 = $900
```

---

## 8. Calculate total investment

Each individual investment is added to:

```python
total_investment
```

At the end, the program displays the total value.

---

# 🖥️ Example Output

```text
========================================
       STOCK PORTFOLIO TRACKER
========================================

Available stocks:
AAPL: $180
TSLA: $250
MSFT: $420
GOOGL: $170
AMZN: $190

How many different stocks do you want to buy? 3

Enter stock name #1: AAPL
Enter quantity of AAPL: 5
5 shares of AAPL = $900.00

Enter stock name #2: TSLA
Enter quantity of TSLA: 2
2 shares of TSLA = $500.00

Enter stock name #3: MSFT
Enter quantity of MSFT: 3
3 shares of MSFT = $1260.00

========================================
Total Investment: $2660.00
========================================
```

---

# 🧮 Calculation Example

Suppose the user enters:

```text
AAPL → 5 shares
TSLA → 2 shares
MSFT → 3 shares
```

The calculations are:

```text
AAPL:
$180 × 5 = $900

TSLA:
$250 × 2 = $500

MSFT:
$420 × 3 = $1260
```

Therefore:

```text
Total Investment
= $900 + $500 + $1260
= $2660
```

---

# 🧠 Key Python Concepts

This project demonstrates several fundamental Python programming concepts.

## Dictionary

A dictionary is used to store stock names and prices:

```python
stock_prices = {
    "AAPL": 180,
    "TSLA": 250
}
```

The stock symbol is the **key**, while the stock price is the **value**.

---

## User Input

The `input()` function is used to collect information from the user:

```python
stock_name = input("Enter stock name: ")
```

and:

```python
quantity = int(input("Enter quantity: "))
```

---

## Basic Arithmetic

The investment is calculated using multiplication:

```python
investment = stock_prices[stock_name] * quantity
```

The total is calculated by adding each investment:

```python
total_investment += investment
```

---

## For Loop

A `for` loop allows the program to process multiple stocks:

```python
for i in range(number_of_stocks):
```

---

## Conditional Statement

An `if` statement checks whether the stock exists:

```python
if stock_name not in stock_prices:
    print("Stock not available.")
```

---

## String Handling

The `.upper()` method converts stock names to uppercase:

```python
stock_name = input(...).upper()
```

This makes user input more flexible.

---

# 🚀 Installation

## Prerequisites

You only need:

* Python 3.x
* VS Code or another code editor
* Command Prompt / PowerShell / Terminal

Check your Python installation:

```bash
python --version
```

Example:

```text
Python 3.10.0
```

---

# ▶️ How to Run

## 1. Clone the repository

```bash
git clone https://github.com/hassaan492005/CodeAlpha_StockPortfolioTracker.git
```

## 2. Enter the project directory

```bash
cd CodeAlpha_StockPortfolioTracker
```

## 3. Run the application

```bash
python stock_tracker.py
```

The application will start directly in the terminal.

---

# 📊 Input and Output

### Input

The user provides:

* Number of different stocks
* Stock name
* Quantity of shares

### Output

The program provides:

* Individual investment value
* Total investment value

---

# 🛡️ Limitations

This project intentionally follows the simplified requirements of the task.

### Current limitations:

* Stock prices are manually defined.
* Prices are not real-time.
* No stock market API is used.
* No database is used.
* Portfolio information is not permanently stored.
* Only predefined stocks can be selected.
* The application runs in the console.

These limitations keep the project simple and focused on fundamental Python programming.

---

# 🔮 Future Improvements

The project can be expanded in the future with:

* 📡 Live stock prices using an API
* 💾 Save portfolio to CSV
* 📂 Load previously saved portfolios
* 📊 Portfolio performance tracking
* 📈 Profit and loss calculation
* 💹 Percentage returns
* 🗃️ Database storage
* 🖥️ Graphical user interface
* 🌐 Web-based interface
* 🔐 User accounts
* 📊 Portfolio charts
* 🔔 Price alerts

---

# 🎓 Learning Objectives

The project was created to practice:

* Python dictionaries
* Variables
* User input
* Output formatting
* Basic arithmetic
* Loops
* Conditional statements
* String manipulation
* Simple financial calculations
* Basic program structure

---

# 📜 Task Information

**Task:** CodeAlpha Task 2 – Stock Portfolio Tracker

**Project Type:** Console Application

**Programming Language:** Python

**Difficulty:** Beginner

**Main Concepts:**

```text
Dictionary
Input / Output
Basic Arithmetic
Loops
Conditional Statements
String Handling
```

---

# 👨‍💻 Author

**Hassaan Hussain**

GitHub:

[https://github.com/hassaan492005](https://github.com/hassaan492005)

---

# 📄 License

This project was created for **educational and learning purposes** as part of the CodeAlpha project/task.

---

## ⭐ Acknowledgement

This project was developed to practice fundamental Python programming concepts and demonstrate how dictionaries, user input, loops, conditional statements, and arithmetic operations can be combined to build a simple stock portfolio calculator.
