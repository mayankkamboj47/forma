"""Write level2/problems.jsonl: the 78 collapses both judges accepted, with the ones that say the same thing put together."""
import json

# question | why it's hard | the first-level pairs that collapse into it
ROWS = """
Is there anything it is like to be x? | Nothing you can see in x from outside is the thing asked about. | 1-2 1-4
What entitles me to say that anyone but me has an inside? | I have only ever met one inside, my own. | 1-6 6-50
How much of what goes on inside someone else can I get from outside? | What I can see is never the feeling, only what goes with it. | 2-6 2-10 6-10 4-6
Can feelings in two different lives be compared? | Nobody ever has both of them, side by side. | 4-10 10-31
What counts as evidence that something hurts? | What it says and what is measured in it can disagree, and nothing stands above both. | 2-44
If our feelings differed and nothing ever showed it, would we still mean the same by our words for them? | The words work perfectly well either way. | 10-24
Can you know what an experience is like without having had it? | Facts can be passed on, and this seems to stay behind. | 4-16 4-17 16-17 17-47
What do I gain when I first have an experience? | It feels like learning something, yet it's hard to say what was learned. | 16-47
Does a full description of the world leave out how things feel? | A description is for anyone, and a feeling is had by someone. | 4-19 16-19 19-47
Do the physical facts settle how things feel? | However much we know about the stuff, the feeling never follows from it plainly. | 7-11 7-16 7-22
Could the feeling be missing while everything else stayed the same? | It seems imaginable, and nothing could ever show that it had happened. | 6-7 7-50
Is doing everything that a pain does enough to hurt? | Whatever job we give the pain, we can ask whether it could be done without hurting. | 7-32 32-50
If the feeling were taken away, would anything go differently? | The body seems to have causes enough of its own, yet we surely flinch because it hurts. | 7-28 28-50
Is a feeling the same thing as what it does? | How it feels and what it does always come together, so nothing pulls them apart for us to see. | 28-32
What makes a feeling in one body the same feeling as one in another? | How it feels, what it does and what it's made of can all give different answers. | 10-11 10-32 11-32
What can be taken away from a pain and leave a pain? | It has several parts that nearly always come together. | 9-32 32-39
How wrong can I be about my own experience? | Any check I make on it is one more bit of the same experience. | 9-14 14-62 14-64
When I look at my own feelings, do I see them as they are? | Looking may change what is looked at, and there is no way to look without looking. | 14-59
Can something be felt without being noticed? | Whoever could tell us is the one who didn't notice. | 3-9 9-15
Who has the last word on what I feel? | I'm the only one there, and I'm sometimes wrong. | 14-44 44-62
Could I be the one with nothing inside? | The one with nothing inside would say no, exactly as I do. | 7-62 50-62
Does a feeling have to be somebody's? | We only ever meet feelings that are somebody's, and never meet the somebody apart from them. | 9-13
Is there an owner over and above what is owned? | Take away everything it has, and there's nothing left to point to. | 13-40
Is there more to being me than everything that is true of me? | A full list of facts never seems to say which one is me. | 13-27
Can two things share every feature and still be two? | If nothing tells them apart, nothing seems left to make them two. | 27-40
Is a thing anything beyond all that makes it up? | Yes seems to add something from nowhere, and no seems to lose the thing. | 40-53
What makes someone the same one over time? | Everything about them can change, and more than one can carry it on. | 27-35
What makes for one mind rather than many? | We count minds by bodies, and bodies can be split or joined. | 21-55
Can a group be a someone in its own right? | It decides and acts, but there's nowhere for it to be going on for the group itself. | 55-56
Can something that is all about how it seems go on when it seems so to nobody? | Take away the seeming and it's unclear what is left to go on. | 9-33
What is there when nobody is experiencing it? | Any way of finding out is a way of experiencing. | 18-33 19-33
How do I get from my own experience to anything beyond it? | Every check I could make is more of my own experience. | 6-18 18-23 18-48 23-48
How can I judge what I haven't lived through? | What I'd need in order to judge only comes with living it. | 17-49
Does an inside arrive all at once or bit by bit? | Half an inside makes no sense, and a first moment looks arbitrary. | 5-22
Can something do for itself what it does for others? | It would have to be on both ends at once. | 15-46
What makes one thing stand for another, apart from someone taking it to? | Anything can be read as standing for almost anything. | 36-42
Is there a place where the demand for more has to stop? | Stopping looks arbitrary, and never stopping leaves nothing standing. | 43-45
Is how things feel the only thing that can make them good or bad for someone? | Every clear case of bad is felt, except a few that won't go away. | 8-12 8-30 12-30
Can something be bad for someone who isn't there to feel it? | There's a loss, and at no time anyone who is worse off. | 30-57 30-58 57-58
Does anything matter without someone it matters to? | We can only ask as someones, so we always bring one along. | 8-29 29-38
Is it the hurting that makes pain bad, or the minding? | The two nearly always come together, and either alone looks like enough. | 12-39 39-63 12-63
Is there anything good about pain? | It's bad to have and useful to be able to have. | 52-63
Can what one creature feels count for more than what another feels? | It takes a scale that stands outside both. | 31-60
"""
strong = set()
part = {}
rows = lambda f: [[x.strip() for x in line.split("|")] for line in open(f) if line.strip() and not line.startswith("#")]
jsonl = lambda f: [json.loads(line) for line in open(f)]
extra = jsonl("judges/sample.jsonl") + jsonl("judges/added.jsonl")
passed = [{(r["a"], r["b"]) for r in jsonl(f"judges/{f}.jsonl") if r["collapse"]} | {(r["a"], r["b"]) for r in extra if w in r["passed"]} for w, f in (("B", "middle"), ("C", "strict"))]
strong = passed[0] & passed[1]
out = [[x.strip() for x in r.split("|")] for r in ROWS.strip().splitlines()]
used = [tuple(map(int, p.split("-"))) for r in out for p in r[2].split()]
assert len(used) == len(set(used)) and set(used) == strong, (set(used) ^ strong)
with open("level2/problems.jsonl", "w") as f:
    for n, (q, hard, pairs) in enumerate(out, 1):
        f.write(json.dumps({"id": n, "q": q, "hard": hard, "from": [list(map(int, p.split("-"))) for p in pairs.split()]}, ensure_ascii=False) + "\n")
print(len(strong), "collapses,", len(out), "different problems,", len(out) * (len(out) - 1) // 2, "pairs")
