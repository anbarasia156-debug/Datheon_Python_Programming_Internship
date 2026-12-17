import csv

def load_prices_from_csv(filename):
    prices = {}
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                # உங்கள் CSV ஃபைலில் உள்ள Column பெயர்களுக்கு ஏற்ப 'Symbol' மற்றும் 'Price' என்பதை மாற்றிக்கொள்ளவும்
                symbol = row.get("Symbol", "").strip().upper()
                price_str = row.get("Price", "").strip().replace("$", "").replace(",", "")
                if symbol and price_str:
                    prices[symbol] = float(price_str)
    except FileNotFoundError:
        print(f"Warning: '{filename}' காணப்படவில்லை. கைமுறையாக current price உள்ளிடவும்.")
    except KeyError:
        print("Warning: CSV நெடுவரிசை (column) பெயர்களைச் சரிபார்க்கவும்.")
    return prices

def main():
    csv_dataset = "sp500_tickers.csv"  # டவுன்லோட் செய்த CSV ஃபைலின் பெயரை இங்கு இடவும்
    market_prices = load_prices_from_csv(csv_dataset)

    portfolio = {}

    print("=== Stock Portfolio Performance Tracker ===")
    while True:
        ticker = input("\nStock Ticker உள்ளிடவும் (முடிக்க 'done' என டைப் செய்யவும்): ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            continue

        try:
            buy_price = float(input(f"{ticker} வாங்கிய விலை (Buy Price): "))
            quantity = float(input(f"{ticker} பங்குகளின் எண்ணிக்கை (Quantity): "))

            if ticker in market_prices:
                current_price = market_prices[ticker]
                print(f"CSV-லிருந்து கிடைத்த Current Price ({ticker}): ${current_price:.2f}")
            else:
                current_price = float(input(f"{ticker} தற்போதைய விலை (Current Price): "))

            invested = buy_price * quantity
            current_value = current_price * quantity
            gain_loss_pct = ((current_value - invested) / invested) * 100 if invested > 0 else 0.0

            portfolio[ticker] = {
                "ticker": ticker,
                "quantity": quantity,
                "buy_price": buy_price,
                "current_price": current_price,
                "invested": invested,
                "current_value": current_value,
                "gain_loss_pct": gain_loss_pct,
            }
        except ValueError:
            print("தயவுசெய்து சரியான எண்களை உள்ளிடவும்.")

    if not portfolio:
        print("\nஎந்த ஸ்டாக்கும் சேர்க்கப்படவில்லை.")
        return

    total_invested = 0.0
    total_current_value = 0.0

    print("\n" + "=" * 78)
    print(f"{'TICKER':<8} {'QTY':<8} {'BUY':<10} {'CURR':<10} {'VALUE':<12} {'GAIN/LOSS %':<12}")
    print("=" * 78)

    summary_rows = []
    for item in portfolio.values():
        total_invested += item["invested"]
        total_current_value += item["current_value"]

        print(
            f"{item['ticker']:<8} "
            f"{item['quantity']:<8.2f} "
            f"${item['buy_price']:<9.2f} "
            f"${item['current_price']:<9.2f} "
            f"${item['current_value']:<11.2f} "
            f"{item['gain_loss_pct']:>+10.2f}%"
        )

        summary_rows.append({
            "Ticker": item["ticker"],
            "Quantity": round(item["quantity"], 2),
            "Buy_Price": round(item["buy_price"], 2),
            "Current_Price": round(item["current_price"], 2),
            "Invested_Capital": round(item["invested"], 2),
            "Current_Value": round(item["current_value"], 2),
            "Gain_Loss_Pct": round(item["gain_loss_pct"], 2),
        })

    overall_pct = ((total_current_value - total_invested) / total_invested) * 100 if total_invested > 0 else 0.0
    print("=" * 78)
    print(f"Total Invested Capital : ${total_invested:,.2f}")
    print(f"Total Portfolio Value  : ${total_current_value:,.2f}")
    print(f"Overall Gain / Loss %  : {overall_pct:+.2f}%")

    output_csv = "portfolio_summary.csv"
    fieldnames = [
        "Ticker", "Quantity", "Buy_Price", "Current_Price",
        "Invested_Capital", "Current_Value", "Gain_Loss_Pct"
    ]
    with open(output_csv, mode="w", newline="", encoding="utf-8") as out_file:
        writer = csv.DictWriter(out_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"\nமுடிவுகள் '{output_csv}' கோப்பில் சேமிக்கப்பட்டுள்ளன.")

if __name__ == "__main__":
    main()