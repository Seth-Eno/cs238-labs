"""Week 10 · Optional: the yap champion.

The Prompting chapter calls deepseek-r1 "probably the undisputed yap champion."
Here a much smaller thinking model, qwen3.5:0.8b, competes with qwen3:4b on the
same problem. Who reasons longer, and does all that reasoning reach an answer?
Run from the week10 folder:  uv run optional/yap_champion.py
"""
import ollama
from genai import get_host

client = ollama.Client(host=get_host())

question = ("A notebook and a pen cost $2.30 together, and the notebook "   # ← try yours
            "costs $2.00 more than the pen. How much is the pen?")
models = ["qwen3:4b", "qwen3.5:0.8b"]   # ← or add "deepseek-r1:latest" if your server has it

print(f"Question: {question}")
print("How long does each thinking model reason before it answers? Each one")
print("gets room for 4,000 tokens. This takes a minute or two.")
for model in models:
    resp = client.chat(model=model, think=True,
                       messages=[{"role": "user", "content": question}],
                       options={"num_predict": 4000})
    thinking = resp["message"].get("thinking") or ""
    answer = (resp["message"]["content"] or "").strip()
    print(f"\n── {model} reasoned for {len(thinking.split())} words.")
    if answer:
        print(f"   The last line of its answer: {answer.splitlines()[-1]}")
    else:
        print("   It ran out of room while still thinking, and never answered.")
        print(f"   The last thing it was thinking: ...{thinking.strip()[-150:]}")
