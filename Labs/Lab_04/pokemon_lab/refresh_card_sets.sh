#!/bin/bash
echo "we are refreshing all card sets in card_set_lookup/"

for FILE in card_set_lookup/*.json; do
	if [ ! -e "$FILE" ]; then
        echo "No JSON files found in card_set_lookup/. Nothing to refresh."
        exit 0
    fi
	SET_ID=$(basename "$FILE" .json)
	echo "We are updating set: $SET_ID "
	curl -s "https://api.pokemontcg.io/v2/cards?q=set.id:$SET_ID" -o "$FILE"
	echo "Updated data written to $FILE"
done

echo "all card sets have been refreshed."
