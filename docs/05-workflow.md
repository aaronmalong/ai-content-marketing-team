# 05. The weekly run

On demand, intended for the weekend before a week is planned. Roughly thirty to forty minutes of
wall clock. One stop for the owner, at the end.

```mermaid
sequenceDiagram
    participant Owner
    participant Orch as Orchestrator
    participant Scout as trend-scout ×2-3
    participant Anal as market-analyst
    participant Edit as content-editor
    participant Crit as idea-critic

    Owner->>Orch: run the sweep
    Note over Orch: stage 0, two file reads<br/>duplicate check, input check
    Orch->>Scout: one source each, fetch cap, no interpretation
    par harvest in parallel
        Scout-->>Orch: 01 signals-*.md
    end
    Orch->>Anal: run the three tests
    Anal-->>Orch: 02 opportunity-brief.md
    Orch->>Edit: shape survivors
    Edit-->>Orch: 03 idea-slate.md
    Orch->>Crit: try to kill every idea
    Crit-->>Orch: 04 critique.md
    Orch->>Edit: rewrite survivors
    Edit-->>Orch: 03 idea-slate.md rev 2
    Orch->>Owner: ONE message, slate plus evidence plus what died
    Owner-->>Orch: approve, cut or redirect
    Note over Orch: writes calendar, runs retro,<br/>applies its own fixes
```

## Stage by stage

**0. Check before dispatching.** Read the calendar for a duplicate topic, and check that the inputs
the post needs actually exist. Two file reads. Added after a run spent two agent runs on a post that
could not ship. See [ADR-0010](decisions/0010-check-inputs-and-duplicates-before-dispatching.md).

**1. Harvest, in parallel.** Two or three harvesters, one source each, dispatched in a single
message so they run concurrently. Each dispatch carries its objective, its one source, its exact
output path, its fetch cap and an explicit ban on interpretation.

Search quota is the scarce resource, capped at a hundred calls a day in its own bucket, so
harvesters are limited to three or four searches and then spend freely on metadata and comments,
which cost about a unit each. Transcripts come in bulk through a proxy service.

**2. Analyse.** One analyst reads every signal file and the transcripts, and is asked for the
honest verdict on the merits rather than for a conclusion. It
applies the three tests and produces a ranked brief where every claim cites a source.

**3. Shape.** One editor turns survivors into calendar entries. Each idea is stated first as the
human question it answers, then pillar, format, what the graphic shows, what the caption argues, and
any figure the owner still needs to supply.

**4. Attack.** One critic. Verdicts are KILL, REWRITE or PASS, per idea and per slide. It is told
that a run where nothing dies is a failed critique, because a model reviewing work is agreeable by
default.

**5. Revise.** The editor runs again against the critique. Same file, revision incremented.

**6. Feedback.** The performance analyst runs only if there is new data. Skipped silently otherwise,
rather than producing "insufficient data" for the third week running.

**The gate.** One message: each idea as the human question it answers, its format, its angle, its
evidence, the critic's verdict, and what got killed and why. Nothing is written to the calendar
before approval.

**7. Record.** Approved ideas go into the calendar in its existing style. Where an idea replaces a
planned one, the swap is recorded inline with a date, so the history of the plan stays readable.

**8. Retro.** What the sweep missed, which agent was weak, what the critic caught late. Actionable
fixes are applied directly to the agent definitions and logged with reasons. See
[ADR-0005](decisions/0005-agents-may-revise-their-own-prompts.md).

## When the orchestrator stops and asks

Everything else is its call. These are not:

- A new content pillar, or a change to the existing ones
- A change to either of the two rules that define the brand
- Anything that spends money or commits stock
- A topic needing stock the business does not hold, where the post would create demand it cannot
  fill
