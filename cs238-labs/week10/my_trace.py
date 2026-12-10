"""Week 10 · Task 1: your own trick problem (the chapter's Exercise 2).

Every model has memorized the bat and ball, so write your own problem with a
tempting wrong answer and unusual numbers. Run from this folder:
    uv run my_trace.py
"""
import ollama
from genai import get_host

client = ollama.Client(host=get_host())

question = ("A notebook and a pen cost $2.30 together, and the notebook "   # ← yours
            "costs $2.00 more than the pen. How much is the pen?")
print(f"Your question: {question}\n")
print("Below is qwen3:4b's whole reasoning, then the last line of its")
print("final answer. This can take a minute.\n")
resp = client.chat(model="qwen3:4b",
                   messages=[{"role": "user", "content": question}],
                   think=True, options={"num_predict": 4000})
thinking = (resp["message"].get("thinking") or "").strip()
answer = (resp["message"]["content"] or "").strip()
print(f"── Its whole reasoning trace ({len(thinking.split())} words) ──────────────")
print(thinking)
print("\n── Its final answer ──────────────────────────────────────")
print(answer.splitlines()[-1] if answer else "(no answer)")
