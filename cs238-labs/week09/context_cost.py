"""Week 9 · Part 3: a longer prompt, a longer pause.

Every prompt token has to be read before the first word of the answer appears.
Run from this folder:  uv run context_cost.py
"""
import random
from pathlib import Path
from genai import set_host, time_chat
from genai.viz import plot_context_cost

set_host("http://localhost:11434")   # this week runs on your own computer
HERE = Path(__file__).parent

filler = "The quick brown fox. " * 20
run = random.randint(1000, 9999)   # a fresh label each run, so nothing is cached
print("Sending longer and longer prompts and timing how long the model takes")
print("just to READ each one (1000 ms = 1 second):\n")
rows = []
for n in [1, 5, 10, 20, 40]:
    # each prompt starts with its own label, so the model can't reuse the
    # work it did reading a shorter one (see Part 4)
    # (the reply is capped at 20 tokens: only the reading time matters here)
    _, m = time_chat([{"role": "user", "content":
                       f"Note {run}-{n}. " + filler * n + " What comes next?"}],
                     options={"num_predict": 20})
    rows.append({"prompt_tokens": m["prompt_tokens"],
                 "prompt_ms": m["prompt_ms"]})
    print(f"   A {m['prompt_tokens']:5}-token prompt took {m['prompt_ms']:6.0f} ms to read")
print("\nA chart of these times is opening (also saved as context_cost.png).")
print("Close the chart window to finish.")
plot_context_cost(rows, save_path=HERE / "context_cost.png")
