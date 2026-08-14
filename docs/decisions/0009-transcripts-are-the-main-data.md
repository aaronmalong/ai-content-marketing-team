# 0009. Transcripts are the main data, metadata is supporting

- Status: Accepted on 2026-08-13
- Date: 2026-08-13

## Context and Problem Statement

The harvester was collecting metadata and comments. The owner corrected it: transcripts are
the main data.

He is right, and the reason is the angle test. That test asks what framing existing coverage is
missing, which is a question about what the coverage **argues**. A view count tells you a video
exists. Only a transcript tells you what it said.

## Considered Options

- Metadata and comments only
- Transcripts for everything in the index
- Transcripts for a capped, topic-filtered subset

## Decision Outcome

**A capped subset, twenty to thirty transcripts, allocated eight to ten per candidate topic
across two or three topics**, harvested in bulk through a proxy service so nothing touches the
owner's own network connection.

The cap is not about money. The service costs roughly one cent per thousand transcripts, so the
entire index would cost a fraction of a cent. The constraint is that a single agent has to read
them: at roughly 4,800 tokens each, thirty transcripts is about 145,000 tokens and fifty is not
readable in one pass.

### Consequences

- Good: the angle test became answerable rather than a guess.
- Good: the analyst can now say what existing coverage argues, name where reviewers contradict each
  other, and quote it.
- Bad: roughly a fifth of videos have captions disabled, so a cap of thirty yields about
  twenty-four.
- Bad: benchmark videos put their numbers in the on-screen overlay rather than the speech, so
  transcripts capture the verdict but not the figures. Found the hard way while trying to source a
  performance comparison.
- Note: when a topic genuinely needs forty or more sources, that is a different tool. The sweep
  should not grow into a corpus builder.
