# 02. What human marketing teams do, and what was borrowed

Before designing anything, the question was how real content marketing teams are actually
structured, on the theory that a hundred years of organisational practice beats inventing roles.

## What the sources agree on

Across published guidance the shape is consistent. Content marketing splits into three phases,
**strategy, creation and distribution**, with roles clustered under each: a marketing leader and a
data expert on strategy; a managing editor, subject expert, editor, designer and writer on creation;
a distribution strategist, an email marketer and a social media expert on distribution.

Two points recur and both shaped this build.

**Cover the functions, not the job titles.** Every source says one person routinely carries several
roles, and that headcount is the wrong unit. At solo stage the entire chart collapses into one
person doing all of it, which is exactly the situation here.

**Social teams add an explicit listening function.** Its job is spotting what an audience is asking
before it peaks, using free sources: search trend tools, a platform's own creative analytics,
autocomplete and community discussion. The cross-platform signal, where several sources move
together, is the one worth acting on.

## What was borrowed, and what was not

**Borrowed: the three phase split.** Intelligence, editorial and feedback map cleanly onto strategy,
creation and distribution, and gave the agent boundaries something better than intuition.

**Borrowed: the listening function as a first-class role.** It became `trend-scout`, and separating
it from judgement is what lets it run on a cheaper model.

**Borrowed: the managing editor and the editor as distinct roles.** One shapes and one attacks. In a
human team that separation exists because writers cannot see their own weak spots, which is
even more true of a language model reviewing its own output.

**Not borrowed: most of the chart.** No email marketer, because there is no list. No SEO specialist,
because these are social posts. No designer or writer agent, because tooling for both already
existed and rebuilding them would have violated the rule that this system chains what exists rather
than re-implementing it.

## The agent side

Guidance on multi-agent systems pointed the same way as the org chart research.

**Start with an orchestrator and subagents.** It handles the widest range of problems for the least
coordination overhead. More exotic topologies should wait until that one demonstrably struggles.

**Give every subagent an objective, an output format, tool guidance and clear task boundaries.**
Vague dispatches make subagents duplicate each other's work. This turned out to matter: the
harvester's dispatch specifies its single source, its fetch cap, its exact output path and an
explicit ban on interpretation.

**Scale the number of subagents to the task.** Early systems reportedly spawned dozens for simple
queries. The rule here is two or three harvesters for a weekly sweep, never more.

**Multi-agent systems burn roughly fifteen times the tokens of a chat.** Every agent has to earn its
file, which is the discipline behind [why there are five and not twelve](03-architecture.md).

## Sources

- [Column Five, how to build a content marketing team](https://www.columnfivemedia.com/how-to-build-content-marketing-team/)
- [Relato, content team roles](https://www.relato.com/blog/content-team-roles/)
- [ZoomInfo, essential marketing roles](https://pipeline.zoominfo.com/marketing/essential-marketing-roles)
- [Rival IQ, roles for a social team](https://www.rivaliq.com/blog/essential-roles-for-every-successful-social-media-team/)
- [Hootsuite, building a social media team](https://blog.hootsuite.com/social-media-team/)
- [Sprout Social, social listening](https://sproutsocial.com/insights/tiktok-social-listening/)
- [Anthropic, how we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, multi-agent coordination patterns](https://claude.com/blog/multi-agent-coordination-patterns)
