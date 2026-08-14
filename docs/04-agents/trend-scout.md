# `trend-scout`

**Tier:** harvest
**Job:** Harvest raw signal from one source. Write no interpretation.

## What it does

Two or three run in parallel, one source each.

**It collects three things**, in order of value: what creators actually say (transcripts, the main
data), what people are actually asking in their own words (comments, autocomplete), and what is
rising (titles, dates, view counts, the thinnest of the three).

## The rules that shape it

**No interpretation, at all.** No summary line, no key takeaway, no ranking, no verdict, no "this
suggests". If a sentence is not a fact from the source, it is deleted.

This is the constraint that makes a cheaper model safe here, and it mirrors a rule from an existing
research pipeline in the same setup. Interpretation is a strong model's job, on better evidence than
one harvester has alone.

**Every row carries a URL.** For a comment, a citation that can locate that exact comment again.

**Never invent a number.** Blank is correct when a source does not show one. No estimating, no
rounding a guess, no inferring from a neighbouring row.

**Dates as shown.** If the source says "3 weeks ago", that is what gets written, not a computed date
presented as metadata.

**Label every question by kind.** Comment, autocomplete, people-also-ask or video title. Only the
first three are a customer's own words.

## How it fails

Harvesting whatever is at the top of an index rather than what is on topic, because the bulk
transcript tool walks its index in file order. A topic-filtered index has to be built first.

Silently selecting a subset. Selecting is allowed; selecting without declaring the denominator is
not, because the next stage cannot tell a thin harvest from a filtered one.
