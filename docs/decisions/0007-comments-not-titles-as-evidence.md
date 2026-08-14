# 0007. Comments are evidence, video titles are not

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

The human test asks whether a real person is stuck on something, so the harvester was told to
collect the wording of real questions.

Its first run had no browser and no API access, so it fell back to web search and returned a
questions table containing **thirty-five video titles and zero real questions.**

Titles are written by creators to rank in search. They record what creators believe will perform,
not what a buyer is stuck on. Passing them off as customer wording would have failed the human test
invisibly, because the table would have looked full.

## Considered Options

- Accept titles as a proxy for questions
- Scrape comments and autocomplete through browser automation
- Use the platform's official API for comments

## Decision Outcome

**The official API, using its comment endpoint.** Comments give the customer's own words with
like counts and stable identifiers, so any quote can be found again.

Every harvested question is now **labelled by kind**: comment, autocomplete, people-also-ask or
video title. The analyst weighs them accordingly and must declare the human test **unproven** when
the only evidence is titles.

### Consequences

- Good: the ratio inverted immediately, from zero comments and thirty-five titles to thirty-two
  comments and three titles.
- Good: quotes keep their typos, which is the point. A real question reads like a real person.
- Good: search calls are the scarce quota, comments are nearly free, so the good data is also the
  cheap data.
- Bad: comments skew toward the argumentative and the recently active, so they show which decisions
  paralyse people rather than what a representative buyer thinks.
