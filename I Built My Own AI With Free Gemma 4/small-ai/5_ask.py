"""Step 5. Talk to the shop brain. Ask the price of tea. Then ask about something that is not in the shop.

    python 5_ask.py
    python 5_ask.py "how much is a house?"
"""
import sys

from tiny_gpt import load, write

brain = load("shop_brain.pt")


def answer(question):
    return write(brain, f"\nQ: {question.strip().lower()}\nA:", 60, 0, "\n").strip()


if len(sys.argv) > 1:
    print(answer(" ".join(sys.argv[1:])))
else:
    print("Ask a price. Press Enter on an empty line to stop.")
    while question := input("> "):
        print(answer(question))
