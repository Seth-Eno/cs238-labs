# Week 9 Lab: Where Did the Time Go?

**CS238 · Instructor: Chiké Abuah**
**Lab Duration:** ~50 minutes
**Reading:** Chapter 10 (Efficiency) of *Illustrating Generative AI*

---

## Learning Objectives

By the end of this lab, you will be able to:
- Split a model call's wait into *reading the prompt* and *writing the answer*, and measure each
- Compare models on tokens per second, and explain why a thinking model's wait towers over the rest
- Show how a longer prompt delays the first word of the answer
- Explain why chatbots slow down as a conversation grows, and how the KV cache keeps them fast
- Decide when batching questions about a shared document pays off

---

## Before You Start

- Completed the earlier labs
- Read Chapter 10

Get this week's lab and go into its folder. From your `cs238` folder:

```bash
cd cs238-labs
```
```bash
git pull
```
```bash
cd week09
```

### This Week Runs on Your Own Computer (before lab, ~15 minutes, mostly downloads)

Every other lab uses the shared class server, but timing experiments need a machine to yourself. On a shared server, other students' requests slow your measurements down, and Part 4's "cold" replay unloads the model, which would knock it out from under everyone else. So this week every script talks to the Ollama on *your* computer; each one sets that up on its first line, `set_host("http://localhost:11434")`.

