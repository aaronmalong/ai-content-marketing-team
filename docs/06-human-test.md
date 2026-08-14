# 06. The human test

The filter that decides what gets made. It is written out rather than left to taste, because
"is this a good idea" is exactly the kind of judgement a language model will answer yes to.

An idea passes only if **all four** hold.

## 1. Somebody is actually stuck

It can be written as a question in a customer's own words, about a decision in front of them.

> Passes: *"Used handheld A or used handheld B?"*, *"New console or used console?"*
>
> Fails: *"Handheld gaming market overview"*, *"Top 10 games"*, *"The history of the controller"*

The test is mechanical. If you cannot write the question, there is no idea yet.

**Prefer a question somebody actually typed over one you composed.** This is why the harvester
collects verbatim comment wording, and why every harvested question is labelled by kind. An idea
whose only evidence is video titles has the human test marked **unproven**, not passed. See
[ADR-0007](decisions/0007-comments-not-titles-as-evidence.md).

## 2. Getting it wrong costs them something

Money, a wasted purchase, a machine dead in six months. If there is no consequence, it is trivia and
trivia does not convert into trust.

## 3. The owner can answer it better than a reviewer can

He handles the units. He sees what comes back broken, what resells, what holds its price locally. A
question any channel could answer equally well is not a post for this business, however popular.

This is the test that kills the most superficially attractive ideas. A benchmark comparison fails
it: several channels have proper instrumented testing, and a reseller with a poster cannot beat
that and has no reason to try.

## 4. It has an angle of its own

**A topic being covered to death is not a reason to drop it.** Everything worth knowing is covered
by somebody, so a saturation veto eventually rejects everything useful.

If a topic is saturated, the job is to find the framing the existing coverage is missing. Only if no
honest differentiated angle exists does the idea get cut, and that is rare. See
[ADR-0006](decisions/0006-saturation-forces-a-new-angle-rather-than-a-veto.md).

Five framings reliably differentiate for this business:

- **The seller's view** rather than the reviewer's. What comes back broken.
- **The second hand view** rather than the new one. Most reviews assume a boxed unit.
- **The local price view** rather than the international one.
- **What breaks after a year**, which a launch review cannot cover.
- **The honest negative**, where the popular advice is wrong.

Crucially, the analyst must name the **specific** framing. "Take a unique approach" is not an angle.
And it must do it **from transcripts**, because "how covered is this" is a question about what the
coverage argues, not how much of it exists.

## Worked example

From a real run:

> **Question:** *"Should I get a used handheld A or a used handheld B? They cost about the same
> here, so which one?"*
>
> **Evidence it is asked:** a comment reading *"Watch like 30 of these videos, still can't decide"*
> with 1,649 likes, plus buyers in three neighbouring countries describing the same decision on a
> different price map.
>
> **What it costs to get wrong:** the whole purchase, and again on resale.
>
> **The owner's authority:** he sells both used locally and quotes both in local currency, so he
> knows the actual local price relationship rather than the international launch prices every review
> reasons from.
>
> **The angle:** every one of nineteen reviews answers this at international launch prices, where
> one device is clearly the cheap option. Locally that relationship inverts. **The recommendation
> flips on price long before it flips on specifications**, and no other creator can write that post
> because it needs a local price sheet.

All four hold, and the angle is one no transcript in the corpus states.

## What the test does not do

It does not decide format, voice or scheduling. Those are the editor's job, and the pillars a
business already has classify an idea **after** it passes rather than generating ideas on their own.

The test is a filter, not a generator. The generator is the evidence.
