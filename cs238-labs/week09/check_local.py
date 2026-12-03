"""Week 9 · Before you start: is your own Ollama ready?

This week every script talks to the Ollama on your own computer, not the class
server. Run from this folder:  uv run check_local.py
"""
import requests
from genai import set_host

host = set_host("http://localhost:11434")
needed = ["llama3.2:latest", "llama3.2:1b", "qwen3:4b"]
try:
    have = {m["name"] for m in requests.get(f"{host}/api/tags", timeout=5).json()["models"]}
except requests.exceptions.ConnectionError:
    raise SystemExit("Can't reach Ollama on this computer. Is the Ollama app running?")

print(f"Talking to Ollama on your own computer ({host}).")
print("Checking for this week's models:\n")
missing = [name for name in needed if name not in have]
for name in needed:
    print(f"   {name:16} {'missing' if name in missing else 'ready'}")
if missing:
    print("\nDownload each missing model with:  ollama pull <name>")
else:
    print("\nAll set!")