1. Install [Ollama](https://ollama.com) if you haven't already, and open the app.
2. Download the three small models this lab compares (about 6 GB in all). Run these in a terminal that points `ollama` at your own computer; otherwise the download goes to the class server. On macOS or Linux, first run:
   ```bash
   export OLLAMA_HOST=http://localhost:11434
   ```
   On Windows (PowerShell): `$env:OLLAMA_HOST = "http://localhost:11434"`. Then:
   ```bash
   ollama pull llama3.2
   ```
   ```bash
   ollama pull llama3.2:1b
   ```
   ```bash
   ollama pull qwen3:4b
   ```
3. Check that everything is ready:
   ```bash
   uv run check_local.py
   ```
   It should say it's talking to `http://localhost:11434` and list all three models as `ready`.

Run every script below from inside this folder with `uv run`. Close chart windows to let a script continue.

Timing numbers depend on your computer, on what else is running, and on whether a model is already loaded. Close other heavy apps, and **run each script twice**, keeping the second run: the first call to a model also pays to load it into memory.

---

## Part 1: The Two Halves of Every Call (8 minutes)

Every call has two halves: the model *reads* your whole prompt, then *writes* the answer one token at a time. `time_call` makes one request and hands back the timing Ollama reports. `two_halves.py` times a question with a one-word answer ("What is 2+2?") and one with a long answer (a short story).

```bash
uv run two_halves.py
```

**Task 1 (the chapter's Exercise 1):** Which half dominated the wait for each prompt? Convince yourself that the length of the *answer*, not the length of the question, is mostly what you're waiting on.

---

## Part 2: Three Models, One Question (8 minutes)

`compare.py` asks `llama3.2:1b`, `llama3.2`, and `qwen3:4b` to "Explain recursion in one sentence", prints each one's speed and output length, and charts where the time went.

```bash
uv run compare.py
```

**Task 2:** Which model generates the most tokens per second? Which one takes longest *overall*, and why? (Look at how many tokens each wrote for a one-sentence answer. `qwen3` thinks by default.)

---

## Part 3: A Longer Prompt, a Longer Pause (7 minutes)

Every token in the prompt has to be read before the first word of the answer appears. `context_cost.py` grows a prompt from about 100 to about 4,000 tokens and times how long the model spends reading each one. Each prompt starts with its own label, so the model can't reuse work from a shorter one (Part 4 shows why that matters).

```bash
uv run context_cost.py
```

**Task 3:** Roughly how much longer did the model spend reading the longest prompt than the shortest? What's the "first principle of context engineering" the chapter draws from this?

---

## Part 4: Why Conversations Slow Down (13 minutes)

A model has no memory between calls. Chat apps fake it by resending the *whole* conversation with every new question. The server running the model (Ollama) can keep the work it did last turn, the *KV cache*, so it only has to read what's new. This is the chapter's Exercise 5.

`conversation.py` holds a six-question conversation, timing how long the model spends reading each turn. Then it replays every turn's transcript to a freshly reloaded model with nothing cached, and prints and charts the two side by side. The cold replay takes a minute or two.

```bash
uv run conversation.py
```

**Task 4:** How many tokens did turn six send, compared with turn one? How did the reading time of the live (warm) conversation compare with the cold replay as the transcript grew? In your own words, what is the cache remembering?

---

## Part 5: Batching Questions (7 minutes)

When you have several questions about one document, you can resend the document with each question or send it once with all the questions. This is the chapter's Exercise 4. `batching.py` times both ways on three questions about GPT-3, then prints both sets of answers.

```bash
uv run batching.py
```

**Task 5:** Open `my_batching.py`. Replace `ctx` with a paragraph of your own (a few sentences from your syllabus, a news article, your project idea) and write five questions about it.

```bash
uv run my_batching.py
```

How many fewer tokens did batching send? Did it actually save time? (It might not: compare how many tokens each way *wrote*, and remember from Part 4 that the server may already have the paragraph cached.) Compare the two sets of answers: did any get worse?

---

## Part 6: Lab Questions (5 minutes)

Open `lab9_results.txt` in this folder, fill in your names and the date, and answer the questions in it **without using GenAI**:

1. **The two halves (Tasks 1 and 3):** Using your numbers, which is usually the bottleneck, reading or writing? When does reading start to matter?
2. **Models (Task 2):** Which model would you pick for a snappy chat feature, and which would you avoid? Justify it with your measurements.
3. **Conversations (Task 4):** Explain in two or three sentences why a long chat gets slower, what the KV cache saves, and what it *can't* save (hint: the tokens being written haven't been cached yet).
4. **Batching (Task 5):** Report your savings, or losses: tokens sent, tokens written, and seconds. When would you batch in a real application, and what could go wrong as the batch grows? (The chapter's answer: a failed batched call loses *all* the answers at once.)

*There's no right or wrong answer here, I just want to see some thought go into the response. Base your answers on what you actually saw in this lab, and feel free to ask me any questions.*

---

## Submission

Upload `lab9_results.txt` to the **Week 9 Lab** assignment on D2L/Brightspace. If you worked with a partner, both partners should upload a copy.

---

## Optional (if you finish early, or at home)

The files for these are in the `optional/` folder. Run them from this `week09` folder.

- **Trim the transcript.** `optional/my_trimmed_conversation.py` holds the same six-turn chat, then asks a seventh question twice: once with the full history, and once with the four oldest turns replaced by a two-sentence summary. Write your own summary and seventh question on the marked lines. What, if anything, did the model lose by reading your summary instead of the history? Which version took longer to read, and why might the *shorter* transcript be the slower one? (Think about the cache from Part 4.)
  ```bash
  uv run optional/my_trimmed_conversation.py
  ```
- **Feel the quantization trade-off (Exercise 2).** Pull three precisions of the same small model (about 0.8, 1.3, and 2.5 GB), in a terminal pointed at your own computer: `ollama pull llama3.2:1b-instruct-q4_K_M`, `ollama pull llama3.2:1b-instruct-q8_0`, and `ollama pull llama3.2:1b-instruct-fp16`. `optional/quantization.py` compares their size, speed, and answers. Can you tell which answer came from the most precise model?
  ```bash
  uv run optional/quantization.py
  ```
- **Find the bottleneck in your own prompt (Exercise 3).** In `optional/my_bottleneck.py`, put a slow prompt from your project in `original` and your fix in `fixed` (cap the output if the writing is slow, trim the prompt if the reading is slow). Did the number move?
  ```bash
  uv run optional/my_bottleneck.py
  ```
