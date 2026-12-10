"""Week 10 · Part 3: thinking wider, not deeper.

The chapter's demo: five tries at the Handshakes problem with a fast
non-thinking model, then a majority vote. Run from this folder:  uv run vote.py
"""
from genai.thinking import show_self_consistency

print("Self-consistency: the model solves the same word problem 5 separate")
print("times ('try 1' to 'try 5'), then the most common answer wins the VOTE.")
print("In the tally, '7x3' means the answer 7 came up 3 times.\n")
show_self_consistency("Handshakes", model="qwen2.5-coder:latest")
