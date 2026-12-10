"""Week 10 · Part 2: the reasoning tax (the chapter's Exercise 1).

The chapter's comparison: a fast model that answers straight away
(qwen2.5-coder) against a thinking model (qwen3:4b), on an easy question and a
hard one. The snail's answer is 8. Run from this folder:  uv run tax.py
"""
import time
import ollama
from genai import get_host

client = ollama.Client(host=get_host())

models = [("qwen2.5-coder:latest", "Fast model", False),
          ("qwen3:4b", "Thinking model", True)]
questions = {
    "Easy": "What is the capital of Japan? Answer in one word.",
    "Hard": ("A snail is at the bottom of a 10-metre well. Each day it "
             "climbs 3 metres; each night it slides back 2 metres. "
             "How many days does it take to reach the top? "
             "End with just the number."),
}

def timed(model, think, question):
    extra = {"think": True} if think else {}
    start = time.perf_counter()
    resp = client.chat(model=model, messages=[{"role": "user", "content": question}],
                       options={"num_predict": 4000}, **extra)
    seconds = time.perf_counter() - start
    hidden = len((resp["message"].get("thinking") or "").split())
    lines = (resp["message"]["content"] or "").strip().splitlines()
    return seconds, resp["eval_count"], hidden, (lines or ["(no answer)"])[-1]

print("Each question goes to a fast model and to a thinking model.")
print("Loading each model first, so the timings don't include loading it...")
results = {}
for model, name, think in models:
    client.chat(model=model, messages=[{"role": "user", "content": "Hi"}],
                options={"num_predict": 1})                 # warm up
    for label, q in questions.items():
        results[label, model] = timed(model, think, q)

for label, q in questions.items():
    print(f"\n── {label} question: {q}")
    for model, name, think in models:
        seconds, tokens, hidden, answer = results[label, model]
        note = f", {hidden} words of it hidden reasoning" if think else ""
        print(f"   {name} ({model}): {seconds:5.1f} seconds, "
              f"wrote {tokens} tokens{note}.")
        print(f"      Its answer: {answer[:70]}")
    fast = results[label, models[0][0]][0]
    slow = results[label, models[1][0]][0]
    print(f"   The thinking model took {slow / fast:.0f} times as long.")
