---
kind: chapter
title: The slowest part sets the pace
labels:
- ch:fit
---
The parts of work depend on one another, and the slowest part sets the pace. Speeding up what AI does well leaves the rest as the limit: review, coordination, the people who can steer agents, and the physical work. Beyond the team, someone must still decide, win approvals and carry each result through other organisations, and that executive work keeps its own pace.

{{entry the-slowest-link-caps-the-gain-and-moves-when-sped-up}}

{{entry coupled-work-collides}}

{{entry steering-agents-is-a-scarce-skill}}

{{entry producing-is-not-delivering}}

{{entry the-physical-world-is-automated-slowly}}

## Where the chapter stands

The slowest link caps the gain and moves when sped up: when AI speeds one step, review, coordination and the physical work become the limit, and automated review absorbs only part of it. Steering agents is measurably the same skill as leading people, but no study reports how many agents one person can steer before quality falls. Producing is not delivering: coding agents raised commits far more than releases, AI left meeting time unchanged where colleagues must agree, and an AI tool funded for 66 NHS trusts waited months on contracts and sign-offs; only where people can work alone does coordination shrink. The tests for whole processes are far off, and in the one side-by-side trial a newer model did not shrink the human share.

## Where the ideas come from

At the level of the economy, essential tasks that are never automated take a rising share of spending and cap growth [@baumol1967macroeconomics; @aghion2019artificial]. A recent calibration finds that weak links slow the predicted growth explosion, though growth still accelerates and can explode [@jones2026past]. The strongest counter from growth theory is @davidson2021could. He grants that one essential task that cannot be automated will in the end bottleneck growth, but a cap on the long-run rate does not stop a boom before it binds: growth can exceed 30% a year until spending on the human tasks becomes a large share of output, and if a growing share of the remaining tasks is automated each year, growth can keep accelerating without full automation. In his Cobb-Douglas version, where human work is essential but not a strong complement, growth can rise without bound once the human share of goods and research production falls below about a quarter. The cap in this chapter therefore holds where the parts of the work are poor substitutes and the human share stops shrinking; Davidson still puts more than a one-in-ten chance on explosive growth this century. With output the product of task qualities [@kremer1993o], automating some tasks frees the worker's time for the rest and raises their quality, so better machines can raise labour income under partial automation; but full automation, which avoids sharing surplus with the worker, can pay even when machines are worse than people [@gans2026o]. The evidence at the level of the task points the other way, and it is strong. In a controlled experiment, developers with an AI pair programmer finished a standard task 55.8% faster than those without [@peng2023impact], and about 80% of United States workers have at least a tenth of their tasks exposed to language models, 19% at least half [@eloundou2023gpts]. This chapter takes speed-ups of that size as given; its question is how much of them survives in the whole chain. The speed-up cap is Amdahl's law [@amdahl1967validity]. Its counterpart, Gustafson's law, notes that the cap binds on the time to finish a fixed task rather than on total output [@gustafson1988reevaluating], unless every unit of output needs human time. Coordination cost from task dependencies is a classic of software engineering [@brooks1995mythical; @cataldo2006identification]. Recent multi-agent experiments confirm it: at the same compute budget, adding agents helped greatly on tasks that split into independent parts and hurt badly on sequential planning [@kim2025towards], and multi-agent systems use about fifteen times the tokens of a chat, nearly four times those of a single agent [@anthropic2025we].

That perception and movement are harder for machines than reasoning is Moravec's paradox [@moravec1988mind]. Robot foundation models promise to speed up the physical side [@team2025gemini], but even optimistic forecasts of an industrial explosion expect the first robot doublings to take about a year each [@davidson2025industrial].
