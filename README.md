# A marketing team of AI agents, for a one-person business

A five-agent content pipeline that decides what a small gaming reseller should post, and
refuses to let it post things it cannot defend.

Built for a solo used-console business in East Malaysia. It runs on subagents in an agent runtime
against a working content calendar, and it is in production, not a demo.

**The interesting part is not that it generates ideas. It is that it kills them.** On its first
real run it caught a logical contradiction that would have embarrassed the owner in his own
comments section, rejected a claim the owner himself supplied, and corrected an error made by
the agent orchestrating it.

---

## The problem

A content calendar of sixty planned posts, all invented in one sitting, with no evidence behind
any of them. Exactly one had ever been changed on data, and that change produced the best post
in the series.

The post was going to be a guide to a thirty-second controller drift test. Bulk research across
forty sources showed that test was the single most saturated topic in the space, so the angle
moved to recalibration, which almost nobody covered honestly. **The topic stayed. Only the angle
moved.** That distinction became the founding rule of this system.

Doing that by hand takes a day. The goal was to make it the normal path, weekly, without the
owner having to run it.

## What it does

```mermaid
flowchart TD
    A["Owner<br/>approves once, at the end"]
    subgraph ORCH ["Orchestrator, reasoning tier"]
        O["Reads the calendar, dispatches,<br/>synthesises, holds the gate"]
    end
    subgraph INTEL ["Intelligence"]
        S1["trend-scout ×2-3<br/><i>harvest tier, parallel</i>"]
        S2["market-analyst<br/><i>reasoning tier</i>"]
    end
    subgraph EDIT ["Editorial"]
        E1["content-editor<br/><i>reasoning tier</i>"]
        E2["idea-critic<br/><i>reasoning tier</i>"]
    end
    subgraph FB ["Feedback"]
        P["performance-analyst<br/><i>reasoning tier</i>"]
    end
    O --> S1 --> S2 --> E1 --> E2 -->|"rewrite survivors"| E1
    P --> O
    E2 --> O
    O --> A
```

Harvest what people are actually asking, judge which questions are real, shape the survivors
into calendar entries, attack those entries adversarially, then hand the owner **one** approval.

He manages one agent. That agent manages the workers. He never talks to a subagent.

## The rule that decides everything

An idea is only worth making if all four hold:

1. **Somebody is actually stuck.** It reads as a question a customer would ask, in their words.
2. **Getting it wrong costs them something.** Money, a wasted purchase, a machine dead in six months.
3. **The owner can answer it better than a reviewer can**, because he handles the hardware.
4. **It has an angle of its own.**

Point 4 is the one that took a correction to get right. **A topic being covered to death is not
a reason to drop it.** Everything worth knowing is covered by someone. Saturation is an
instruction to find the framing everyone else is missing, not a veto. See
[ADR-0006](docs/decisions/0006-saturation-forces-a-new-angle-rather-than-a-veto.md).

## What it caught on its first real run

The three judgement agents had never executed before. Each one caught something the stage above
it had missed, which is the strongest evidence the shape is right.

| Stage | What it caught |
|---|---|
| `market-analyst` | A **duplicate**: the same comparison was already planned three days later. Also a naming trap between three different products with near-identical names |
| `content-editor` | That the entire argument was **conditional** on a figure nobody had supplied |
| `idea-critic` | That two slides **sold mutually exclusive things**. Slide 3 said buy this machine because it runs games the rival cannot. Slide 5 said install the rival's operating system on it. Doing that loses exactly the games slide 3 just used to close the sale |

That third one is the whole argument for having an adversarial stage. Nobody upstream noticed,
and a reader could have spotted it from inside the post with no outside knowledge at all.

It also **rejected a claim the owner himself supplied**, and [rejected the orchestrator's own
instruction](docs/07-results.md) when the data contradicted it.

## Design decisions worth stealing

**Keep evidence and framing in different agents.** The analyst is asked for the honest verdict
on the merits and nothing else. Framing belongs to the editor, one stage later. If the agent
reading the evidence already knows what conclusion is wanted, the only clean evidence base in the
pipeline is gone, and the adversarial stage has nothing trustworthy to check against.

**Harvesting and judging must be different agents on different models.** The harvester writes no
interpretation at all: no summary, no ranking, no verdict. It is cheap, mechanical and safe to
run on a smaller model. Judgement happens once, on a strong model, against evidence that was
never pre-chewed.

**A video title is not a question somebody asked.** Titles are written to rank in search. The
first harvest returned thirty-five of them and zero real questions, which would have poisoned
the human test invisibly. Fixed by pulling comments through the official API, and the ratio
inverted to thirty-two real questions against three titles. See
[ADR-0007](docs/decisions/0007-comments-not-titles-as-evidence.md).

**A run where nothing dies is a failed critique**, not a good slate. The critic is told this
explicitly, because a model reviewing work is agreeable by default.

## Repository map

| Path | What is there |
|---|---|
| [`docs/01-problem.md`](docs/01-problem.md) | What was broken, with the evidence |
| [`docs/02-research.md`](docs/02-research.md) | How human content marketing teams are structured, and what was borrowed |
| [`docs/03-architecture.md`](docs/03-architecture.md) | Why five agents and not twelve |
| [`docs/04-agents/`](docs/04-agents/) | One page per agent: job, prompt design, model, failure mode |
| [`docs/05-workflow.md`](docs/05-workflow.md) | The weekly run, with a sequence diagram |
| [`docs/06-human-test.md`](docs/06-human-test.md) | The four-part filter, worked through on a real example |
| [`docs/07-results.md`](docs/07-results.md) | What it actually produced, including what went wrong |
| [`docs/decisions/`](docs/decisions/) | Architecture decision records, MADR format, append-only |
| [`examples/day-08-carousel/`](examples/day-08-carousel/) | A shipped post, its prompts, and an honest list of its defects |
| [`agents/`](agents/) | The agent definitions themselves, sanitised |

## Honest limitations

- **No performance data yet.** Nothing here can read the platform's analytics, so there is no
  measured evidence that any of this improves engagement. Every claim in this repo is about the
  quality of the decision process, never about results.
- **One full run.** The pipeline has executed end to end once. Conclusions drawn from a single
  run are provisional and labelled as such.
- **The working system is private**, because it runs against a business's vault. This repo is
  the case study, the architecture and the sanitised agent definitions.
- **The harvester's regional filtering does not work.** The API offers no region parameter for
  the search used, so results are global and are recorded as such rather than being quietly
  presented as local.

## Built with

subagents in an agent runtime (a frontier model for judgement, a cheaper one for harvesting), the YouTube Data API v3
for discovery and comments, Apify for bulk transcript harvesting, and a Slack integration
for the approval gate.
