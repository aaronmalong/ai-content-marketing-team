# 0004. Drop one social platform as a trend source

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

The sweep was specified to harvest from several social platforms. One of them was tested for
programmatic access before being relied on.

## Considered Options

- Use it via unauthenticated access
- Use it via a third-party mirror
- Use browser automation with a logged-in session
- Drop it

## Decision Outcome

**Dropped.** Testing showed unauthenticated requests return HTTP 402, logged-out browsing hits
login walls inconsistently, and most public mirrors are dead or rate limited.

It is also the weakest platform for this particular audience, who are on other networks.

### Consequences

- Good: no effort spent on a fragile integration for a low-value source.
- Good: the decision is recorded with the actual status code, so it can be re-tested cheaply if the
  platform's access policy changes.
- Bad: any genuine signal unique to that platform is missed. Judged acceptable given the audience.
