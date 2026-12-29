# The small brain, step by step

You make an empty AI, free Gemma 4 writes its school books, it learns to write, and then it gets a job in a tea shop. It is a toy to learn from, not an app to use for real work.

You need: Ollama with `gemma4:e2b` (steps 1 and 3 of the guide), Python 3.10 or newer, and PyTorch. A graphics card makes it faster. Without one it still works, but slower.

Install PyTorch with the line for your system from https://pytorch.org/get-started/locally (often `pip install torch`). Then, in this folder:

| Line | What happens |
|---|---|
| `python 1_write_stories.py` | Gemma writes about 1,200 stories. The slowest step: about 18 minutes in my test. Add `300` for a quick try |
| `python 2_train.py` | The empty brain goes to school. Under four minutes on my graphics card |
| `python 3_shop_lessons.py` | Gemma writes ways to ask a price. Change the prices to your own shop in this file |
| `python 4_fine_tune.py` | The exam, the training for the job, and the exam again. Then it is asked for a story |
| `python 5_ask.py` | Ask it yourself. Try: how much is a house? |
| `python 6_show_the_paper.py` | The fix: Gemma answers with the price list inside the question |

Your numbers will not be the same as mine, because Gemma writes new stories every time and I trained each brain only once.

My result in the video: 0 of 96 exam questions right before, 94 of 96 after 29 seconds. Then 24 questions about things the shop does not sell, and 24 useless answers. Gemma with the list: 18 questions about things not on it, and no invented price.

These files are a tidy version of the ones I used, with the same brain and the same settings.
