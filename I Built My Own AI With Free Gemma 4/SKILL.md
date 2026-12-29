---
name: my-own-ai-with-gemma
description: Set up free Gemma 4 with Ollama and Claude Code on the user's own Windows, Mac or Linux system, or help them train a very small AI of their own and see why it makes things up. Use when the user wants a free local AI, wants to understand training and fine-tuning by doing it, or gets stuck in that setup.
---

# Your own AI with free Gemma 4

Explain each step in simple words before doing it. Ask before every download or install, and say its size. Never ask for a password or a real API key: this needs none.

Ask first which one the user wants: **A**, the free AI with Claude Code, or **B**, the small brain from the video.

## Tell the user first

- In A, Gemma does the thinking. Claude is not used. Claude Code officially asks for a paid plan or a Console account, and Anthropic does not support other models in it. It worked without an account when the author tested it on Windows in December 2026. It may change.
- The author did not test the Mac and Linux steps. They come from the official pages.

## A. The free AI

1. Check the system: about 10 GB of free space, and Windows 10 22H2, macOS 14, Ubuntu 20.04, Debian 10, or newer.
2. `ollama --version`. If it is missing: the app from ollama.com, or on Linux `curl -fsSL https://ollama.com/install.sh | sh`.
3. `ollama pull gemma4:e2b` (4.6 GB).
4. Make a file named `Modelfile` with two lines, `FROM gemma4:e2b` and `PARAMETER num_ctx 65536`. In its folder: `ollama create gemma4-64k -f Modelfile`. Without this step it forgets the start of the work.
5. `claude --version`. If it is missing: PowerShell `irm https://claude.ai/install.ps1 | iex`, or on Mac and Linux `curl -fsSL https://claude.ai/install.sh | bash`. Then open a new terminal.
6. The user makes an empty folder, goes into it, and runs `ollama launch claude --model gemma4-64k`. The user answers the "trust this folder" question. Do not answer it for them.
7. Ask for one small change in a test file, open the file, and see that it changed.

If it fails: "connection refused" means Ollama is not open. A login screen means `claude` was started alone: use the line of step 6. If it forgets, the plain `gemma4:e2b` was started.

## B. The small brain

The files are in the folder `small-ai`. Read its README first.

1. Check Python 3.10 or newer, Ollama with `gemma4:e2b`, and PyTorch. PyTorch can be a download of several GB: say so and ask.
2. Run the files 1 to 6 in order. Before each one, say in one sentence what it teaches. For a quick try, use `1_write_stories.py 300`.
3. After file 4, let the user ask for a story, and point out what it forgot.
4. After file 5, let the user ask about something the shop does not sell. Explain: it learned to answer, it never learned to say "I don't know".
5. After file 6, compare: facts that change belong in the question, not in the training.

## Tell the user at the end

- Say the real numbers of this run, not the numbers of the video.
- The small brain is for learning. Do not use it for real customers.
- With A, save the work before each request and check the result: in the author's tests one of four apps did not work, and a small change worked one time in three.
