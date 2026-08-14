# Worked example: a nine slide how-to carousel

**Shipped.** Published to two platforms on 13 August 2026, by hand, because the automation route
cannot post a multi-image carousel.

This is the strongest exhibit in the repo, because it shows a decision changed by research, a real
artefact, and an honest list of what was wrong with it.

## The decision that made it

The calendar entry was a guide to a thirty second test for a common hardware fault. Before building
it, a bulk research pass across forty sources found that this exact test is the **most saturated
topic in the space**: dozens of channels, millions of combined views, all the same.

The topic stayed. The angle moved, to a repair method that is genuinely useful, almost nobody covers
honestly, and that the tool's own developers publish a warning about.

**The tension was deliberate and was kept in the post.** The tool's developers say the method will
not fix the fault on its own and may make it worse, with no undo. The owner's judgement was that on
an old part already destined for the bin it is a cheap bet, so the post carries a dedicated warnings
slide and repeats the caveat in both captions. It leads with the honest limitation rather than
burying it.

## Why nine slides and not one poster

A five step guide on a single square would put six blocks of generated lettering on one image. That
is the image pipeline's most likely failure and it correlates the risk: one bad generation ruins the
whole post.

Nine slides isolates the risk to one slide at a time and lets each be proofed independently. See
[ADR-0001](../../docs/decisions/0001-carousel-over-single-poster.md).

## What is here

| File | What it is |
|---|---|
| `style-block.md` | The house style prompt, prepended to every slide generation. Palette, lettering rules, canvas rules, logo placement |
| `caption-facebook.txt` | The published caption, with a clickable link |
| `caption-instagram.txt` | The published caption, deliberately different |

The two captions differ for a functional reason, not a cosmetic one. **Instagram does not make
caption links tappable**, so that version tells the reader the address is on slide 5 and repeats it
as plain text. The whole reason slide 5 exists is that a painted URL cannot be tapped.

Both captions are deliberately tiny. The guide lives in the pictures.

## What was wrong with it, published anyway

Recorded at the time so they read as decisions rather than oversights.

**Shipped with known defects, on the owner's call:**

- One slide is missing the logo entirely. It was left rather than regenerated because that slide
  carries the web address, it was character perfect, and re-rolling risked a mangled link. A wrong
  address would send people to a copycat site, which is the one error that actually harms a reader.
- One slide's mascot lost part of its clothing, a known drift in the generator.

**Found later, in review:**

- **Two different heading typefaces** across nine slides, six using one and three using another.
  Nothing in the prompt named a typeface, so the generator chose per slide. Visible on the first two
  swipes.
- **Body alignment flips** to centred on two slides, with awkward ragging.
- **The logo and the step numeral were both assigned the top-left corner.** The style block reserves
  that corner for the logo; the step slides then place a large numeral "in the upper left". The
  generator resolved the collision by merging them, which is why one slide lost its logo. **That is
  a prompt design fault, not bad luck**, and it is the single most useful thing this example teaches.
- "Keep this layout identical across slides four to eight" **did not hold on any of the five**,
  because each slide prompt then described its own arrangement. A general instruction loses to a
  specific one.
- The prompt asks for hand lettering. **The generator ignored it and used real digital type**, which
  is why the spelling came out correct and the URL survived. The prompt was fighting the thing that
  was saving it.

## What changed as a result

The style block now names one heading style and one body style and repeats the instruction in every
slide prompt. Step numerals moved out of the logo's corner. Layout for a step series is specified
positionally and identically, varying only the illustration. The request for hand lettering was
dropped in favour of clean, even type.
""")
