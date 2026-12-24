"""Write level3/problems.jsonl: the 78 level 2 collapses both judges accepted, with the ones that say the same thing put together."""
import itertools, json

# question | why it's hard | the level 2 pairs that collapse into it
ROWS = """
How do I get from someone's outside to their inside, if there is one? | Everything I can see is outside, and I've only ever met one inside. | 1-2 1-3 1-5 2-3 2-5 3-5
How do I get from my own experience to anything beyond it? | Every check I could make is more of my own experience. | 2-32 31-32
Can I get to an experience in any way but having it? | Whatever I'm told or imagine is built from experiences I've already had. | 3-4 3-7 3-33 7-9 7-33
What does having an experience give me that nothing else can? | It feels like learning something, and it's hard to say what. | 3-8 7-8 8-33
Can a description from outside hold what is only found from inside? | A description is for anyone, and what's found from inside is found by one. | 3-9 8-9 9-24
Is a feeling anything over and above everything else that goes on? | Yes makes it an odd extra, and no seems to leave out the feel of it. | 9-10 9-11 9-14 10-14 11-14 12-14 13-14 14-15 14-16
Could everything else be there and the feeling not? | It seems easy to imagine, and nothing could ever show that it had happened. | 10-11 10-12 11-12 11-21
Does the feeling itself make any difference to what happens? | The body seems to have causes enough, yet we surely flinch because it hurts. | 6-13 11-13 12-13
What makes a feeling the feeling it is? | How it feels, what it does and what it's made of can each give a different answer. | 4-15 6-15 12-15 12-16 15-16
How can what is felt in two lives be put on one scale? | Nobody ever has both feelings, so nobody can hold one against the other. | 4-33 4-43
Can what is inside me be other than I find it? | The only way to check what I find is to look again. | 17-18 17-19 17-21 17-30 18-21 19-20
Can anyone else know better than me what I feel? | I'm the only one there, and I'm sometimes wrong. | 3-20 17-20 18-20
Does noticing a feeling find it, or make it? | I can't look at a feeling the way it was before I looked. | 18-19
Can what is felt be there with nobody feeling it? | Take away the one who feels and it's unclear what's left. | 19-30 22-30
What is left of things when nobody is there to see them? | Any way of finding out puts somebody there. | 30-31
Is there someone who has my experiences, or only the experiences? | I never meet the someone apart from the experiences. | 22-23 23-24 23-27 23-28
Is a thing anything more than all that goes into it? | Yes seems to add something from nowhere, and no seems to lose the thing. | 23-25 23-26 24-26 25-26 26-27
Is a group anything more than the ones in it? | It does things none of them does, and there's nothing there but them. | 26-29
What makes this one this one, and not another just like it? | A list of features never says which one has them. | 24-25 24-27 25-27
What ties many parts, or many moments, into one someone? | Every tie we can name could also hold between two. | 27-28 28-29
Can anything hold itself up, with nothing behind it? | Holding up seems to take two, the one that holds and the one that is held. | 35-37
Can anything be good or bad without someone it's good or bad for? | We can only ask as someones, so we always bring one along. | 38-40 39-40
Is there more to good and bad than how things feel? | Nearly every clear case is felt, and a few that aren't won't go away. | 38-39 38-42
Is it the minding that makes things bad? | Whatever is bad we mind, so it's hard to see which comes first. | 38-41 40-41
When someone hurts and doesn't mind, what has gone missing? | It's hard to say whether what's left is a pain, or whether it was ever only one thing. | 16-41
"""
if __name__ == "__main__":
    code = open("level2/build.py").read().split("kinds = coll")[0]
    exec(code)
    both = judged["J"].keys() & judged["K"].keys()
    out = [[x.strip() for x in r.split("|")] for r in ROWS.strip().splitlines()]
    used = [tuple(map(int, p.split("-"))) for r in out for p in r[2].split()]
    assert len(used) == len(set(used)) and set(used) == both, set(used) ^ both
    with open("level3/problems.jsonl", "w") as f:
        for n, (q, hard, pairs) in enumerate(out, 1):
            f.write(json.dumps({"id": n, "q": q, "hard": hard, "from": [list(map(int, p.split("-"))) for p in pairs.split()]}, ensure_ascii=False) + "\n")
    print(len(both), "collapses,", len(out), "different problems,", len(out) * (len(out) - 1) // 2, "pairs")
