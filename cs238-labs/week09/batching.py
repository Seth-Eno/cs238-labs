"""Week 9 · Part 5: batching questions about one document.

Resend the document with each question, or send it once with all of them?
Run from this folder:  uv run batching.py
"""
import time
from genai import set_host, time_chat

set_host("http://localhost:11434")   # this week runs on your own computer

ctx = ("GPT-3 was released by OpenAI in 2020. It has 175 "
       "billion parameters and was trained on ~300 billion "
       "tokens of text.")
qs = ["Who released it?", "How many parameters?",
      "What was it trained on?"]

print(f"The same {len(qs)} questions about one paragraph, asked two ways.\n")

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
