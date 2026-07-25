import csv
from datetime import datetime


STOCK_PRICES = {
    "AAPL":  180.00,
    "TSLA":  250.00,
    "GOOGL": 175.50,
    "AMZN":  178.25,
    "MSFT":  420.80,
    "NVDA":  561.00
}

def display_available_stocks():
    """Print the current stock universe in a tidy table."""
    print("\n── Available Stocks ─────────────────────────")
    print(f"{'Ticker':<8} {'Price (USD)':<12}")
    print("─" * 22)
    for ticker, price in sorted(STOCK_PRICES.items()):
        print(f"{ticker:<8} ${price:<8.2f}")
    print("─" * 22)

def get_portfolio_from_user():
    """
    Repeatedly ask the user for ticker + quantity until they enter 'done'.
    Returns a list of (ticker, qty, unit_price, subtotal) tuples.
    """
    holdings = []

    print("\nEnter your holdings one at a time.")
    print("Format: TICKER QUANTITY   (e.g. AAPL 10)")
    print("Type 'done' when finished.\n")

    while True:
        raw = input(">>> ").strip()
        if raw.lower() in ("done", "quit", "exit", ""):
            break

        parts = raw.split()
        if len(parts) != 2:
            print("  [!] Expected format: TICKER QUANTITY (e.g. AAPL 10)")
            continue

        ticker, qty_str = parts[0].upper(), parts[1]

        # Validate ticker
        if ticker not in STOCK_PRICES:
            print(f"  [!] Unknown ticker '{ticker}'. Available: {', '.join(sorted(STOCK_PRICES))}")
            continue

        # Validate quantity
        try:
            qty = int(qty_str)
            if qty <= 0:
                print("  [!] Quantity must be a positive integer.")
                continue
        except ValueError:
            print("  [!] Quantity must be a whole number (e.g. 10).")
            continue

        unit_price = STOCK_PRICES[ticker]
        subtotal = qty * unit_price
        holdings.append((ticker, qty, unit_price, subtotal))

        print(f"  [+] Added {qty} x {ticker} @ ${unit_price:.2f} = ${subtotal:.2f}")

    return holdings

def display_portfolio(holdings):
    """Print a formatted summary of the portfolio."""
    if not holdings:
        print("\nNo holdings entered.")
        return 0.0

    print("\n" + "═" * 55)
    print(f"{'Ticker':<8} {'Qty':>5} {'Price':>9} {'Subtotal':>12}")
    print("─" * 55)

    grand_total = 0.0
    for ticker, qty, unit_price, subtotal in holdings:
        grand_total += subtotal
        print(f"{ticker:<8} {qty:>5}  ${unit_price:>6.2f}  ${subtotal:>8.2f}")

    print("═" * 55)
    print(f"{'TOTAL':<14} ${grand_total:>8.2f}")
    print("═" * 55)

    return grand_total

def save_to_file(holdings, grand_total):
    """Append a timestamped portfolio snapshot to a CSV file."""
    filename = "portfolio_log.csv"
    is_new = not __import__("os").path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # Write header only if the file is brand new
        if is_new:
            writer.writerow(["Timestamp", "Ticker", "Quantity", "Unit_Price", "Subtotal", "Grand_Total"])

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for ticker, qty, unit_price, subtotal in holdings:
            writer.writerow([now, ticker, qty, f"{unit_price:.2f}", f"{subtotal:.2f}", ""])
        # One extra row with the grand total
        writer.writerow([now, "--- GRAND TOTAL ---", "", "", "", f"{grand_total:.2f}"])
        writer.writerow([])  # blank separator row

    print(f"\n[+] Portfolio appended to '{filename}'.")

def main():
    print("📊  STOCK PORTFOLIO TRACKER")
    print("─" * 40)

    display_available_stocks()
    holdings = get_portfolio_from_user()

    if not holdings:
        print("\nNothing to display. Goodbye!")
        return

    grand_total = display_portfolio(holdings)

    
    save_choice = input("\nSave this portfolio to CSV? (y/n): ").strip().lower()
    if save_choice in ("y", "yes"):
        save_to_file(holdings, grand_total)
        print("[+] Done — you can open portfolio_log.csv in Excel or any text editor.")


if __name__ == "__main__":
    main()