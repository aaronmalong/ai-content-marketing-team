# 0003. One approval gate, at the end

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

The pipeline was first designed with two human gates: one after analysis to choose which
opportunities proceeded, and one after the slate was built. The precedent system it was modelled on
uses exactly two gates.

The owner runs the business alone and is time-poor. Two gates means two interruptions and two
context switches for one weekly output.

## Considered Options

- Two gates, steering mid-run
- One gate at the end, reviewing a finished slate
- No gate, fully autonomous

## Decision Outcome

**One gate, at the end.** The owner reviews a finished slate with its evidence and the
critique attached, then approves, cuts or redirects.

His own framing: he manages one agent, and that agent manages the workers. He never talks to a
subagent.

One exception is retained. If a run turns up something that changes direction rather than filling a
week, for example a new content pillar or a topic requiring stock he does not hold, the orchestrator
stops and asks rather than deciding alone.

### Consequences

- Good: one interruption per week instead of two.
- Good: the owner judges a complete artefact rather than an intermediate one, and the critique is
  attached so he sees what was attacked.
- Bad: a run can spend effort on a direction he would have cut at the earlier gate. This happened on
  the first real run, where two agent runs were spent on a post blocked by a missing figure.
- Mitigation added afterwards: a stage 0 input check before dispatching. See ADR-0010.
