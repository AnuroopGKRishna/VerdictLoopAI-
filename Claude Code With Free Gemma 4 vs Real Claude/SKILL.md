---
name: free-claude-code-gemma
description: Set up Claude Code to run with the free Gemma 4 model through Ollama on the user's own Windows, Mac or Linux system, step by step, and check that it works. Use when the user wants Claude Code with a local or free model, or when that setup shows a login screen, a connection error or a short memory.
---

# Claude Code with free Gemma 4, set up by your AI assistant

Explain each step in simple words before doing it. Ask before every download or install, and say its size. Never ask for a password or a real API key: this setup needs none.

## Tell the user first

- Gemma does the thinking. Claude is not used.
- Claude Code officially asks for a paid plan or a Console account, and Anthropic does not support other models in it. It worked without an account when the author tested it on Windows in December 2026. It may change.
- The Mac and Linux steps, and the install commands, come from the official guides and were not tested by the author.

## 1. Check the system

Find the operating system, its version, the memory, the graphics card and the free disk space. Needed: about 9 GB free, and Windows 10 22H2, macOS 14, Ubuntu 20.04 or Debian 10, or newer. With little memory or no graphics card, say that it may be slow or may not load, and let the user decide.

## 2. Install what is missing

Check first with `ollama --version` and `claude --version`.

| | Windows | Mac | Linux |
|---|---|---|---|
| Ollama | the app from ollama.com | the app from ollama.com | `curl -fsSL https://ollama.com/install.sh \| sh` |
| Claude Code | PowerShell: `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` | the same as Mac |

## 3. Get Gemma and give it a longer memory

1. `ollama pull gemma4:e2b` (4.6 GB)
2. Make a file named `Modelfile` with two lines: `FROM gemma4:e2b` and `PARAMETER num_ctx 65536`.
3. In its folder: `ollama create gemma4-64k -f Modelfile`

## 4. Set the three values, for this window only

- Windows Command Prompt: `set ANTHROPIC_BASE_URL=http://127.0.0.1:11434`, `set ANTHROPIC_AUTH_TOKEN=ollama`, `set ANTHROPIC_API_KEY=`
- Mac and Linux: `export ANTHROPIC_BASE_URL=http://127.0.0.1:11434`, `export ANTHROPIC_AUTH_TOKEN=ollama`, `export ANTHROPIC_API_KEY=""`

Do not write them into the system settings: a user who also pays for Claude would then stop reaching it.

## 5. Start and check

1. The user goes to a small folder of their own and runs `claude --model gemma4-64k --tools "Read,Edit,Write"`.
2. The user answers the "trust this folder" question. Do not answer it for them.
3. Ask for one tiny change in a test file, then open the file and see that it changed.
4. `ollama ps` shows the model, and how much of it runs on the graphics card.

## If it fails

- **A login screen:** the three values are missing in this window. Set them, then start again.
- **Connection refused:** Ollama is not running. Open the app, or run `ollama serve`.
- **It forgets or stops early:** the plain `gemma4:e2b` was started, not `gemma4-64k`.
- **Very slow:** close other heavy apps, and look at `ollama ps`.

## Tell the user at the end

Save the work before each request, and run your own test after it. In the author's tests this small model sometimes changed the test instead of fixing the mistake, and then said it was done.
