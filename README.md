# 💱 Currency Converter

A command-line app that converts money between currencies using **live exchange rates** from the [Frankfurter API](https://frankfurter.dev).

## How to run

```bash
pip install -r requirements.txt
python converter.py
```

## Example

```
Amount (or q to quit): 50
From: USD
To: IDR
50.0 USD = 918,900.00 IDR

Amount (or q to quit): abc
Please type a number, like 50 or 12.5
Amount (or q to quit): q
Bye! 👋
```

## Features

- **Live rates**: fetches today's exchange rate from a free public API
- **30 currencies**: USD, IDR, JPY, EUR, SGD, AUD and more
- **Handles bad input**: typing letters instead of a number or an unknown currency code shows a helpful message instead of crashing
- **Keeps running**: convert as many times as you want, type `q` to quit
- **Case-insensitive**: `usd`, `USD` and `Usd` all work
- **Readable output**: thousands separators and 2 decimals (`918,900.00`)

## How it works

| Function | Job |
|---|---|
| `get_rate(from_cur, to_cur)` | Calls the API and returns the exchange rate (or `None` if the currency is unknown) |
| `convert(amount, rate)` | Does the math |
| `main()` | Talks to the user: asks for input, handles errors, prints the result |

## Built with

- Python 3.13
- [requests](https://pypi.org/project/requests/)

## What I learned

- **APIs and JSON**: how to send a request with parameters and read a nested JSON response, like `data["rates"][to_cur]`, using a variable as the key so it works for any currency
- **Handling errors**: using `try/except` so bad input doesn't crash the app, checking the status code (`200` = OK, `404` = not found), and the difference between `break` (quit the loop) and `continue` (ask again)
- **Splitting code into functions**: each function has one job, which makes bugs much easier to find
- **Debugging**: reading tracebacks from the bottom up, and using VS Code breakpoints to find bugs that don't crash but give the wrong answer
- **Git and GitHub**: making commits as save points