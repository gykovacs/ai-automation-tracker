---
id: what-ai-builds-must-be-maintained
title: What AI builds must be maintained
source: structural
---
Code, documents, data pipelines and automated workflows have to be kept working as everything around them changes. AI makes such artefacts faster than people can understand them, and systems built on learned models carry hidden dependencies that are costly to untangle. So the stock of things to maintain grows with AI activity, and maintenance falls to people who understand what was built.

## Example

Open-source projects that adopted the Cursor coding agent wrote three to five times more code in their first month, but the gain faded after two months, while static-analysis warnings rose by 30% and code complexity by 41% and stayed up, slowing later work [@he2025speed].

A year of field data shows what kind of work the agents leave behind. In 182 open-source repositories followed from May 2025 to May 2026, code written by coding agents needed about as much maintenance overall as code written by people, but its rate of corrective maintenance was 46% higher and its rate of bug fixes 45% higher, and it brought in more security weaknesses [@xia2026these].

## Tests

1. **untested** † In a randomised trial, AI-built code or workflows need no more human maintenance hours per year than human-built equivalents. This is measured by later developers' time and defect rates over at least 12 months.
   - Basis: Untested: the one randomised trial (borg2025echoes) found no significant difference in later developers' time or quality, but for one small feature in one session, against the 12 months the test asks; earlier marked partly met on that short-horizon proxy. Observational year-long data show similar total but 46% more corrective maintenance (xia2026these); agent lines were not changed sooner (rahman2026will); warnings and complexity rose after Cursor adoption (he2025speed).
   - Sources: @borg2025echoes, @he2025speed, @xia2026these, @rahman2026will
2. **untested** † AI agents maintain AI-built systems unattended for a year, through dependency updates and requirement changes, with incident rates no higher than human-maintained controls.
   - Basis: No study follows agents maintaining systems unattended for a year against human-maintained controls. Proxies point against: on SWE-CI, which replays real histories of about 233 days and 71 commits, most of 20 models have a zero-regression rate below 0.25 and only two exceed 0.5 (Chen et al., Obs. 3, p. 7), and all score below the human code on the maintainability index (Obs. 5, p. 8); the best model solves 25% of release-sized SWE-EVO tasks (Le et al., p. 1); 45.1% of merged agent PRs needed human changes, a single-change proxy (Watanabe et al.).
   - Sources: @watanabe2026use, @chen2026swe, @le2025swe

## Research so far

Measured in commits, the speed gain in the example was 55% in the first month and 15% in the second [@he2025speed].

But the one randomised test found no maintenance penalty. In a preregistered two-phase study with 151 developers, the 75 who completed the randomised second phase (of 225 assigned), evolving code written with or without AI assistance, showed no significant difference in time or quality, for one feature in a small application; the trial could rule out only large effects [@borg2025echoes]. Agent-written pull requests are mostly accepted: 83.8% of 567 were merged, but 45.1% of those needed human changes first [@watanabe2026use]. In another sample than the example's, agent-written lines were not changed sooner than human ones [@rahman2026will]. On a benchmark that replays real development histories of about 233 days and 71 commits, most of 20 models avoided any regression in fewer than a quarter of tasks, only two in more than half, and all wrote less maintainable code than the human developers [@chen2026swe]; on release-sized changes the best model solved 25% [@le2025swe].

How far from the criterion: the first criterion is untested. The trial points towards it for a small feature in one session, but the test asks for at least 12 months, and no randomised trial runs that long. Field data on whole projects point the other way, though a year of observational data finds total maintenance similar and more of it corrective [@xia2026these]. The second criterion is untested; on replayed histories, a proxy, most agents introduce regressions [@chen2026swe]. The strongest counter is Borg et al.; the strongest support is the persistence of complexity in @he2025speed.
