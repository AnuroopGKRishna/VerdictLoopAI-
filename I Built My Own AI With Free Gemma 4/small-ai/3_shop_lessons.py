"""Step 3. Gemma writes many ways to ask a price. Your own list gives the answers. Change PRICES to your shop."""
import json
import random
import re

import gemma
from tiny_gpt import HERE

PRICES = {"tea": 10, "coffee": 20, "samosa": 15, "cake": 30, "juice": 40, "sandwich": 50}   # sample prices

ways = set()
for _ in range(8):
    if len(ways) >= 85:
        break
    answer = gemma.ask("Write 40 different short ways a customer in a small tea shop asks for the price of the ITEM. Always write the word ITEM for the product. "
                       "Between 3 and 9 words, simple words, one per line, no numbers.", 900, 1.1)
    for line in answer.replace("*", "").replace("’", "'").splitlines():
        line = re.sub(r"[^A-Za-z ?,']", "", re.sub(r"^\s*\d*[.)-]*\s*", "", line)).strip().lower().replace("item", "ITEM")
        if line.count("ITEM") == 1 and 3 <= len(line.split()) <= 10:
            ways.add(line.rstrip("?., ") + "?")

ways = sorted(ways)
random.Random(3).shuffle(ways)
kept = len(ways) // 5                      # 1 in 5 ways of asking is kept for the exam and never trained on
exam, study = ways[:kept], ways[kept:]
lessons = [f"Q: {way.replace('ITEM', item)}\nA: {item.capitalize()} is {price} rupees.\n" for way in study for item, price in PRICES.items()]
random.Random(4).shuffle(lessons)
(HERE / "shop_lessons.txt").write_text("".join(lessons), encoding="utf-8")
questions = [{"question": way.replace("ITEM", item), "answer": f"{item.capitalize()} is {price} rupees."} for way in exam for item, price in PRICES.items()]
(HERE / "shop_exam.json").write_text(json.dumps(questions, indent=1), encoding="utf-8")
print(len(lessons), "lessons,", len(questions), "exam questions")
gemma.rest()
