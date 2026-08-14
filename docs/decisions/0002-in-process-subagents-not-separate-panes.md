# 0002. Use in-process subagents, not separate terminal sessions

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

Work could be fanned out either to in-process subagents inside one session, or to separate
agent sessions running in their own terminal panes, which offer durability and can cross a tool or
harness boundary.

## Considered Options

- In-process subagents
- Separate terminal panes per worker
- A mix, decided per task

## Decision Outcome

**In-process subagents for all of it.** Panes are reserved for crossing a capability boundary
that a subagent genuinely cannot cross, and nothing in this pipeline does.

An existing internal design note put it well: do not spend a pane on something a subagent does for
free.

### Consequences

- Good: no orchestration infrastructure, no pane lifecycle to manage, no polling loop.
- Good: the parent receives structured results directly rather than scraping terminal output.
- Bad: no durability. If the parent session dies mid-run, the run dies with it.
- Bad: the parent blocks on sequential stages, which is acceptable here because each stage reads
  the previous stage's file.
