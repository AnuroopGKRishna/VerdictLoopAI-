"""Ask free Gemma 4 on your own system, through Ollama. Ollama must be open."""
import json
import urllib.request

MODEL = "gemma4:e2b"
ADDRESS = "http://127.0.0.1:11434/api/"


def _send(what, body):
    request = urllib.request.Request(ADDRESS + what, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        return json.load(reply)


def ask(question, max_tokens=1400, surprise=1.0):
    body = {"model": MODEL, "messages": [{"role": "user", "content": question}], "stream": False, "think": False,
            "options": {"temperature": surprise, "num_predict": max_tokens, "num_ctx": 4096}}
    return _send("chat", body)["message"]["content"].strip()


def rest():
    """Take Gemma out of the memory, so the small brain has room to train."""
    _send("generate", {"model": MODEL, "keep_alive": 0})
