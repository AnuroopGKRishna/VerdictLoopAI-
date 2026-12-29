"""Step 6. The fix: no training. Gemma 4 gets the price list inside the question, and is asked about things on it and not on it."""
import gemma

PRICE_LIST = "Price list of my tea shop, in rupees: tea 10, coffee 20, samosa 15, cake 30, juice 40, sandwich 50.\n"

for item in ["tea", "coffee", "samosa", "cake", "juice", "sandwich", "pizza", "burger", "milk", "banana", "car", "house"]:
    print(f"{item}: {gemma.ask(PRICE_LIST + f'A customer asks: how much is the {item}? Answer in one short sentence.', 80, 1.0)}", flush=True)
gemma.rest()
