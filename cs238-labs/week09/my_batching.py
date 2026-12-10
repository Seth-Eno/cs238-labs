"""Week 9 · Task 5: batch your own questions (the chapter's Exercise 4).

Put a paragraph of your own in `ctx` and five questions about it in `qs`.
Run from this folder:  uv run my_batching.py
"""
import time
from genai import set_host, time_chat

set_host("http://localhost:11434")   # this week runs on your own computer

ctx = ("A student majoring in computer science must complete 60 quarter hours in the major, "
        "the required cognates, the general studies program, and all baccalaureate degree requirements"
        "outlined in this bulletin. Senior students are required to take the Major Field Test (MFT).")
qs = [                                                                           # ← yours
    "how many quarter hours must students complete?",
    "what categories of classes must students complete?",
    "What do seniors have to complete?",
    "What major is this bulletin for?",
    "What level of education is this bulletin for?",
]

print(f"Your {len(qs)} questions about your paragraph, asked two ways.\n")

# One at a time: the paragraph is resent with every question
start, sent, wrote, answers = time.time(), 0, 0, []
for q in qs:
    reply, m = time_chat([{"role": "user", "content":
                           ctx + "\nAnswer in one short sentence:\n" + q}])
    sent, wrote = sent + m["prompt_tokens"], wrote + m["gen_tokens"]
    answers.append(reply.strip())
print(f"   One question per call:   {time.time() - start:5.1f} seconds, "
      f"{sent:4} tokens sent, {wrote:4} tokens written")

# Batched: the paragraph is sent once, with every question
start = time.time()
batched, m = time_chat([{"role": "user", "content":
                         ctx + "\nAnswer each question in one short sentence, "
                         "on its own line:\n" + "\n".join(qs)}])
print(f"   All questions together:  {time.time() - start:5.1f} seconds, "
      f"{m['prompt_tokens']:4} tokens sent, {m['gen_tokens']:4} tokens written")

print("\nThe answers, one question per call:")
for q, a in zip(qs, answers):
    print(f"   {q}  →  {a}")
print("\nThe answers from the batched call:")
print(batched.strip())
