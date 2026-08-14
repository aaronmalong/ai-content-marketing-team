# `market-analyst`

**Tier:** reasoning
**Job:** Decide which questions deserve a post, and what angle differentiates them.

## What it does

Reads every signal file, the transcripts, the governing rules and the existing calendar. Produces
a ranked brief where every claim cites a source.

**It is asked for the honest verdict on the merits**, never for a conclusion. Framing is a
later stage's job, so this stage's read of the evidence stays clean.

## The rules that shape it

Applies three tests: the human test, the authority test, and the angle test.

**The angle test must be answered from transcripts.** How covered a topic is means what the coverage
argues, not how many videos exist. An angle proposed without reading one is a guess, and the agent
is required to say the angle is unproven instead of inventing one.

**Weighs evidence by kind.** A comment with likes outweighs ten video titles. If the only evidence
is titles, the human test is marked unproven rather than passed.

**Never invents a price, a specification or a figure.** Anything needing a real number becomes a
flagged gap.

## How it fails

Proposing an angle that is not actually different from what the sources already say. This is the
failure mode that replaced the old one when saturation stopped being a veto, and it is caught by
requiring the agent to state what existing coverage argues before naming the gap.
