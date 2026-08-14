# 0005. The system may revise its own prompts without asking

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

After each run there is a retro: what the sweep missed, which agent was weak, what the
critique caught late. The precedent system this was modelled on ends its retro with suggestions and
explicitly never edits its own definitions.

That is safe but slow. It means every improvement waits on the owner, who is the bottleneck the
system exists to relieve.

## Considered Options

- Suggestions only, owner applies them
- The system applies its own fixes, logged
- The system applies fixes silently

## Decision Outcome

**The system applies actionable fixes directly to the agent definitions and the orchestrator,
then logs each change with its reason in a dated changelog.** The owner reads the changelog when he
wants to and does not approve entries.

Four things still require asking: changing the content pillars, changing either of the two rules
that define the brand, anything that spends money or commits stock, and anything creating demand the
business cannot fill.

### Consequences

- Good: the system improves every week without consuming the owner's attention.
- Good: the changelog makes the drift auditable after the fact, so a bad change is findable.
- Bad: a deliberate departure from the precedent system, which creates an inconsistency between two
  pipelines in the same business. Recorded here so it reads as intentional.
- Bad: a self-modifying prompt could drift somewhere unintended across many runs. The changelog is
  the only control, and it depends on the entries being honest.
