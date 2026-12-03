"""Week 9 · Task 5: batch your own questions (the chapter's Exercise 4).

Put a paragraph of your own in `ctx` and five questions about it in `qs`.
Run from this folder:  uv run my_batching.py
"""
import time
from genai import set_host, time_chat

set_host("http://localhost:11434")   # this week runs on your own computer

ctx = ("CS238 meets Tuesdays and Thursdays from 1:00 to 1:50 pm in KRH 327. "   # ← yours
       "Quizzes are on Tuesday mornings on D2L and cover the previous week. "
       "Labs are submitted on D2L, and project milestones are due Sunday "
       "at 11:59 pm.")
qs = [                                                                           # ← yours
    "When does the class meet?",
    "Where does it meet?",
    "When are quizzes?",
    "Where are labs submitted?",
    "When are milestones due?",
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
