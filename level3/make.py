"""Write level3/problems.jsonl: the 78 level 2 collapses both judges accepted, with the ones that say the same thing put together."""
import itertools, json

# question | why it's hard | the level 2 pairs that collapse into it
ROWS = """
I can only see how others look and act. How can that tell me what they feel, or whether they feel anything? | I only ever see what others do and say, and the only feelings I've ever had are my own. | 1-2 1-3 1-5 2-3 2-5 3-5
All I ever have to go on is what I see, hear and feel. How can that tell me what there is beyond it? | Every check I could make is more of my own experience. | 2-32 31-32
Can I know what an experience is like in any way other than having it? | Whatever I'm told or imagine is built from experiences I've already had. | 3-4 3-7 3-33 7-9 7-33
What do you get from feeling something yourself that you can't get any other way? | It feels like learning something, and it's hard to say what. | 3-8 7-8 8-33
If you had never felt pain, could anyone describe it to you so well that you knew what it was like? | A description is for anyone, and a feeling is felt by only one. | 3-9 8-9 9-24
Is the hurt of a pain just something going on in the body, or is it something extra? | Yes makes it an odd extra, and no seems to leave out the feel of it. | 9-10 9-11 9-14 10-14 11-14 12-14 13-14 14-15 14-16
Could someone have a body just like mine and act just like me, but feel nothing? | It seems easy to imagine, and nothing could ever show that it had happened. | 10-11 10-12 11-12 11-21
When I'm afraid and run, is it the fear I feel that makes me run, or only what is happening in my brain? | The body seems to have causes enough, yet we surely flinch because it hurts. | 6-13 11-13 12-13
What makes one feeling a pain and another an itch? | How it feels, what it does and what it's made of can each give a different answer. | 4-15 6-15 12-15 12-16 15-16
Can we measure how much a dog feels and how much a person feels in the same units? | Nobody ever has both feelings, so nobody can hold one against the other. | 4-33 4-43
Can my own feelings be different from how they seem to me? | The only way to check what I find is to look again. | 17-18 17-19 17-21 17-30 18-21 19-20
Can anyone else know better than I do what I'm feeling? | I'm the only one there, and I'm sometimes wrong. | 3-20 17-20 18-20
When I notice a feeling, was it already there, or does the noticing make it? | I can't look at a feeling the way it was before I looked. | 18-19
Could there be a feeling that wasn't anyone's? | Take away the one who feels and it's unclear what's left. | 19-30 22-30
If nobody could see, hear or feel, what would objects still be like? | Any way of finding out puts somebody there. | 30-31
Am I someone who has my experiences, or am I just the experiences themselves? | I never meet the someone apart from the experiences. | 22-23 23-24 23-27 23-28
Is a thing, such as a clock, anything more than what goes into it? | Yes seems to add something from nowhere, and no seems to lose the thing. | 23-25 23-26 24-26 25-26 26-27
Is a group a thing in its own right, or just the people in it? | It does things none of them does, and there's nothing there but them. | 26-29
If two things are exactly alike, what makes them two different things? | A list of features never says which one has them. | 24-25 24-27 25-27
What makes all the parts of my body, and all the days of my life, belong to one person? | Every tie we can name could also hold between two. | 27-28 28-29
Can a belief be its own proof, with nothing else to back it up? And can a thought be about itself? | Holding up seems to take two, the one that holds and the one that is held. | 35-37
Can something be good or bad if it isn't good or bad for anyone? | We can only ask as someones, so we always bring one along. | 38-40 39-40
Is anything good apart from feeling good, or bad apart from feeling bad? | Nearly every clear case is felt, and a few that aren't won't go away. | 38-39 38-42
Are things bad only because someone minds them? | Whatever is bad we mind, so it's hard to see which comes first. | 38-41 40-41
Some people say they feel pain but it doesn't bother them. What does ordinary pain have that theirs doesn't? | It's hard to say whether what's left is a pain, or whether it was ever only one thing. | 16-41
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
