# Decision records

Architecture decision records in [MADR](https://adr.github.io/madr/) format. Numbered
sequentially, named `nnnn-title.md`.

**They are append-only.** A decision that gets reversed does not get edited. It gets a new record
that supersedes it and links back, because the value of the log is that it shows what was believed
at the time and why that turned out to be wrong.

| # | Decision |
|---|---|
| [0001](0001-carousel-over-single-poster.md) | Use a carousel when content has more than three points |
| [0002](0002-in-process-subagents-not-separate-panes.md) | Use in-process subagents, not separate terminal sessions |
| [0003](0003-one-gate-not-two.md) | One approval gate, at the end |
| [0004](0004-reject-a-platform-as-a-source.md) | Drop one social platform as a trend source |
| [0005](0005-agents-may-revise-their-own-prompts.md) | The system may revise its own prompts without asking |
| [0006](0006-saturation-forces-a-new-angle-rather-than-a-veto.md) | Saturation forces a new angle, it never kills an idea |
| [0007](0007-comments-not-titles-as-evidence.md) | Comments are evidence, video titles are not |
| 0008 | *Withdrawn before publication. See below.* |
| [0009](0009-transcripts-are-the-main-data.md) | Transcripts are the main data, metadata is supporting |
| [0010](0010-check-inputs-and-duplicates-before-dispatching.md) | Check duplicates and inputs before dispatching any agent |

## The gap at 0008

0008 recorded a decision about how the pipeline separates evidence from framing. It was withdrawn
before this repository was published, because describing the situation that prompted it would have
disclosed business positioning that is not mine to publish.

**The number is left vacant rather than reused**, so the sequence keeps meaning what it says. The
underlying engineering rule survives and is documented without it: the analyst is asked for the
honest verdict on the merits and never for a conclusion, and framing belongs to a later stage. See
[the architecture](../03-architecture.md) and [the workflow](../05-workflow.md).

## The two that matter most

If you read only two, read **0006** and **0007**.

0006 is the founding rule of the whole system and it was wrong in its first version. Saturation was
originally a veto, which sounds sensible and quietly rejects every topic worth covering.

0007 is the one that would have poisoned the output invisibly. The evidence table looked full while
containing nothing a real customer had actually said.
