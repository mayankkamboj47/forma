# Forma

Take any two problems in philosophy. What do they have in common, and can they be collapsed into one?

This is a first test with 49 problems, starting from four questions about consciousness.

## How the problems were found

No topics were chosen. The walk started from four questions:

1. Is x conscious?
2. Does x feel pain?
3. Is x aware that it is in pain?
4. What is it like to be a bat?

Every problem was then opened in the order it was found, with the same four moves:

- **under**: what does the question take for granted?
- **nudge**: change one thing in it
- **turn**: suppose an answer, or run it backwards; what is puzzling now?
- **stake**: what hangs on the answer?

A move leads to a new problem or lands on one already found. The walk stopped at 49 problems, in the middle of opening number 17, so 32 have been found but not opened.

## What counts as a collapse

Problems are merged on why they are hard, not on what they are about. The single problem has to pass three tests:

- both originals can be recovered from it
- it says less than the two side by side
- progress on it is progress on both

"These two are the same problem" is itself a philosophical claim, so every collapse has a **price**: what has to be granted, or what gets lost.

## Where they part

Two problems can look the same all the way up to one spot, and the spot is the interesting part.

"What is 2?" and "What is consciousness?" both ask what some human abstraction is. For a long way the same answers do for both: we needed the word, we could have drawn the line elsewhere, there may be nothing more to it. Then you reach pain. "It only counts as hurting because of how we use the word" is a fine thing to say about counting and a terrible thing to say to someone who is hurting.

So every collapse also records where it breaks. The way to find the spot is to take an answer that works for one problem, carry it to the other, and see where it first fails.

## Files

| File | What it is |
|---|---|
| [problems.md](problems.md) | the 49 problems, what each assumes, why it's hard, how it was found |
| [pairs.md](pairs.md) | every collapse, where the two part, its price, and some collapses that fail |
| [breaks.md](breaks.md) | the kinds of break that kept coming back |
| [clusters.md](clusters.md) | groups computed from the links, and collapses that keep coming back |
| `problems.jsonl`, `walk.jsonl`, `pairs.txt`, `breaks.txt`, `failures.txt`, `blank_sample.txt` | the data; edit these |
| `build.py` | checks the data and writes the pages (`pip install networkx`) |

## What this can't show yet

- **Links are missing.** 326 of 1,176 pairs collapse so far. After each pass, 30 random blank pairs were read slowly: 9 turned out to collapse after the first pass, and 7 after the second.
- **One judge.** The same reader (Claude) walked, linked and checked. Knowing the literature surely shaped which neighbours came to mind, whatever the moves were.
- **The bar may have drifted.** The second pass went looking for collapses the first had missed, and may have accepted weaker ones.
- **Clusters are weak.** They are only slightly tighter than in a shuffled version of the same links, and got weaker as links were added.
