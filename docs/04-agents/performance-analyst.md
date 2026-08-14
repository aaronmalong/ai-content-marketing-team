# `performance-analyst`

**Tier:** reasoning
**Job:** Read results honestly, or say there are none.

## What it does

Two jobs. First, transcribe figures from screenshots into a ledger, because the platform's
analytics cannot be read programmatically. Second, report what performed.

Runs only when there is new data, and is skipped silently otherwise.

## The rules that shape it

**Only legible figures are copied.** Anything cropped, blurred or covered is left empty with a
note naming what was unreadable.

**Abbreviated figures are recorded exactly as shown**, never expanded into a precision the source
did not have.

**Never estimates a missing number** from a neighbour, a ratio or a similar post.

**Reports saves and shares ahead of likes**, because a save means somebody intends to act later.

**Says "insufficient data" and stops** below roughly eight rows. A confident pattern read off four
posts is worse than no analysis, because it steers a month of content wrongly.

## How it fails

Reading a pattern into numbers that are not there. This is the one stage where a fabrication would
be invisible, since a plausible trend line looks exactly like a real one.
