"""Week 9 · Part 4: why conversations slow down (the chapter's Exercise 5).

Chat apps resend the whole conversation every turn. Ollama's KV cache keeps the
work from last turn, so it only reads what's new. The "cold" replay reloads the
model before each turn, so it takes a minute or two.
Run from this folder:  uv run conversation.py
"""
from pathlib import Path
from genai import set_host, time_chat
from genai.viz import plot_conversation_cache

set_host("http://localhost:11434")   # this week runs on your own computer
HERE = Path(__file__).parent

questions = [
    "What's a token in a language model?",
    "How do embeddings relate to tokens?",
    "What is retrieval-augmented generation?",
    "How does an AI agent use tools?",
    "Why do language models hallucinate?",
    "Summarize everything we've covered so far.",
]

print("A six-question chat. Every turn, the app resends the WHOLE conversation")
print("so far. How much it sent, and how long the model took to read it")
print("(1000 ms = 1 second):\n")

# The live conversation: resend the whole transcript every turn
chat = [{"role": "system", "content": "Answer in one short paragraph."}]
warm, snapshots = [], []
for q in questions:
    chat.append({"role": "user", "content": q})
    snapshots.append(list(chat))
    reply, m = time_chat(chat)
    chat.append({"role": "assistant", "content": reply})
    warm.append(m)
    print(f"   Turn {len(warm)}: sent {m['prompt_tokens']:4} tokens, "
          f"read in {m['prompt_ms']:5.0f} ms")

print("\nNow replaying each turn to a freshly loaded model that remembers")
print("nothing, to compare. This takes a minute...")
# The counterfactual: replay each transcript to a model with no cache
cold = [time_chat(s, fresh=True)[1] for s in snapshots]
print("\nReading time for each turn (1000 ms = 1 second):")
print("                      Ongoing chat   Fresh model")
for i, (w, c) in enumerate(zip(warm, cold), start=1):
    print(f"   Turn {i} ({w['prompt_tokens']:4} tokens): "
          f"{w['prompt_ms']:6.0f} ms     {c['prompt_ms']:6.0f} ms")
print("\nA chart is opening (also saved as conversation.png).")
print("  Left:  how many tokens the app sent each turn.")
print("  Right: reading time each turn, for the ongoing chat versus the")
print("         fresh model.")
print("Close the chart window to finish.")
plot_conversation_cache(warm, cold, save_path=HERE / "conversation.png")
