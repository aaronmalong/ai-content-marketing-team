# Worked example: one full pipeline run

A redacted walkthrough of the first end-to-end run, on a comparison post. The business specifics are
removed; the shape and the reasoning are intact.

**Outcome: the post was held at the gate and did not ship.** That is the example. A pipeline whose
only demonstrated behaviour is producing content has not demonstrated much.

## The run folder

Every stage writes a file. The files are the message bus, not the context window.

```
Intelligence/<date> <run name>/
├── 00 run-manifest.md        stage status, artefacts, models, gaps, retro
├── 01 signals-youtube.md     raw harvest, no interpretation
├── 02 opportunity-brief.md   ranked, every claim cites a source
├── 03 idea-slate.md          calendar shaped entries, rev 1 then rev 2
├── 04 critique.md            verdicts per idea and per slide
└── _yt/                      cached evidence: index, comments, transcripts
```

## Stage by stage, with what actually happened

### 1. Harvest, reused

The corpus already existed from an earlier run on the same subject: 143 indexed videos, 36 comment
files. **No new search calls were spent.** Search quota is the scarce resource; cached evidence is
free.

Transcripts were topped up from 4 to 19 through the bulk proxy service. Roughly a fifth of videos
had captions disabled, which is the expected rate.

A **topic-filtered index** had to be built by hand first, because the bulk tool walks its index in
file order and would otherwise have transcribed whatever happened to be at the top.

### 2. Analyse

The analyst read all 19 transcripts and produced a ranked brief.

**It was asked for the honest verdict on the merits**, not for a conclusion, because the evidence
base is the one thing in the pipeline that has to stay uncontaminated.

What it produced that nothing asked for:

- A **duplicate**: the topic was substantially a post already planned three days later.
- A **naming trap**: three products with near-identical names, conflated by roughly half the corpus.
- A **contested specification** that must not go on a poster, because the corpus disagrees with
  itself about it and a related post had shipped days earlier.
- An open **contradiction between reviewers** on battery life, caused by every tester using a
  different power setting and none of them saying so.

Its angle: every review in the corpus answers the question at international launch prices. Locally
that price relationship inverts, so **the recommendation flips on price long before it flips on
specifications**, and no other creator can write that post.

### 3. Shape

The editor turned the brief into a slate. It flagged that the entire argument was **conditional** on
a figure nobody had supplied, which the analyst had not said.

### 4. Attack

The critic killed three of eight slides and refused to pass the day. Its sharpest finding:

> Slide 3 sells the machine on running games the rival's operating system cannot.
> Slide 5 sells the machine on being able to install the rival's operating system.
> **Those two advantages are mutually exclusive.**

It also rejected a slide sourced from a single unverified comment, and one mixing benchmark numbers
taken under different conditions under a single "matched" heading.

### The gate

One message to the owner: the question, the angle, the evidence, the critic's verdicts, what died,
and the four things only he could answer.

**Nothing was written to the calendar. Nothing was posted.**

### 5. Revise, after the owner answered

He supplied the missing figure, corrected the product variant, and **corrected the critic's
contradiction finding** with a better framing: the two modes are not simultaneous claims, they are
two configurations of one machine and the buyer picks one. That resolved the contradiction properly
rather than by deletion, and rev 2 was rebuilt on it.

Two further things were then rejected: a current title he proposed as better evidence, because the
transcripts showed a contestable draw rather than a win, and an instruction from the orchestrator
that the underlying dataset contradicted.

## What this run cost

| Stage | Model | Rough tokens |
|---|---|---|
| Analyse | reasoning | 330k |
| Shape | reasoning | 86k |
| Attack | reasoning | 105k |
| Shape, rev 2 | reasoning | 82k |

The analyst dominates, because it reads every transcript. That is the intended shape: depth happens
once, in the stage whose job is judgement, and those transcripts never enter the orchestrator's
context at all.

## The retro, applied automatically

Two fixes went straight into the agent definitions and were logged:

1. A **stage 0 check** before dispatching anything: look for a duplicate topic, and confirm the
   inputs the post needs actually exist. Two file reads would have replaced two agent runs.
2. **Build a topic-filtered index** before harvesting transcripts.

See [ADR-0005](../../docs/decisions/0005-agents-may-revise-their-own-prompts.md) for why the system
is allowed to edit itself, and [ADR-0010](../../docs/decisions/0010-check-inputs-and-duplicates-before-dispatching.md)
for the check.
