"""Step 1. The teacher: Gemma 4 writes short stories into stories.txt.

    python 1_write_stories.py         about 1,200 stories
    python 1_write_stories.py 300     fewer, to try it quickly
"""
import random
import re
import sys

import gemma
from tiny_gpt import HERE

WHO = "cat dog cow goat hen duck boy girl mother father grandmother farmer baker crow frog monkey rabbit elephant parrot fish".split()
WHAT = ["loses a ball", "finds a red bag", "makes tea", "shares bread", "is afraid of the dark", "learns to swim", "helps a friend",
        "wants a mango", "hears a loud sound", "plants a seed", "breaks a cup", "flies a kite"]
WHERE = ["in the kitchen", "near the river", "at the market", "in the garden", "on the bus", "at school", "on the farm", "under a big tree", "in the rain", "by the sea"]


def stories_in(answer):
    """One story per item, with only the letters the small brain knows."""
    answer = re.sub(r"[ \t]+\n", "\n", answer.replace("\r", "").replace("*", "").replace("’", "'"))
    for part in answer.split("\n\n") if answer.count("\n\n") >= 4 else answer.split("\n"):
        story = re.sub(r"^\s*(Story\s*)?\d*\s*[:.)-]*\s*", "", " ".join(part.split()))
        story = re.sub(r"[^A-Za-z0-9 .,!?'-]", "", story).strip()
        if 50 < len(story) < 400:
            yield story


wanted = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
made = 0
with open(HERE / "stories.txt", "w", encoding="utf-8") as book:
    while made < wanted:
        ideas = [f"Story {i}: a {random.choice(WHO)} who {random.choice(WHAT)} {random.choice(WHERE)}." for i in range(1, 11)]
        answer = gemma.ask("Write 10 tiny stories for a three year old child. Each story is 3 short sentences, about 25 words. Use only very simple words. "
                           "One story per line, no numbers, no titles, no quotes, no bold.\n" + "\n".join(ideas))
        for story in stories_in(answer):
            book.write(story + "\n")
            made += 1
        book.flush()
        print(made, "stories", flush=True)
gemma.rest()
