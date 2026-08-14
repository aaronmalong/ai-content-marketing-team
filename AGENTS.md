# AGENTS.md

Conventions for any coding agent working in this repository.

`README.md` is for humans arriving cold. This file is the working contract.

## What this repo is

A **public case study** of a private system. The system itself runs against a business's
Obsidian vault and a private ops repository, neither of which are here. What is here is the
architecture, the reasoning, the sanitised agent definitions and worked examples.

Nothing in this repo executes anything. There is no build, no test suite and no runtime. Treat
it as documentation with one script.

## The one rule that matters

**This repo is public and it is generated from private business work.** Before anything is
committed:

```bash
python3 scripts/check_redaction.py
```

It exits non-zero on a hit. It checks for local currency amounts, margin language, phone
numbers, private vault paths, the private repo name, the token-handling directory, the
competitor price cache, and credential shapes.

**It is not sufficient on its own.** It matches shapes, not meaning. A supplier's name or a
margin written out in prose will pass it cleanly. Read the diff by hand.

If a line must legitimately contain a pattern the checker rejects, because it is explaining the
rule itself, mark that line with `redaction-allow`.

### Never publish

Local prices, margins, supplier or customer names, phone numbers, messaging content, customer
photos, anything from the token-handling directory, any credential. Engagement figures are
business data: prefer relative statements over absolute ones unless the owner has explicitly
said otherwise.

### Safe to publish

Method, architecture, prompt design, decisions and their reasoning, and anything already
published to a public social account.

## Writing conventions

- **No em dashes anywhere.** Standing rule from the owner. Use commas, semicolons, "so",
  "because", or separate sentences. This applies to prose, headings and generated output.
- Write plainly. This documents a real system with real failures in it, so describe the failures
  as plainly as the successes. A case study that only records wins reads as marketing.
- **Never state a result the system has not produced.** There is no engagement data. Claims are
  about decision quality, never about measured performance.
- Prefer a real quote with its source over a paraphrase. The system's own rules require every
  claim to trace to evidence; the documentation of it should hold the same standard.

## Structure conventions

- `docs/decisions/` holds ADRs in **MADR** format, named `nnnn-title.md`, numbered sequentially.
  They are **append-only**. A reversed decision gets a **new** record that supersedes the old
  one and links to it. Never edit an accepted record, because the point of the log is that it
  shows what was believed at the time.
- `CHANGELOG.md` follows Keep a Changelog with semantic versioning. Patch for prompt tuning,
  minor for a new agent or pipeline stage, major for a restructure.
- Diagrams are **mermaid in markdown**, which GitHub renders natively. Do not add image assets;
  they go stale and cannot be diffed.
- `agents/` mirrors the real agent definitions with private paths replaced by placeholders such
  as `<vault>`. Keep them faithful otherwise, since a sanitised prompt that no longer reflects
  the running one is worse than no prompt at all.

## When you change the system this documents

Update three things in the same commit, or the repo drifts from reality:

1. The relevant page under `docs/`
2. `CHANGELOG.md`
3. A **new** ADR, if a recorded decision changed

## Do not

- Do not publish this repo or change its visibility. That is the owner's decision, taken after
  reading the diff himself.
- Do not add a build system, CI, or dependencies. One standard-library script is the whole
  toolchain and it should stay that way.
- Do not soften the limitations section in the README. It is the most credible part of it.
