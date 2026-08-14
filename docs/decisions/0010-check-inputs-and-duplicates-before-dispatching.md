# 0010. Check duplicates and inputs before dispatching any agent

- Status: Accepted on 2026-08-14
- Date: 2026-08-14

## Context and Problem Statement

On the first full run, two problems surfaced late that were both visible at the start.

The topic was substantially a duplicate of a post already planned three days later. The analyst
found it, but only because it happened to read the calendar.

The post also depended on a figure only the owner could supply, and nobody checked before the editor
and the critic had both run. Two agent runs were spent producing a slate that could not ship.

## Considered Options

- Accept it, since the critique produced was still useful
- Add a validation agent
- Add a cheap check to the orchestrator before dispatch

## Decision Outcome

**A stage 0 in the orchestrator, costing two file reads.** Before dispatching anything: read the
calendar files and check for a duplicate topic, and check that the inputs the post needs actually
exist.

If a required input is missing, either stop at the gate straight after the analyst or continue
deliberately, knowing the slate is a draft. The point is to know it at the start rather than
discover it at the end.

### Consequences

- Good: two file reads replace two agent runs.
- Good: the duplicate becomes a planning decision raised at the gate rather than an accident.
- Bad: it will occasionally stop a run that would have been worth doing anyway, since the critique
  on the blocked post was genuinely valuable despite the post being unshippable.
