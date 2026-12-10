"""Week 10 · Part 4: program-aided language models.

The same question two ways: reasoning in prose, then as a Python program that a
real interpreter runs. A town of 1,200 grows 8% a year; the population after
10 years is 2,591. Run from this folder:  uv run pal.py
"""
from genai import show_pal_prose, show_pal

print("═══ 1. IN PROSE: the model works the problem out in words. The GRADE")
print("line checks its final number against the right answer.\n")
show_pal_prose("Compound")   # reasoning in prose

print("\n═══ 2. AS A PROGRAM: the same model writes a short Python program")
print("instead, and Python runs it. The PYTHON line shows the number the")
print("program computed, and whether it's correct.\n")
show_pal("Compound")         # the same question, as a program
