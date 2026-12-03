"""Week 9 · Part 2: three models, one question.

Run from this folder (twice; keep the second run):  uv run compare.py
"""
from pathlib import Path
from genai import set_host, compare_models
from genai.viz import plot_throughput

set_host("http://localhost:11434")   # this week runs on your own computer
HERE = Path(__file__).parent

prompt = "Explain recursion in one sentence."
models = ["llama3.2:1b", "llama3.2:latest", "qwen3:4b"]
print(f"Asking three models the same thing: {prompt}")
print("Fastest writer first. 'Tokens per second' is how fast it writes.\n")
results = compare_models(prompt, models)
for r in results:
    print(f"── {r['model']}")
    print(f"   Speed:       {r['tokens_per_sec']:.1f} tokens per second")
    print(f"   Reply size:  {r['gen_tokens']} tokens")
    print(f"   Total time:  {r['total_ms'] / 1000:.1f} seconds")
print("\nA chart is opening (also saved as throughput.png): writing speed on")
print("the left, and total time to answer on the right.")
print("Close the chart window to finish.")
plot_throughput(results, save_path=HERE / "throughput.png")
