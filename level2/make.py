"""Write level2/problems.jsonl: the 78 collapses both judges accepted, with the ones that say the same thing put together."""
import json

# question | why it's hard | the first-level pairs that collapse into it
ROWS = """
Does it feel like anything to be x? | Nothing you can see in x from outside is the thing asked about. | 1-2 1-4
What gives me the right to say that anyone but me is conscious? | The only consciousness I have ever met is my own. | 1-6 6-50
How much of what someone else feels can I find out from the outside? | What I can see is never the feeling, only what goes with it. | 2-6 2-10 6-10 4-6
Can one creature's feelings be compared with another's? | Nobody ever has both of them, side by side. | 4-10 10-31
What counts as evidence that something hurts? | What it says and what is measured in it can disagree, and nothing stands above both. | 2-44
If our feelings differed and nothing ever showed it, would we still mean the same by our words for them? | The words work perfectly well either way. | 10-24
Can you know what an experience is like without having had it? | Facts can be passed on, and this seems to stay behind. | 4-16 4-17 16-17 17-47
What do I gain when I have an experience for the first time? | It feels like learning something, yet it's hard to say what was learned. | 16-47
Does a full description of the world leave out how things feel? | A description is for anyone, and a feeling is had by someone. | 4-19 16-19 19-47
If all the physical facts are fixed, does that fix how things feel too? | However much we know about the stuff, the feeling never follows from it plainly. | 7-11 7-16 7-22
Could someone's feelings be missing while everything else about them stayed the same? | It seems imaginable, and nothing could ever show that it had happened. | 6-7 7-50
If something does everything that pain does, is that enough for it to hurt? | Whatever job we give the pain, we can ask whether it could be done without hurting. | 7-32 32-50
If our feelings were taken away, would anything happen differently? | The body seems to have causes enough of its own, yet we surely flinch because it hurts. | 7-28 28-50
Is a feeling nothing more than what it does to us? | How it feels and what it does always come together, so nothing pulls them apart for us to see. | 28-32
What makes a feeling in your body the same feeling as one in mine? | How it feels, what it does and what it's made of can all give different answers. | 10-11 10-32 11-32
What could you take away from a pain and still have a pain? | It has several parts that nearly always come together. | 9-32 32-39
How wrong can I be about my own experience? | Any check I make on it is one more bit of the same experience. | 9-14 14-62 14-64
When I look at my own feelings, do I see them as they are? | Looking may change what is looked at, and there is no way to look without looking. | 14-59
Can I feel something without noticing it? | Whoever could tell us is the one who didn't notice. | 3-9 9-15
Who has the last word on what I feel? | I'm the only one there, and I'm sometimes wrong. | 14-44 44-62
Could it be me who isn't conscious, without my knowing it? | Somebody who wasn't conscious would say no, exactly as I do. | 7-62 50-62
Does every feeling have to belong to someone? | We only ever meet feelings that are somebody's, and never meet the somebody apart from them. | 9-13
A stone has features and I have experiences. Is there also an owner, besides what is owned? | Take away everything it has, and there's nothing left to point to. | 13-40
Is there more to being me than all the facts about me? | A full list of facts never seems to say which one is me. | 13-27
Can two things have all the same features and still be two things? | If nothing tells them apart, nothing seems left to make them two. | 27-40
Is there more to a thing than everything that makes it up? | Yes seems to add something from nowhere, and no seems to lose the thing. | 40-53
What makes someone the same person over time? | Everything about them can change, and more than one can carry it on. | 27-35
What makes something one mind and not several? | We count minds by bodies, and bodies can be split or joined. | 21-55
Can a group be a someone in its own right, besides its members? | It decides and acts, but there's nowhere for it to be going on for the group itself. | 55-56
Can something that is all about how it seems to someone, like pain or red, be there with nobody it seems that way to? | Take away the seeming and it's unclear what is left to go on. | 9-33
What are things like when nobody is experiencing them? | Any way of finding out is a way of experiencing. | 18-33 19-33
How can I know about anything beyond my own experience? | Every check I could make is more of my own experience. | 6-18 18-23 18-48 23-48
How can I judge an experience I haven't lived through? | What I'd need in order to judge only comes with living it. | 17-49
Does consciousness begin all at once or bit by bit? | Being half conscious makes no sense, and a first moment looks arbitrary. | 5-22
Can a thought be about itself, or a noticing notice itself? | It would have to be on both ends at once. | 15-46
What makes a thought or a program stand for one thing, if it isn't just that someone takes it that way? | Anything can be read as standing for almost anything. | 36-42
When every reason needs another, or every claim can be doubted, is there a place where that has to stop? | Stopping looks arbitrary, and never stopping leaves nothing standing. | 43-45
Is how things feel the only thing that can make them good or bad for someone? | Every clear case of bad is felt, except a few that won't go away. | 8-12 8-30 12-30
Can something be bad for someone who never feels it, or isn't there any more? | There's a loss, and at no time anyone who is worse off. | 30-57 30-58 57-58
Can something matter if there is nobody it matters to? | We can only ask as someones, so we always bring one along. | 8-29 29-38
Is pain bad because it hurts, or because we mind it? | The two nearly always come together, and either alone looks like enough. | 12-39 39-63 12-63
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
