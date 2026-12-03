"""Week 9 · Optional: feel the quantization trade-off (the chapter's Exercise 2).

Pull the three precisions first (see the README). Run from the week09 folder:
    uv run optional/quantization.py
"""
import requests
from genai import set_host, ask, time_call

host = set_host("http://localhost:11434")   # this week runs on your own computer

variants = [("llama3.2:1b-instruct-q4_K_M", "4-bit"),
            ("llama3.2:1b-instruct-q8_0",   "8-bit"),
            ("llama3.2:1b-instruct-fp16",   "16-bit")]
sizes = {m["name"]: m["size"] / 1e9
         for m in requests.get(f"{host}/api/tags").json()["models"]}
q = "Explain gravity in one sentence."

print("The same model stored at three precisions: fewer bits per number makes")
print(f"a smaller, faster file. Each one answers: {q}")
for v, bits in variants:
    speed = time_call(q, model=v)["tokens_per_sec"]
    answer = ask(q, model=v, max_tokens=40, options={"temperature": 0})
    print(f"\n── {bits} ({v})")
    print(f"   File size: {sizes.get(v, 0):.2f} GB")
    print(f"   Speed:     {speed:.1f} tokens per second")
    print(f"   Answer:    {answer.strip()}")
