"""Week 10 · Part 1: inside the machine's mind.

A thinking model writes a chain of reasoning before it answers; Ollama hands
that trace back in the response's `thinking` field. The famous instinct here is
ten cents; the right answer is five. Run from this folder:  uv run reasoning_trace.py
"""
import ollama
from genai import get_host

client = ollama.Client(host=get_host())   # the same server genai uses

question = ("A bat and a ball cost $1.10 in total. "
            "The bat costs $1.00 more than the ball. "
            "How much does the ball cost?")
print(f"Question: {question}\n")
print("qwen3:4b is a thinking model: before it answers, it writes out its")
print("reasoning (the 'reasoning trace'). Below is all of that reasoning,")
print("then the last line of its final answer. This can take a minute.\n")
resp = client.chat(model="qwen3:4b",
                   messages=[{"role": "user", "content": question}],
                   think=True, options={"num_predict": 4000})
thinking = (resp["message"].get("thinking") or "").strip()
answer = (resp["message"]["content"] or "").strip()
print(f"── Its whole reasoning trace ({len(thinking.split())} words) ──────────────")
print(thinking)
print("\n── Its final answer ──────────────────────────────────────")
print(answer.splitlines()[-1] if answer else "(no answer)")
