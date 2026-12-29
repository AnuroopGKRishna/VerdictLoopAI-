"""Step 2. The school: an empty brain learns to write from stories.txt. Saves brain.pt.

    python 2_train.py          3,000 steps, as in the video
    python 2_train.py 500      shorter, to try it (it will write worse)
"""
import sys

import torch

from tiny_gpt import DEVICE, HERE, TinyGPT, to_numbers, train, write

steps = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
torch.manual_seed(1)
brain = TinyGPT().to(DEVICE)
print(f"{sum(p.numel() for p in brain.parameters()):,} numbers, training on: {DEVICE}")
lessons = to_numbers((HERE / "stories.txt").read_text(encoding="utf-8"))
seconds = train(brain, lessons, steps, speed=0.001)
torch.save(brain.state_dict(), HERE / "brain.pt")
print(f"\nDone in {seconds:.0f} seconds. A story of its own:\n{write(brain, letters=300)}")
