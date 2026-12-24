"""Write level2/problems.jsonl: the 78 collapses both judges accepted, with the ones that say the same thing put together."""
import json

# question | why it's hard | the first-level pairs that collapse into it
ROWS = """
Does x feel or experience anything at all? | Nothing you can see in x from outside is the thing asked about. | 1-2 1-4
What good reason do I have to think that anyone but me is conscious? | The only consciousness I have ever met is my own. | 1-6 6-50
How much can I find out about what someone else feels by watching, testing and asking them? | What I can see is never the feeling, only what goes with it. | 2-6 2-10 6-10 4-6
Can one creature's feelings be compared with another's? | Nobody ever has both of them, side by side. | 4-10 10-31
What counts as evidence that a creature is in pain? | What it says and what is measured in it can disagree, and nothing stands above both. | 2-44
Suppose red looks to you the way green looks to me, and nobody could ever tell. Would we still mean the same thing by "red"? | The words work perfectly well either way. | 10-24
Can you know what an experience is like without having had it? | Facts can be passed on, and this seems to stay behind. | 4-16 4-17 16-17 17-47
When I first see red, what do I gain: a new fact, a new ability, or only the experience? | It feels like learning something, yet it's hard to say what was learned. | 16-47
If science described everything in the world, would it have left out what pain feels like? | A description is for anyone, and a feeling is had by someone. | 4-19 16-19 19-47
If two people's bodies and brains were exactly the same, would they have to feel the same things? | However much we know about the stuff, the feeling never follows from it plainly. | 7-11 7-16 7-22
Could someone look, talk and act just as they do now, with a body that works just the same, but feel nothing at all? | It seems imaginable, and nothing could ever show that it had happened. | 6-7 7-50
If something in a creature has the same causes and effects as pain, must the creature be hurting? | Whatever job we give the pain, we can ask whether it could be done without hurting. | 7-32 32-50
If we stopped feeling anything but our brains went on working just as before, would we act any differently? | The body seems to have causes enough of its own, yet we surely flinch because it hurts. | 7-28 28-50
Is a feeling nothing more than the changes it makes to how we act and think? | How it feels and what it does always come together, so nothing pulls them apart for us to see. | 28-32
What has to be true for you and me to be having the same kind of feeling? | How it feels, what it does and what it's made of can all give different answers. | 10-11 10-32 11-32
What could a pain lose and still be a pain? Could it stop being unpleasant, for example? | It has several parts that nearly always come together. | 9-32 32-39
How wrong can I be about what I'm seeing and feeling right now? | Any check I make on it is one more bit of the same experience. | 9-14 14-62 14-64
When I look at my own feelings, do I see them as they are? | Looking may change what is looked at, and there is no way to look without looking. | 14-59
Can I feel something without noticing it? | Whoever could tell us is the one who didn't notice. | 3-9 9-15
Who has the last word on what I feel? | I'm the only one there, and I'm sometimes wrong. | 14-44 44-62
Could I not be conscious, and not know it? | Somebody who wasn't conscious would say no, exactly as I do. | 7-62 50-62
Does every feeling have to belong to someone? | We only ever meet feelings that are somebody's, and never meet the somebody apart from them. | 9-13
Is a stone just hardness, greyness and so on, or is there also a thing that is hard and grey? And am I just my thoughts and feelings, or someone who has them? | Take away everything it has, and there's nothing left to point to. | 13-40
If I read a complete list of facts about everyone, would I still have to find out which one is me? | A full list of facts never seems to say which one is me. | 13-27
Could there be two things with no difference between them at all? | If nothing tells them apart, nothing seems left to make them two. | 27-40
Is a table anything more than everything it's made of? | Yes seems to add something from nowhere, and no seems to lose the thing. | 40-53
I've changed a lot since I was five. What makes that child and me one and the same person? | Everything about them can change, and more than one can carry it on. | 27-35
How do you tell whether you are dealing with one mind or several? | We count minds by bodies, and bodies can be split or joined. | 21-55
Can a whole group count as a person itself, on top of the people in it? | It decides and acts, but there's nowhere for it to be going on for the group itself. | 55-56
Can there be pain with nobody feeling it, or the sight of red with nobody seeing it? | Take away the seeming and it's unclear what is left to go on. | 9-33
When nobody sees, hears or touches a thing, is it still there, and is it still the way it looked? | Any way of finding out is a way of experiencing. | 18-33 19-33
All I ever have to go on is what I see, hear and feel. How can that tell me what there is beyond it? | Every check I could make is more of my own experience. | 6-18 18-23 18-48 23-48
How can I tell how good or bad something would be to go through if I've never been through it? | What I'd need in order to judge only comes with living it. | 17-49
Does consciousness begin all at once or bit by bit? I mean both as a baby grows and as life developed on Earth. | Being half conscious makes no sense, and a first moment looks arbitrary. | 5-22
Can a thought be about itself? Can I notice that I'm noticing, in one and the same act? | It would have to be on both ends at once. | 15-46
A thought, or a line of computer code, can be about Paris. What ties it to Paris, if it's more than someone reading it that way? | Anything can be read as standing for almost anything. | 36-42
If I keep asking "why?" about anything I believe, must I reach a point where there is no further reason? | Stopping looks arbitrary, and never stopping leaves nothing standing. | 43-45
Can something make your life better or worse without ever changing how you feel? | Every clear case of bad is felt, except a few that won't go away. | 8-12 8-30 12-30
Can something be bad for someone who never knows about it, or who has died? | There's a loss, and at no time anyone who is worse off. | 30-57 30-58 57-58
Can something matter if there is nobody it matters to? | We can only ask as someones, so we always bring one along. | 8-29 29-38
Is pain bad because it hurts, or because we mind it? | The two nearly always come together, and either alone looks like enough. | 12-39 39-63 12-63
Is there anything good about pain? | It's bad to have and useful to be able to have. | 52-63
Can one creature's pain matter more than another's? | It takes a scale that stands outside both. | 31-60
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
