# 01. The problem

## What was broken

A sixty post content calendar, planned by hand in a single sitting. Every entry named a topic, a
format and an argument. Not one of them was backed by evidence that anybody wanted to read it.

That is not unusual and it is not stupid. It is what a content calendar looks like when one person
runs a whole business, and it beats posting nothing. But it means the calendar records what its
author found plausible on one afternoon, and nothing corrects it afterwards.

## The one time it was done properly

Exactly one entry was ever changed on evidence, and the difference is the whole reason this system
exists.

The post was planned as a guide to a thirty second controller drift test. Before building it, a
bulk research pass across forty sources, thirty of them video transcripts, was run on the topic. The
finding was blunt: **the thirty second drift test is the single most covered thing in that space.**
Dozens of channels, millions of combined views, all saying the same thing.

The angle moved to recalibration, which is genuinely useful, almost nobody covers honestly, and the
tool's own developers warn about. It produced the best post in the series.

**Look carefully at what that swap actually did.** The research did not say the topic was bad. It
said the *planned treatment* was saturated. The topic stayed. Only the angle moved. That distinction
became the founding rule, and it took a later correction to encode properly. See
[ADR-0006](decisions/0006-saturation-forces-a-new-angle-rather-than-a-veto.md).

## Why it did not scale

That single swap took the better part of a day: building a corpus, reading it, working out what
everyone was missing, then re-planning the post. Repeating it weekly for a business run by one
person, alongside a full time course, was never going to happen.

So the goal was not a writing tool. Plenty of those exist and the bottleneck was never sentences.
**The bottleneck was deciding what deserves to be written**, which is judgement work on evidence
nobody had time to gather.

## What "good" had to mean

Three failure modes had to be designed out, because all three are what an unassisted content
calendar drifts into.

**Posting what is trending rather than what matters.** Trend data is easy to get and easy to
mistake for insight. A topic can be climbing everywhere and still be something nobody is genuinely
torn about, in which case answering it wins nothing.

**Posting what the business wants to say rather than what a customer is stuck on.** The natural
gravity of any business channel.

**Posting the same thing as everyone else.** The reason the founding example needed changing, and
the failure that is hardest to see from the inside, because the draft always looks fine.

The answer to all three is [the human test](06-human-test.md), and the machinery in this repo
exists to gather the evidence that test needs and to attack the result.
