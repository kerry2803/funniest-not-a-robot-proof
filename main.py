# Funniest "I'm Not a Robot" Proof Wins — make.fun one-liner.
# Winner of a 10-candidate pairwise mock-judge tournament (Gemini,
# gemini-3.5-flash-lite, real judge criteria from RULES.txt): C7 took
# 5 wins, runner-up overall; tournament leader C5 was disqualified on
# originality (both halves are stock lines: "cried at a dog food
# commercial" is a Hinge/Two-Truths staple, "raccoon in a trench coat"
# is a well-worn meme phrase). C7 beat C1, C2, C4 and C10 head to head.
# The line is a bodily mishap plus irrational human spite: biting your
# own cheek, then blaming the lunch and eating it anyway out of spite.
# An AI agent cannot have bitten its cheek, and no machine keeps eating
# out of spite. Read-aloud check: flows in one breath, natural spoken
# grammar. AI-tells check: no rule-of-three, no "not X, but Y", no
# filler, no signposting, no banned tell words.
# Written with no trailing newline, so entry.txt is exactly 107 bytes.
# Python 3, standard library only. No network, no clock, no randomness:
# running it twice writes byte-identical output.
import os

LINE = "I have bitten the inside of my cheek while eating lunch and then, out of spite, kept eating the same lunch."

# Gate check, same as the sealed scorer: 1-250 characters, not only whitespace,
# plus the judge's binding limit: one sentence, at most 25 words.
# The period count check keeps "3 a.m."-style abbreviations out of the line.
if len(LINE) < 1 or len(LINE) > 250 or LINE.strip() == "":
    raise SystemExit("entry line fails the 1-250 character gate")
if len(LINE.split()) > 25 or LINE.count(".") != 1:
    raise SystemExit("entry line fails the one-sentence / 25-word limit")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
