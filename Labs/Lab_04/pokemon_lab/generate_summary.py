#!/usr/bin/env python3
import os
import sys
import pandas as pd

def generate_summary(portfolio_file):
    if not os.path.exists(portfolio_file):
        print(f"Error: file not found.", file=sys.stderr)
        sys.exit(1)

    df = pd.read_csv(portfolio_file)

    if df.empty:
        print(f"The portfolio file  is empty. No data to summarize.")
        return

    total_portfolio_value = df["card_market_value"].sum()

    idx = df["card_market_value"].idxmax()
    most_valuable_card = df.loc[idx]

    print("\n Pokémon Card Portfolio Summary")
    print(f"\n Total Portfolio Market Value: ${total_portfolio_value:,.2f}")
    print("\n Most Valuable Card:")
    print(f"Name: {most_valuable_card['card_name']}")
    print(f"Set: {most_valuable_card['set_name']}")
    print(f"Market Value: ${most_valuable_card['card_market_value']:,.2f}")


def main():
    generate_summary("card_portfolio.csv")

def test():
    generate_summary("test_card_portfolio.csv")

if __name__ == "__main__":
    print("running in the test mode", file=sys.stderr)
    test()
