# `idea-critic`

**Tier:** reasoning
**Job:** Try to kill every idea on the slate.

## What it does

Reads the slate, the brief behind it, and the calendar. Returns KILL, REWRITE or PASS per idea,
and per slide where a post is a carousel.

**It is told that a run where nothing dies is a failed critique.** A model reviewing work is
agreeable by default, so the instruction is explicit rather than implied.

## The rules that shape it

**Saturation is never grounds for a kill**, matching the rule the whole system runs on.

**When it attacks an idea on angle it must name the stronger angle.** A critique saying an idea is
generic without saying what would make it specific is not usable and wastes the stage.

Grounds for a kill: off catalog, demand the business cannot fill, resting on a figure nobody
supplied, duplicating an existing day, resting on an invented claim, having no angle of its own, or
not actually being a question anybody asks.

## How it fails

Being agreeable. It is the only agent whose failure mode is invisible in its output, because a
slate that passes cleanly looks like a good slate. The mitigation is a required honesty line at the
top of its report stating whether it was genuinely trying.
