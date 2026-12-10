# Week 10 Lab: Thinking Models

**CS238 · Instructor: Chiké Abuah**
**Lab Duration:** ~50 minutes
**Reading:** Chapter 8 (Thinking) of *Illustrating Generative AI*

---

## Learning Objectives

By the end of this lab, you will be able to:
- Read a thinking model's hidden reasoning trace and find where it overrides its first instinct
- Measure the "reasoning tax": how much slower thinking is, on easy and hard questions
- Use self-consistency (sample several answers, take a vote) to steady a wobbly model
- Use a program-aided language model (PAL), where the model writes code and Python does the arithmetic
- Write a routing policy for when a task deserves a slow thinking model

---

## Before You Start

- Completed the earlier labs
- Read Chapter 8

This week compares `qwen3:4b`, the small thinking model the chapter uses, with the non-thinking `qwen2.5-coder`. Thinking models are slow on purpose, so some scripts take a minute.

Get this week's lab and go into its folder. From your `cs238` folder:

```bash
cd cs238-labs
```
```bash
git pull
```
```bash
cd week10
```

Run every script below from inside this folder with `uv run`.

**Working locally?** This lab uses `qwen3:4b` and `qwen2.5-coder`; the optional yap contest also uses `qwen3.5:0.8b`.

---

## Part 1: Inside the Machine's Mind (10 minutes)

A thinking model writes out a chain of reasoning before it answers. Ollama hands that trace back in the response's `thinking` field. `reasoning_trace.py` asks `qwen3:4b` the bat-and-ball problem and prints its whole trace, then its answer. The famous instinct is ten cents; the right answer is five.

```bash
uv run reasoning_trace.py
```

**Task 1 (the chapter's Exercise 2):** Every model has memorized the bat and ball, so invent your own problem with a tempting wrong answer and *unusual numbers*. Open `my_trace.py` and put it on the marked line (the example is a notebook and a pen).

```bash
uv run my_trace.py
```

Find the moment in the trace where the model catches its first instinct, or fails to. Look for words like "Wait" or "let me check".

---

## Part 2: The Reasoning Tax (10 minutes)

Thinking isn't free: the model writes its whole hidden chain before the first visible word. `tax.py` is the chapter's comparison: it times the fast `qwen2.5-coder`, which answers straight away, against the thinking `qwen3:4b`, on an easy question (the capital of Japan) and a hard one (a snail climbing out of a well). It also counts how many tokens each one wrote, and how much of that was hidden reasoning. (Why not just switch `qwen3:4b`'s thinking off? This version of it can't stop: with thinking "off" it simply reasons out loud in its answer instead.) The snail's answer is **8**: on day 8 it climbs out before it can slide back.

```bash
uv run tax.py
```

**Task 2 (the chapter's Exercise 1):** How many times slower was the thinking model on each question? How many words of hidden reasoning did it spend on "Tokyo"? Did thinking change the answer on the easy one? On the hard one?

---

## Part 3: Thinking Wider, Not Deeper (10 minutes)

The other way to spend compute: let an ordinary model answer several times and take a vote, like asking the studio audience on *Who Wants to Be a Millionaire*. Wrong answers tend to scatter while right ones pile up. `vote.py` is the chapter's demo: five tries at a handshake puzzle with the fast, non-thinking `qwen2.5-coder`, then the vote.

```bash
uv run vote.py
```

**Task 3 (the chapter's Exercise 4):** `my_vote.py` samples nine answers to one problem and takes the majority. Put a problem of your own with a tempting wrong answer on the marked line (the example's answer is 10).

```bash
uv run my_vote.py
```

How often was a *single* run right, compared with the majority vote? Did the same wrong answer ever win outright? Why can't voting fix a confident, consistent mistake?

---

## Part 4: Program-Aided Language Models (10 minutes)

Instead of doing the arithmetic in its head, the model writes a short Python program, and a real interpreter computes the answer. `pal.py` asks the same question both ways: a town of 1,200 grows 8% a year; what's the population after 10 years? (Answer: **2,591**.)

```bash
uv run pal.py
```

**Task 4 (the chapter's Exercise 6):** `my_pal.py` solves one word problem in prose and then as a program. Put a bookkeeping problem of your own on the marked line (a reading log across a month, a balance growing over years). The example's answer is $4,758.

```bash
uv run my_pal.py
```

Did the program rescue an answer the prose fumbled? Then try to find a problem where even the program comes back confidently *wrong*, because the model misread the question and faithfully coded the wrong thing. (The chapter's snail is a good place to start.)

---

## Part 5: Lab Questions (8 minutes)

Open `lab10_results.txt` in this folder, fill in your names and the date, and answer the questions in it **without using GenAI**:

1. **The trace (Task 1):** What was your trick problem? Quote (or paraphrase) the moment in the trace where the model caught its first instinct, or say where it went wrong.
2. **Depth, breadth, or code (Tasks 3 and 4):** For each of the three tools (a thinking model, a majority vote, a program), give one kind of problem it rescues and one it can't.
3. **Write the policy you'd ship (the chapter's Exercise 5).** Using your timings from Task 2, write a two-sentence routing policy for a homework-helper app: which questions get the slow thinking model, which get the fast one, and what evidence from *your own measurements* backs each clause.
4. **Your own System 1 (Exercise 3):** Describe a question that once fooled you, where the instant answer felt right and was wrong. Which of this week's tools is closest to the "slow second look" that would have caught it?

*There's no right or wrong answer here, I just want to see some thought go into the response. Base your answers on what you actually saw in this lab, and feel free to ask me any questions.*

---

## Submission

Upload `lab10_results.txt` to the **Week 10 Lab** assignment on D2L/Brightspace. If you worked with a partner, both partners should upload a copy.

That's the last lab of the quarter. Thanks for thinking hard with me all quarter! 🧠

---

## Optional (if you finish early, or at home)

The files for these are in the `optional/` folder. Run them from this `week10` folder.

- **The yap champion.** The Prompting chapter calls `deepseek-r1` "probably the undisputed *yap* champion." `optional/yap_champion.py` holds a contest between `qwen3:4b` and the much smaller thinking model `qwen3.5:0.8b`: who reasons longer on the same problem, and does all that reasoning ever reach an answer?
  ```bash
  uv run optional/yap_champion.py
  ```
- **All four problems.** `optional/all_four_votes.py` runs the chapter's vote on the other three problems: Well, Trains, and Ages. Which ones does voting fix, and which is it helpless on?
  ```bash
  uv run optional/all_four_votes.py
  ```
