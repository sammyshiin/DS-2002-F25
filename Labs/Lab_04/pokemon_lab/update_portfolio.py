import os
import sys
import pandas as pd
import json

def _load_lookup_data(lookup_dir):
    all_lookup_df = []

    for file in os.listdir(lookup_dir):
        if file.endswith(".json"):
            filepath = os.path.join(lookup_dir, file)
            with open(filepath, "r") as f:
                data = json.load(f)

            df = pd.json_normalize(data.get("data", []))

            # Ensure price columns exist
            holo_prices = df.get("tcgplayer.prices.holofoil.market")
            normal_prices = df.get("tcgplayer.prices.normal.market")

            df["card_market_value"] = 0.0
            if holo_prices is not None:
                df["card_market_value"] = holo_prices.fillna(0.0)
            if normal_prices is not None:
                df["card_market_value"] = df["card_market_value"].mask(df["card_market_value"]==0, normal_prices.fillna(0.0))

            # Rename columns safely
            df = df.rename(columns={
                "id": "card_id",
                "name": "card_name",
                "number": "card_number",
                "set.id": "set_id",
                "set.name": "set_name",
            })

            # Make sure all required columns exist even if missing
            for col in ["card_id", "card_name", "card_number", "set_id", "set_name", "card_market_value"]:
                if col not in df.columns:
                    df[col] = None

            df = df[["card_id", "card_name", "card_number", "set_id", "set_name", "card_market_value"]]
            all_lookup_df.append(df)

    if not all_lookup_df:
        return pd.DataFrame(columns=["card_id", "card_name", "card_number", "set_id", "set_name", "card_market_value"])

    lookup_df = pd.concat(all_lookup_df, ignore_index=True)
    lookup_df = lookup_df.sort_values("card_market_value", ascending=False)
    lookup_df = lookup_df.drop_duplicates(subset=["card_id"], keep="first")
    return lookup_df



def _load_inventory_data(inventory_dir):
    inventory_data = []

    for file in os.listdir(inventory_dir):
        if file.endswith(".csv"):
            filepath = os.path.join(inventory_dir, file)
            df = pd.read_csv(filepath)
            inventory_data.append(df)

    if not inventory_data:
        return pd.DataFrame(
            columns=[
                "card_name",
                "set_id",
                "card_number",
                "binder_name",
                "page_number",
                "slot_number",
                "card_id",
            ]
        )

    inventory_df = pd.concat(inventory_data, ignore_index=True)

    inventory_df["card_id"] = (
        inventory_df["set_id"].astype(str)
        + "-"
        + inventory_df["card_number"].astype(str)
    )

    return inventory_df


def update_portfolio(inventory_dir, lookup_dir, output_file):
    lookup_df = _load_lookup_data(lookup_dir)
    inventory_df = _load_inventory_data(inventory_dir)

    final_cols = [
        "index",
        "card_id",
        "card_name",
        "set_name",
        "card_market_value",
        "binder_name",
        "page_number",
        "slot_number",
    ]

    if inventory_df.empty:
        print("No inventory data found.", file=sys.stderr)
        pd.DataFrame(columns=final_cols).to_csv(output_file, index=False)
        return

    # **THE FIX IS HERE:** Drop 'card_name' from the inventory to prevent a merge conflict.
    # The name from the lookup table will be used as the source of truth.
    merged_df = pd.merge(
        inventory_df.drop(columns=["card_name"]),
        lookup_df[["card_id", "card_name", "set_name", "card_market_value"]],
        on="card_id",
        how="left",
    )

    merged_df["card_market_value"] = merged_df["card_market_value"].fillna(0.0)
    merged_df["set_name"] = merged_df["set_name"].fillna("NOT_FOUND")
    merged_df["index"] = (
        merged_df["binder_name"].astype(str)
        + "-"
        + merged_df["page_number"].astype(str)
        + "-"
        + merged_df["slot_number"].astype(str)
    )

    merged_df.to_csv(output_file, columns=final_cols, index=False)
    print(f"Successfully updated and saved to '{output_file}'.")


def main():
    update_portfolio(
        inventory_dir="./card_inventory/",
        lookup_dir="./card_set_lookup/",
        output_file="card_portfolio.csv",
    )


def test():
    update_portfolio(
        inventory_dir="./card_inventory_test/",
        lookup_dir="./card_set_lookup_test/",
        output_file="test_card_portfolio.csv",
    )


if __name__ == "__main__":
    print("the script is starting in Test Mode...", file=sys.stderr)
    test()

