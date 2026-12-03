"""Week 9 · Part 1: the two halves of every call (the chapter's Exercise 1).

Every call reads your whole prompt, then writes the answer one token at a time.
Run from this folder (twice; keep the second run):  uv run two_halves.py
"""
from genai import set_host, time_call

set_host("http://localhost:11434")   # this week runs on your own computer

print("Every answer has two halves: the model READS your prompt, then WRITES")
print("its reply one token at a time. Timing each half for two prompts")
print("(1000 ms = 1 second):")
for prompt in ["What is 2+2?",
               "Write a short story about a robot learning to paint."]:
    m = time_call(prompt)             # llama3.2 by default
    gen_ms = m["total_ms"] - m["prompt_ms"]
    print(f"\n── Prompt: {prompt}")
    print(f"   Reading:  {m['prompt_tokens']} tokens in {m['prompt_ms']:.0f} ms")
    print(f"   Writing:  {m['gen_tokens']} tokens in {gen_ms:.0f} ms "
          f"({m['tokens_per_sec']} tokens per second)")
