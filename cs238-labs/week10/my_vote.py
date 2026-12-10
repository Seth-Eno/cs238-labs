"""Week 10 · Task 3: hold an election (the chapter's Exercise 4).

Nine sampled answers to one problem, then the majority vote. Replace the
question with your own problem with a tempting wrong answer (the example's
answer is 10). Run from this folder:  uv run my_vote.py
"""
from collections import Counter
from genai.thinking import self_consistent

question = ("At a meeting each person shakes every other person's hand "   # ← yours
            "exactly once, for 45 handshakes in total. How many people "
            "were at the meeting?")

print(f"Your question: {question}\n")
print("The model solves it 9 separate times, then the most common answer wins.\n")
winner, votes = self_consistent(question, model="qwen2.5-coder:latest", n=9)
for number, answer in enumerate(votes, start=1):
    print(f"   Try {number}: {answer}")
print("\nThe tally:")
for answer, count in Counter(votes).most_common():
    print(f"   {answer}: {count} of {len(votes)} tries")
print(f"\nThe winning answer: {winner}")
