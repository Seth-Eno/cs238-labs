"""Week 10 · Task 1: your own trick problem (the chapter's Exercise 2).

Every model has memorized the bat and ball, so write your own problem with a
tempting wrong answer and unusual numbers. Run from this folder:
    uv run my_trace.py
"""
import ollama
from genai import get_host

client = ollama.Client(host=get_host())

question = ("Riddle me this: if I had any number of elves in santa's workshop and I pulled out a random elf, noted whether its meeting quota or not, put it back, and pulled a random elf again, what proportion of elves would slide under my radar? I do this a number of times equal to the number of elves in the workshop.")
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
