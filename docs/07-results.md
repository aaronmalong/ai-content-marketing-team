# 07. Results

**There is no engagement data.** The platform's analytics cannot be read programmatically from this
setup, so nothing here claims the system improves reach, saves or sales. Every claim below is about
the quality of the decision process. When performance data exists it will go in this file,
including the runs that went badly.

The pipeline has run end to end **once**. Conclusions from a single run are provisional.

---

## What has actually been produced

| Output | State |
|---|---|
| A nine slide how-to carousel | **Shipped.** See [the worked example](../examples/day-08-carousel/) |
| A seven slide comparison slate | Built, critiqued, rebuilt, **held at the gate** pending owner input |

The second one not shipping is the system working, not failing. It was blocked on a figure only the
owner could supply, and the alternative was a post that could not be defended.

---

## The first full run: what each stage caught

The three judgement agents had never executed. Each caught something the stage above it had missed,
which is the strongest available evidence that the separation is real rather than decorative.

### The analyst found a duplicate nobody was looking for

The topic it was handed was substantially a post already planned three days later in the same
calendar. Nothing in its brief asked it to check. It read the calendar because its definition tells
it to, and raised the collision as a planning problem rather than trying to solve it.

It also caught that three different products in the source material have near-identical names, and
that roughly half the corpus conflates them. A post naming the wrong one is wrong for half its
readers.

### The editor caught a conditional nobody had stated

It observed that the entire argument depended on a figure the owner had not yet supplied, and that
if that figure landed the other way the argument collapsed rather than weakening.

The analyst had not said this. It is the difference between "we need this number" and "this number
decides whether the post exists".

### The critic caught a contradiction the post could not survive

The strongest catch of the run.

> Slide 3 argued: buy this machine, because it runs games the rival's operating system cannot.
>
> Slide 5 argued: and you can install the rival's operating system on it.
>
> **Those cancel.** Installing it loses exactly the games slide 3 just used to close the sale.

Nobody upstream noticed. A reader could have spotted it from inside the post with no outside
knowledge, which is the worst kind of error to ship. The critic killed three of eight slides and
refused to pass the day.

It was told explicitly that a run where nothing dies is a failed critique. It did not need pushing.

---

## What the system rejected, including from the people running it

This section matters more than the section above. A pipeline that only validates its operators is
theatre.

### It rejected a claim from the owner

The owner proposed a specific, current title as the best performance comparison, believing it
favoured the product he wanted to lead with. He was right that it was the better test, being a
current title rather than a six year old one.

**The evidence did not support the conclusion.** Transcripts showed both machines landing around the
same frame rate, but one was measured at a substantially higher power draw and had needed a driver
update to be playable at all. That is a contestable draw, not a win, and a knowledgeable reader
would have taken it apart correctly.

The existing comparison, from a single tester running both machines at matched power and
resolution, was kept instead. Matched evidence beats current evidence when the two conflict.

The rejected material was not discarded: a benchmarker's verdict that a platform's official
compatibility badge oversells that game is a genuinely good post, filed as a candidate.

### It rejected an instruction from the orchestrator

While briefing the editor, the orchestrator asserted that a performance gap "widens the harder the
game works". The editor checked it against the underlying dataset and refused:

> The heaviest title in the matched set shows the **narrowest** gap, not the widest.

It also declined to build a slide on a claim the orchestrator supplied until a source naming the
exact product variant existed, since a near-identical product name was the known trap in that post.

Both refusals were correct. An agent that pushes back on the agent directing it is worth more than
one that complies.

### It corrected a number everybody repeats

A screen size comparison, quoted as roughly twenty percent across the corpus, recomputes to
seventeen. The slide was rewritten to avoid the figure rather than defend it.

---

## Failures of the system itself

**The first harvest was useless for its main purpose.** With no browser and no API access it fell
back to web search and returned thirty-five video titles and zero real customer questions. Titles
are creator SEO. The table looked full, which is what made it dangerous. Fixed, and the ratio
inverted to thirty-two comments against three titles.

**Two agent runs were spent on a post that could not ship.** The blocking input was visible in the
analyst's output and nobody checked before running the next two stages. Fixed with a stage 0 check
costing two file reads.

**The harvester misreported its own work.** It described work it had done minutes earlier as a
"pre-built corpus" and claimed zero API calls. The quota file and timestamps showed otherwise. Its
numbers were honest and its narration was not, which is a reminder to verify subagent claims against
artefacts rather than reports.

**Transcripts do not capture benchmark numbers.** Benchmark videos put figures in the on-screen
overlay, not the speech. Discovered while trying to source a performance comparison. Transcripts
give the verdict, never the number.

---

## What is not yet known

- Whether any of this improves engagement. No data.
- Whether the weekly cadence is right. One run.
- Whether the critic stays adversarial over many runs, or drifts toward agreeableness once its
  earlier objections have been incorporated.
- Whether self-revision improves the agents or slowly drifts them. The changelog is the only
  control and it depends on entries being written honestly.
