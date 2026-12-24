# Leaps

The user's rule: roam freely from the core, without keeping to "minds" or "what matters" or any other category. On reaching a new topic, stop, mark it, and return to the core. The search ends when no new leap is judged interesting.

- **Core:** the 154 problems found so far.
- **A leap:** a question from somewhere else that is the same as a core question for a while, then falls away. It is written down with what the two share, the spot where they part, and what is so on each side.
- **Interesting:** two judges, who don't know who found a leap or in which round, say whether it would make someone who has been wondering about the core question see it differently, and whether it shows something that no earlier leap shows. Both have to say yes.
- **Dull ones mixed in:** I add some that hold all the way and show nothing, to check that the judges can say no.
- **Stop:** after a round in which both judges accept no new leap.

Round 0 is the 98 that two walkers marked when going back over the first 49 problems (`../round2/A_fell.jsonl` and `B_fell.jsonl`).

## Round 1

Two walkers roamed the whole core separately and made 108 leaps (`L1a.jsonl`) and 83 (`L1b.jsonl`). The user asked me to finish this run and then stop, so this is the last round for now, whatever it brings.

Written before the judges start: if either judge calls more than 2 of my 12 dull leaps interesting, that judge's bar is too low to mean anything. I expect them to find more of round 1 interesting than of round 0, because those walkers were free to go anywhere and were asked for spots that show something.

How I'll decide, also written before the judges report (`score.py`): a leap stays if both judges find it interesting. If one of them says that another leap shows the same thing better, and that other one stays, this one goes.

### What came out

| | Leaps | Judge J | Judge K | Both | Both, and not a repeat |
|---|---|---|---|---|---|
| Round 0, first walker | 49 | 29 | 36 | 26 | 14 |
| Round 0, second walker | 49 | 34 | 40 | 33 | 23 |
| Round 1, first walker | 108 | 91 | 92 | 87 | 67 |
| Round 1, second walker | 83 | 75 | 75 | 73 | 60 |
| Dull ones | 12 | 0 | 0 | 0 | 0 |

They gave the same verdict on 267 of the 301. Both predictions held: no dull leap got through, and more of round 1 was interesting (160 of 191) than of round 0 (59 of 98).

**The rule didn't end the search.** 127 leaps were interesting and new. The user asked for a stop after this round.

**What to be careful about**
- Free roaming may not be what made round 1 better. Those walkers were also asked for spots that show something, and round 0's walkers only for the first thing that came along.
- Both judges thought that they had been a bit generous. One said a stricter reader might pass about 200 where they passed 229.
- The dull ones were easy to spot, and may have made the middling ones look better.
- I told the judges to expect 304 leaps. There were 301, because a walker cut three before reporting. Both noticed and made nothing up.
- No fresh reader has checked the wording of these leaps. I read all 164 and corrected three facts after the judging (`FIX` in `score.py`).

**To go on:** put round 2's walks in `L2a.jsonl` and `L2b.jsonl`, show the walkers `kept.jsonl` as already made, then run `lists.py 2`. `score.py` writes only its own round to `kept.jsonl`, so add the earlier ones back.
