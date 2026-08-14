# `content-editor`

**Tier:** reasoning
**Job:** Turn opportunities into calendar entries, and enforce the house rules.

## What it does

Runs twice: once to shape, once to rewrite whatever survives the critic.

**Every idea is stated first as the human question it answers**, in the plain words a customer would
use. An idea that cannot be written as a question is sent back.

## The rules that shape it

Chooses carousel or single poster using the error-isolation test from
[ADR-0001](../decisions/0001-carousel-over-single-poster.md).

Enforces the rules that would otherwise waste a whole build: catalog restrictions, one soft call to
action per week maximum, the correct voice for the series, no em dashes, and never inventing a
price or a specification.

**Writes angles, not finished copy.** Final wording lives in the package files, produced later by
existing tooling.

## How it fails

Drifting off catalog, off voice or off format. All three are cheap to check and expensive to miss,
because they are only visible once a poster has been generated.
