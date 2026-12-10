"""Week 10 · Task 4: your own bookkeeping problem (the chapter's Exercise 6).

Replace the question with a problem of your own (a reading log across a month,
a balance growing over years). The example's answer is $4,758.
Run from this folder:  uv run my_pal.py
"""
from genai import ask
from genai.pal import pal_solve

question = ("I save $15 in week one and $3 more each week after that. "   # ← yours
            "How much have I saved in total after 52 weeks?")

print(f"Your question: {question}")

print("\n═══ 1. IN PROSE: the model works it out in words.\n")
print(ask(question + " Show your steps, then give the final number.",
          model="qwen2.5-coder:latest", max_tokens=300).strip())

print("\n═══ 2. AS A PROGRAM: the model writes Python, and Python runs it.\n")
code, value = pal_solve(question)
print("The model's program:\n")
print(code)
if value is None:
    print("\nThe program didn't produce an answer (it crashed or was rejected).")
else:
    print(f"\nThe number the program computed: {value:g}")
