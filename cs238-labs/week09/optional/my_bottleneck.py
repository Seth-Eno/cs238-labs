"""Week 9 · Optional: find the bottleneck in your own prompt (Exercise 3).

Time a prompt from your project, split the wait into reading and writing, apply
the matching fix in `fixed`, and compare. Run from the week09 folder:
    uv run optional/my_bottleneck.py
"""
from genai import set_host, time_call

set_host("http://localhost:11434")   # this week runs on your own computer

original = "Write a detailed, multi-paragraph explanation of how bread rises."   # ← yours
fixed = "In one sentence, how does bread rise?"                                 # ← your fix

print("Timing the two halves of each answer: reading the prompt, then")
print("writing the reply (1000 ms = 1 second).")
for label, prompt in [("Your original prompt", original), ("Your fixed prompt", fixed)]:
    m = time_call(prompt)
    print(f"\n── {label}: {prompt}")
    print(f"   Reading:  {m['prompt_ms']:.0f} ms")
    print(f"   Writing:  {m['total_ms'] - m['prompt_ms']:.0f} ms ({m['gen_tokens']} tokens)")
