#!/bin/bash
echo "Refreshing all card sets in the card_set_lookup/ directory"

for FILE in card_set_lookup/*.json; do
	[ -e "$FILE" ] || { echo "No card set files found to refresh."; exit 0; }
	SET_ID=$(basename "$FILE" .json)
	echo "We are updating set: $SET_ID "
	curl -s "https://api.pokemontcg.io/v2/cards?q=set.id:$SET_ID" -o "$FILE"
	if [ $? -eq 0 ]; then
	echo "Data for '$SET_ID' successfully refreshed and saved to '$FILE'"
	fi
done

echo "all card sets have been refreshed."
