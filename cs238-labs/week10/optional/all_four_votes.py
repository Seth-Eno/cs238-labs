"""Week 10 · Optional: all four problems.

Run the chapter's vote on the other three problems too. Which ones does voting
fix, and which is it helpless on? Run from the week10 folder:
    uv run optional/all_four_votes.py
"""
from genai.thinking import show_self_consistency

print("Self-consistency on three more problems. For each, the model tries 5")
print("times and the most common answer wins the VOTE. In the tally, '7x3'")
print("means the answer 7 came up 3 times.")
for label in ["Well", "Trains", "Ages"]:
    print(f"\n═══ {label}\n")
    show_self_consistency(label, model="qwen2.5-coder:latest")
