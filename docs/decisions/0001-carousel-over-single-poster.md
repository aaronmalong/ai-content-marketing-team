# 0001. Use a carousel when content has more than three points

- Status: Accepted on 2026-08-12
- Date: 2026-08-12

## Context and Problem Statement

The image pipeline generates posters from text prompts. Generated lettering is its weakest
point by a wide margin: headlines, list items and any web address have to be proofed character by
character before a poster can be used.

A five step guide was drafted as a single square. That put six separate blocks of generated
lettering on one image, which meant one bad generation wasted the whole poster and any error was
correlated across the entire post.

## Considered Options

- One square poster with all the content on it
- A carousel, one idea per slide
- Split into several posts across several days

## Decision Outcome

**A carousel, six to eight slides, whenever the content is a sequence or a comparison with more
than three points.** One heading and one short paragraph per slide.

The reasoning is error isolation rather than aesthetics. Sparse lettering per image means a bad
generation costs one slide instead of the whole post, and each slide can be proofed
independently.

### Consequences

- Good: generation errors are contained to a single slide and are cheap to re-roll.
- Good: the reader controls pacing, which matters when a post asks them to follow steps.
- Bad: the platform's automation cannot post a multi-image carousel at all, so every carousel is
  published by hand.
- Bad: style drift accumulates across a long generation run, so slide eight looks less like slide
  one. Mitigated by re-attaching reference images every three slides, and by preferring six to
  eight slides over nine or ten.
