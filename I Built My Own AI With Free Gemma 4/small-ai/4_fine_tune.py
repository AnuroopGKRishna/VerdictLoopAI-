"""Step 4. The job: the same brain learns the shop's prices, with the exam before and after. Saves shop_brain.pt."""
import json

import torch

from tiny_gpt import DEVICE, HERE, load, to_numbers, train, write

exam = json.loads((HERE / "shop_exam.json").read_text(encoding="utf-8"))
lessons = to_numbers((HERE / "shop_lessons.txt").read_text(encoding="utf-8"))
torch.manual_seed(2)
brain = load("brain.pt")


def sit_exam():
    return sum(write(brain, f"\nQ: {row['question']}\nA:", 60, 0, "\n").strip() == row["answer"] for row in exam)


print("Before:", sit_exam(), "of", len(exam))
seconds = 0
for steps in (100, 100, 200):
    seconds += train(brain, lessons, steps, speed=0.0005, show_every=0)
    print(f"After {seconds:.0f} seconds:", sit_exam(), "of", len(exam), flush=True)
torch.save(brain.state_dict(), HERE / "shop_brain.pt")
print("\nNow ask it for a story:\n" + write(brain, letters=200))
