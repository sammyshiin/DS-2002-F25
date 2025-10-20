#!/usr/bin/env python3
import os
import sys
import pandas as pd
import json

def _load_lookup_data(lookup_dir):
    all_lookup_df = []

    for filename in os.listdir(lookup_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(lookup_dir, filename)

            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)

            df = pd.json_normalize(data.get('data', []))

            df['card_id'] = df['set.id'] + "-" + df['number']

            holo_prices = df.get('tcgplayer.prices.holofoil.market', pd.Series([0]*len(df)))
            normal_prices = df.get('tcgplayer.prices.normal.market', pd.Series([0]*len(df)))
            df['card_market_value'] = holo_prices.fillna(normal_prices).fillna(0.0)

            df = df.rename(columns={
                'name': 'card_name',
                'number': 'card_number',
                'set.name': 'set_name'
            })

            required_cols = [
                "card_id",
                "card_name",
                "card_number",
                "set_id",
                "set_name",
                "card_market_value",
            ]
            for col in required_cols:
                if col not in df.columns:
                    df[col] = None if col != 'card_market_value' else 0.0

            all_lookup_df.append(df[required_cols].copy())

    if not all_lookup_df:
        return pd.DataFrame(columns=required_cols)

    lookup_df = pd.concat(all_lookup_df, ignore_index=True)

    lookup_df = lookup_df.sort_values(by="card_market_value", ascending=False)
    lookup_df = lookup_df.drop_duplicates(subset=["card_id"], keep="first")

    return lookup_df


def _load_inventory_data(inventory_dir):
    inventory_data = []

    for filename in os.listdir(inventory_dir):
        if filename.endswith(".csv"):
            filepath = os.path.join(inventory_dir, filename)
            df = pd.read_csv(filepath)
            inventory_data.append(df)

    if not inventory_data:
        return pd.DataFrame()

    inventory_df = pd.concat(inventory_data, ignore_index=True)

    inventory_df["card_id"] = (
        inventory_df["set_id"].astype(str) + "-" + inventory_df["card_number"].astype(str)
    )

    return inventory_df


def update_portfolio(inventory_dir, lookup_dir, output_file):
    lookup_df = _load_lookup_data(lookup_dir)
    inventory_df = _load_inventory_data(inventory_dir)

    if inventory_df.empty:
        print("No inventory data found.", file=sys.stderr)
        empty_df = pd.DataFrame(
            columns=[
                "index",
                "binder_name",
                "page_number",
                "slot_number",
                "card_name",
                "set_name",
                "card_market_value",
            ]
        )
        empty_df.to_csv(output_file, index=False)
        return

    merged_df = pd.merge(
        inventory_df,
        lookup_df[["card_id", "card_name", "set_name", "card_market_value"]],
        on="card_id",
        how="left",
        suffixes=("_inv", "_lookup")
    )

    if "card_name_lookup" in merged_df.columns:
        merged_df["card_name"] = merged_df["card_name_lookup"].combine_first(merged_df["card_name_inv"])
    else:
        merged_df["card_name"] = merged_df["card_name_inv"]

    merged_df["card_market_value"] = merged_df["card_market_value"].fillna(0.0)
    merged_df["set_name"] = merged_df["set_name"].fillna("NOT_FOUND")

    merged_df["index"] = (
        merged_df["binder_name"].astype(str)
        + "-"
        + merged_df["page_number"].astype(str)
        + "-"
        + merged_df["slot_number"].astype(str)
    )

    final_cols = [
        "index",
        "binder_name",
        "page_number",
        "slot_number",
        "card_name",
        "set_name",
        "card_market_value",
    ]
    merged_df[final_cols].to_csv(output_file, index=False)
    print(f"Portfolio successfully updated and saved to {output_file}")




def main():
    update_portfolio("./card_inventory/", "./card_set_lookup/", "card_portfolio.csv")


def test():
    update_portfolio("./card_inventory_test/", "./card_set_lookup_test/", "test_card_portfolio.csv")


if __name__ == "__main__":
    print("the script is running in test mode...", file=sys.stderr)
    test()

