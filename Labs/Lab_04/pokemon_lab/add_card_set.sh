#!/bin/bash

read -p "Enter the TCG Card Set ID: " SET_ID
if [ -z "$SET_ID" ]; then
    echo "Error: Set ID cannot be empty." >&2
    exit 1
fi
echo "We are fetching data for set ID you provided: $SET_ID ..."

OUTPUT_DIR="card_set_lookup"
OUTPUT_FILE="$OUTPUT_DIR/${SET_ID}.json"

curl -s "https://api.pokemontcg.io/v2/cards?q=set.id:$SET_ID" -o "$OUTPUT_FILE"
