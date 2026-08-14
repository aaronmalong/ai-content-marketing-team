# 03. Architecture

## The shape

```mermaid
flowchart TD
    A["Owner<br/><i>approves once, at the end</i>"]
    O["<b>Orchestrator</b><br/>Opus, main session<br/>plans, dispatches, synthesises,<br/>holds the gate"]
    S["<b>trend-scout</b> ×2-3<br/><i>Sonnet, parallel</i><br/>harvests one source each<br/>writes zero interpretation"]
    M["<b>market-analyst</b><br/><i>Opus</i><br/>human test, authority test,<br/>angle test"]
    C["<b>content-editor</b><br/><i>Opus</i><br/>questions into calendar entries"]
    K["<b>idea-critic</b><br/><i>Opus</i><br/>tries to kill every idea"]
    P["<b>performance-analyst</b><br/><i>Opus</i><br/>reads results, reports honestly"]
    E["existing package and<br/>publishing tooling"]

    A --> O
    O --> S --> M --> C --> K
    K -->|"rewrite survivors"| C
    K --> O
    P --> O
    O -->|"one message"| A
    A -->|"approved"| E
```

The owner talks to one agent. That agent talks to the workers. No worker ever reports to him
directly, and no worker holds a gate.

## Why five and not twelve

The test for whether a role earns its own file is simple: **does it fail differently from the
others, and does it read different reference material?** If two roles fail the same way, they are
one role.

| Agent | Model | Fails by |
|---|---|---|
| `trend-scout` | Sonnet | Missing sources, or quietly interpreting when it should only record |
| `market-analyst` | Opus | Proposing an angle that is not actually different from existing coverage |
| `content-editor` | Opus | Drifting off catalog, off voice, or off format |
| `idea-critic` | Opus | Being agreeable |
| `performance-analyst` | Opus | Reading a pattern into numbers that are not there |

Five distinct failure modes, five files.

**A designer agent and a writer agent were considered and rejected.** Working tooling already
existed for both, and the orchestrator's governing principle is that it chains existing tools rather
than re-implementing them. A sixth agent that duplicates a working skill costs tokens and adds a
second place for the same rules to drift.

## The model split, and why it is not about cost

Harvesting runs on the cheaper model. Everything requiring judgement runs on the stronger one.

This looks like a cost decision and mostly is not. **It is a correctness decision.** The harvester
is explicitly forbidden from interpreting: no summary, no ranking, no verdict. That constraint is
what makes a cheaper model safe, because the job stops being judgement and becomes transcription.
The same split makes the evidence trustworthy downstream, since nothing has been pre-chewed by a
weaker model before the strong one reads it.

Get this backwards, by letting the cheap model summarise, and every later stage inherits its
compression without knowing what was dropped.

## Files as the message bus

Every handoff between stages is a file on disk, not a message in a context window.

```
Intelligence/<date> <run name>/
  00 run-manifest.md        stage status, artefacts, model used, retro
  01 signals-*.md           raw harvest, one file per source
  02 opportunity-brief.md   ranked, every claim cites a source
  03 idea-slate.md          calendar shaped entries
  04 critique.md            verdicts, per idea and per slide
  05 performance.md         what actually happened, when data exists
```

Three properties fall out of this, and all three were used in practice.

**Auditability.** Any calendar entry traces back to the question that justified it, months later.

**Resumability.** A stage can be re-run without re-running the ones before it. The editor's second
pass reads the critique from disk.

**Bounded context.** The analyst reads nineteen transcripts. Those never enter the orchestrator's
context at all, so the orchestrator stays cheap while the analyst goes deep.

## What the orchestrator does not do

It does not write copy, judge evidence, or decide angles. It plans, dispatches, synthesises, holds
the single gate, and runs the retro afterwards.

Keeping it thin matters because it is the only component that sees everything. If it also made
judgements, its context would fill with the material it is supposed to be routing.
