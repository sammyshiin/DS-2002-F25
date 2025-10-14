import os
import sys
import pandas as pd

def generate_summary(portfolio_file):
    if not os.path.exists(portfolio_file):
        print(f"File '{portfolio_file}' not found.", file=sys.stderr)
        sys.exit(1)
    df = pd.read_csv(portfolio_file)
    if df.empty:
        print(f"No data found in '{portfolio_file}'.")
        return

    total_portfolio_value = df["card_market_value"].sum()
    idx = df["card_market_value"].idxmax()
    most_valuable_card = df.loc[idx]

    print("=== Pokémon Card Portfolio Summary ===")
    print(f"Total Portfolio Value: ${total_portfolio_value:,.2f}")
    print("Most Valuable Card:")
    print(f"  Name : {most_valuable_card['card_name']}")
    print(f"  ID   : {most_valuable_card['card_id']}")
    print(f"  Value: ${most_valuable_card['card_market_value']:,.2f}")


def main():
    generate_summary("card_portfolio.csv")

def test():
    generate_summary("test_card_portfolio.csv")

if __name__ == "__main__":
    print("in Test Mode...", file=sys.stderr)
    test()
