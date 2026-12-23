# Forma

Take any two problems in philosophy. What do they have in common, and can they be collapsed into one?

This is a first test, growing outwards from four questions about consciousness.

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

## What has turned up so far

**From consciousness, everyone finds the same core.** The walk was repeated by three fresh agents. Eleven problems turned up in all four walks, and another 13 in three of them. ([walks.md](walks.md))

**The first walk's detours were its own.** Induction, memory, free will, what thoughts are about, is and ought, where reasons stop: none of the repeats went there. They first looked like a sign that consciousness has no clear edge. They were a sign of who was walking.

**They belong to the neighbourhood of 2.** A fifth walk started from "What is 2?" and reached induction, memory, choice and aboutness without help. It gets to minds through *oneness*:

> What is 2? → What makes something one thing? → Am I one thing, or many? → Is there really a me, or only thoughts and feelings?

**It never gets to pain.** In 49 problems the walk from 2 never asks about hurting or suffering, and it misses 20 of the 24 problems that three or four of the other walks share. The two regions meet at blurry edges, wholes and parts, other minds, and whether there is a me. Past that, pain is on one side only.

**Pain isn't the first place 2 and consciousness part.** Put the same nine questions to both and they split early: consciousness can begin and end, can be hidden from everyone but one, and can't be learned from being told. None of that does anyone any harm. Pain doesn't make the first difference; it makes the earlier ones count. Being hidden is only a curiosity until what is hidden is that someone is hurting. ([two-and-consciousness.md](two-and-consciousness.md))

**Very few things can be wronged by being left out.** Two readers separately answered the same nine questions about 21 things. Drawing the line wrongly can wrong somebody in many cases: money, nations, promises. But they agree on only three where the one wronged can be the very case we left out: a person, pain and consciousness. ([ladder.md](ladder.md))

**Questions about minds and questions about what matters barely touch.** What makes pain bad, whether mattering needs someone, whether unfelt harm is harm, whose pain it is: these five hold together as a group on every version of the links. The places where they join the rest are few:

- **Minding.** "What makes pain bad?" and "Could someone feel pain and not mind it?" This is the only crossing that both judges accepted. With the strong links alone, it's the only way across.
- **Who it happens to.** One judge also joined them through the self: is there someone who has my experiences, would a copy be me, does it matter whose pain it is.
- **What is there without a viewer.** The same judge joined "does anything matter apart from mattering to someone?" to "is a tomato still red when nobody is looking?" and to the view from nowhere.

So minding pain is the firmest crossing, not the only one. An earlier claim that everything hangs on that single thread held for the strict judge and failed for the other.

## Files

| File | What it is |
|---|---|
| [problems.md](problems.md) | the 49 problems, what each assumes, why it's hard, how it was found |
| [pairs.md](pairs.md) | every collapse with its grade, where the two part, its price, and some collapses that fail |
| [breaks.md](breaks.md) | the kinds of break that kept coming back |
| [walks.md](walks.md) | what other walkers found from the same start, and what a walk from "What is 2?" found |
| [two-and-consciousness.md](two-and-consciousness.md) | that one pair, followed answer by answer to where it breaks |
| [ladder.md](ladder.md) | the same nine questions asked of 21 "What is x?" problems, to see where any two part |
| [clusters.md](clusters.md) | groups computed from the links, and collapses that keep coming back |
| `problems.jsonl`, `walk.jsonl`, `pairs.txt`, `breaks.txt`, `failures.txt`, `blank_sample.txt`, `ladder.txt`, `ladder_again.txt` | the data; edit these |
| [judges/](judges/README.md) | what the judges accepted, pair by pair |
| `build.py`, `ladder.py`, `walks/compare.py` | check the data and write the pages (`pip install networkx`) |

## What this can't show yet

- **The repeats weren't fully blind.** At least one of the agents could see some of the conversation this project came from, including the remark about 2 and pain. They are also the same kind of reader as the first.
- **The first reader linked too freely.** Of 327 links, both judges accepted 58 (strong), one accepted 76 (fair), and neither accepted 193 (loose). Almost everything the strict judge passed, the middle one passed too: 58 of 60. So they agree on which pairs are closest and differ on where to stop. The pages use strong and fair links and list the loose ones separately.
- **Few links seem to be missing.** Of 94 blank pairs mixed in, the judges accepted one. The first reader's own rereading of blanks suggested far more, but by a looser standard.
- **The clusters rest on few links.** With graded links they are clearly tighter than in shuffled versions, but 15 of the 49 problems belong to no stable group.
