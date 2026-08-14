# Changelog

All notable changes to this system are recorded here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versioning follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Patch for prompt tuning, minor for a new agent or pipeline stage, major for a restructure.

---

## [0.2.0] - 2026-08-14

First end-to-end run of the full pipeline, unattended, overnight. The three judgement agents
executed for the first time.

### Added

- **Stage 0 to the orchestrator**: check both calendar files for a duplicate topic, and check
  that the inputs a post needs actually exist, both before dispatching anything. The first run
  spent two agent runs on a post that could not ship because a required figure was missing, and
  found a duplicate topic by luck at stage 2 rather than by design at stage 0.
- **Separation of evidence from framing.** The analyst is asked for the honest verdict on the
  merits and nothing else. Any framing decision belongs to the editor, one stage later, so the
  adversarial stage can check the framing against an evidence base that was never told what
  answer to reach.
- **Topic-filtered index** guidance in the harvester. The bulk transcript tool walks its index
  in file order, so passing the full index transcribes whatever happens to be at the top rather
  than what is on topic.

### Changed

- Transcripts are now the harvester's **main** output, with metadata and comments supporting.
  An angle proposed without reading what existing coverage actually argues is a guess. See
  [ADR-0009](docs/decisions/0009-transcripts-are-the-main-data.md).

### Fixed

- The no-em-dash rule now appears in **all five** agent definitions, not just the editor. The
  harvester had written one into its own output heading.

---

## [0.1.0] - 2026-08-13

Initial build. Five agents plus an orchestrator skill, the first subagents in this setup.

### Added

- `trend-scout` (harvest tier), `market-analyst`, `content-editor`, `idea-critic` and
  `performance-analyst` (all the reasoning tier), plus the orchestrator skill that chains them.
- The four-part **human test** as the filter that decides what gets made.
- An **evidence folder per run**, so any calendar entry can be traced back to the question that
  justified it.
- A **performance ledger** fed by screenshots, since the platform's analytics cannot be read
  programmatically.

### Changed

- **Saturation stopped being a veto.** A topic being covered to death is now an instruction to
  find a better angle rather than a reason to drop the idea. See
  [ADR-0006](docs/decisions/0006-saturation-forces-a-new-angle-rather-than-a-veto.md).
- **Two approval gates collapsed to one**, at the end. The owner reviews a finished slate rather
  than steering mid-run. See [ADR-0003](docs/decisions/0003-one-gate-not-two.md).
- Evidence for the human test moved from **video titles to comments** after the first harvest
  returned thirty-five titles and zero real questions. See
  [ADR-0007](docs/decisions/0007-comments-not-titles-as-evidence.md).

### Rejected

- A third-party social scraper, evaluated and held. It offered comment data but needed a
  session credential tied to a real account, had live bot-detection problems its own README
  recommended residential proxies for, and had no country filter, so it did not replace the
  official source it would have sat beside.
- One social platform dropped as a source entirely after testing showed unauthenticated access
  returns HTTP 402 and logged-out browsing hits login walls inconsistently. See
  [ADR-0004](docs/decisions/0004-reject-a-platform-as-a-source.md).
