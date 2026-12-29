"""The small brain: a tiny GPT made from nothing with PyTorch. One token is one letter."""
import math
import time
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

HERE = Path(__file__).parent
DEVICE = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"

LOOK_BACK = 192   # how many letters it can look back
WIDTH = 256       # how many numbers describe one letter
LAYERS = 4
HEADS = 4

LETTERS = "\n" + "".join(sorted(set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,!?'-:")))
NUMBER_OF = {letter: i for i, letter in enumerate(LETTERS)}


def to_numbers(text):
    return torch.tensor([NUMBER_OF[c] for c in text if c in NUMBER_OF])


def to_text(numbers):
    return "".join(LETTERS[i] for i in numbers)


class Block(nn.Module):
    """One layer: look at the earlier letters (attention), then think about them (the small network)."""

    def __init__(self):
        super().__init__()
        self.norm1, self.norm2 = nn.LayerNorm(WIDTH), nn.LayerNorm(WIDTH)
        self.qkv = nn.Linear(WIDTH, 3 * WIDTH)
        self.out = nn.Linear(WIDTH, WIDTH)
        self.think = nn.Sequential(nn.Linear(WIDTH, 4 * WIDTH), nn.GELU(), nn.Linear(4 * WIDTH, WIDTH))
        self.drop = nn.Dropout(0.1)

    def forward(self, x):
        batch, length, _ = x.shape
        q, k, v = (part.view(batch, length, HEADS, WIDTH // HEADS).transpose(1, 2) for part in self.qkv(self.norm1(x)).split(WIDTH, 2))
        seen = F.scaled_dot_product_attention(q, k, v, is_causal=True)   # only backwards, never forwards
        x = x + self.drop(self.out(seen.transpose(1, 2).reshape(batch, length, WIDTH)))
        return x + self.drop(self.think(self.norm2(x)))


class TinyGPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.letter = nn.Embedding(len(LETTERS), WIDTH)
        self.place = nn.Embedding(LOOK_BACK, WIDTH)
        self.layers = nn.Sequential(*[Block() for _ in range(LAYERS)])
        self.norm = nn.LayerNorm(WIDTH)
        self.next_letter = nn.Linear(WIDTH, len(LETTERS))

    def forward(self, ids):
        places = torch.arange(ids.shape[1], device=ids.device)
        return self.next_letter(self.norm(self.layers(self.letter(ids) + self.place(places))))


@torch.no_grad()
def write(model, start="\n", letters=160, surprise=0.7, stop=None):
    """Guess the next letter, add it, and guess again. surprise=0 always takes the most likely letter."""
    model.eval()
    ids = to_numbers(start)[None].to(DEVICE)
    for _ in range(letters):
        scores = model(ids[:, -LOOK_BACK:])[:, -1]
        if surprise > 0:
            new = torch.multinomial(F.softmax(scores / surprise, -1), 1)
        else:
            new = scores.argmax(-1, keepdim=True)
        ids = torch.cat([ids, new], 1)
        if stop and LETTERS[ids[0, -1]] == stop:
            break
    model.train()
    return to_text(ids[0].tolist())[len(start):]


def train(model, lessons, steps, speed, show_every=500, batch=48):
    """Show the brain pieces of the lessons and correct its guesses, step by step. Returns the seconds it took."""
    helper = torch.optim.AdamW(model.parameters(), lr=speed, weight_decay=0.05)
    began = time.time()
    for step in range(steps + 1):
        slow_down = 0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * step / steps))
        for group in helper.param_groups:
            group["lr"] = speed * min(1, (step + 1) / 100) * slow_down
        starts = torch.randint(len(lessons) - LOOK_BACK - 1, (batch,))
        seen = torch.stack([lessons[i:i + LOOK_BACK] for i in starts]).to(DEVICE)
        wanted = torch.stack([lessons[i + 1:i + LOOK_BACK + 1] for i in starts]).to(DEVICE)
        loss = F.cross_entropy(model(seen).view(-1, len(LETTERS)), wanted.view(-1))
        helper.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1)
        helper.step()
        if show_every and step % show_every == 0:
            print(f"step {step:5d}  {time.time() - began:6.1f} s  mistakes {loss.item():.2f}  writes: {write(model, letters=90)!r}", flush=True)
    return time.time() - began


def load(name):
    model = TinyGPT().to(DEVICE)
    model.load_state_dict(torch.load(HERE / name, map_location=DEVICE))
    return model
