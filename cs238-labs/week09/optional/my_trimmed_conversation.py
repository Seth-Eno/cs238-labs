"""Week 9 · Optional: trim the transcript.

Holds a six-turn chat, then asks a seventh question twice: once with the full
history, once with the four oldest turns replaced by your own two-sentence
summary. Run from the week09 folder:  uv run optional/my_trimmed_conversation.py
"""
from genai import set_host, time_chat

set_host("http://localhost:11434")   # this week runs on your own computer

questions = [
    "What's a token in a language model?",
    "How do embeddings relate to tokens?",
    "What is retrieval-augmented generation?",
    "How does an AI agent use tools?",
    "Why do language models hallucinate?",
    "Summarize everything we've covered so far.",
]
summary = ("We discussed tokens and embeddings, then retrieval-augmented "     # ← yours
           "generation and how agents call tools.")
seventh = "Which of those ideas matters most for avoiding hallucinations?"   # ← yours

system = {"role": "system", "content": "Answer in one short paragraph."}
print("Having the six-question conversation first. This takes a minute...")
chat = [system]
for q in questions:
    chat.append({"role": "user", "content": q})
    reply, _ = time_chat(chat)
    chat.append({"role": "assistant", "content": reply})

full = chat + [{"role": "user", "content": seventh}]
trimmed = ([system, {"role": "user", "content": f"Summary so far: {summary}"}]
           + chat[9:] + [{"role": "user", "content": seventh}])
print("Asking the seventh question two ways: with the full conversation, and")
print("with a short summary in place of the early turns (1000 ms = 1 second).")
for label, transcript in [("Full history", full), ("Trimmed with your summary", trimmed)]:
    reply, m = time_chat(transcript)
    print(f"\n── {label}: sent {m['prompt_tokens']} tokens, "
          f"read in {m['prompt_ms']:.0f} ms")
    print(f"   The answer: {reply.strip()}")
