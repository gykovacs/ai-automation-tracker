# Introduction

AI is changing work.
It takes over some tasks, reshapes jobs and firms, and leaves other work to people, sometimes more of it than before.
How the change goes will depend on choices by firms, regulators, workers and users, and those choices need an honest picture of where things stand.
Today that picture comes mostly from those who build and sell AI, who need their claims believed (Chapter [11](11-trust-must-be-earned-outside-the.md)), and from scenarios that start from a premise this atlas questions.
This atlas maps how AI changes work, one claim at a time: where AI takes the work over, where people stay, and where AI makes people more needed.
For each claim it says what would show the way open for AI and where the evidence stood in December 2026.
The companion site follows the same questions as the evidence comes in, together with measured series of how fast the change runs.

A prominent view of AI and work is one of takeover.
In its strongest form, every task, decision-making included, can be done with finite compute, compute grows without bound, wages are capped at the compute cost of replicating a worker, and labour’s share of income goes to zero ([Restrepo, 2025](https://www.nber.org/papers/w34423)).
If the complexity of tasks is bounded, artificial general intelligence automates everything ([Korinek and Suh, 2024](https://arxiv.org/abs/2403.12107)); growth could become explosive once AI labour accumulates like capital ([Davidson, 2021](https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/); [Erdil and Besiroglu, 2023](https://arxiv.org/abs/2309.11690); [Trammell and Korinek, 2026](https://doi.org/10.1146/annurev-economics-051624-061002)); at the level of society, the economy, culture and the state may gradually stop needing humans ([Kulveit et al., 2025](https://arxiv.org/abs/2501.16946)); and if AI automates AI research itself, progress may accelerate from there ([Aschenbrenner, 2024](https://situational-awareness.ai/); [Kokotajlo et al., 2025](https://ai-2027.com/); [Eth and Davidson, 2025](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion)).
The evidence seems to agree.
Frontier models win or tie against industry experts on a large share of professional deliverables ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).
The length of software tasks agents complete half the time doubled about every seven months from 2019, and in 2026 about every 3.6 months, to about 40 hours ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499); [Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
On real paid freelance projects, the share that agents completed in full rose from 2.5% to 52.92% for the best model on the leaderboard in December 2026 ([Mazeika et al., 2025](https://arxiv.org/abs/2510.26787); [Scale AI, 2026](https://labs.scale.com/leaderboard/rli)).
A machine-checked proof of the Riemann hypothesis was found with Claude ([Alpöge, 2026](https://alpo.ge/remark.pdf)).
This atlas does not rest on a ceiling for capability, and its main reasons do not depend on one.

Not all of these works assume the same.
Some allow new tasks that reinstate human work ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1257/jep.33.2.3)), work kept human by social choice ([Korinek and Suh, 2024](https://arxiv.org/abs/2403.12107)), or bottlenecks, regulation and preferences that slow the explosion ([Erdil and Besiroglu, 2023](https://arxiv.org/abs/2309.11690)).
But the scenarios that end in full automation share a premise: the work to be done is a set of tasks with a target fixed in advance, each task falls once capability crosses its threshold, and the limits fall one at a time.
This atlas questions that premise rather than the arithmetic built on it.
Its main hypothesis is that work runs without people only if it overcomes every limit that applies to it at once, and that AI activity raises many of these limits even as AI capability lowers others.

The atlas records where AI takes over as carefully as where it does not.
Its hypothesis, which gives it its title, is that full automation of most of what firms and people do is held back not by one decisive limit but by several at once; that several of these limits do not fall as capability rises; and that people therefore keep a role in the work: someone has to check.
Some limits secure that role at the edge of the work: setting its purpose, answering for it and owning it.
The strongest takeover models also leave that role to people, as owners and as those whose wants the economy serves, so on it this atlas and they agree.
The disagreement is whether people stay inside the daily work.
That rests on checking, wherever no independent test exists, and on limits that are less certain, such as the human in the loop and the single pool of attention.
The atlas does not claim that capability will stall, that any single limit settles the question, or that the limits are already proven.
Nor does it claim that jobs, pay or the number of people needed are safe: the limits protect a human role more surely than they protect its size or its pay (Chapter [22](22-what-being-needed-is-worth.md)), and parts of the atlas record work that AI is already taking over.

The evidence is less settled than it looks.
What is visible is mostly the part where AI does well: benchmarks are frozen, people hand AI the easy cases, and human steering happens out of sight.
Many pull requests that pass an automated benchmark grader would not be merged by maintainers ([METR, 2026](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)); on the freelance projects above, a calibrated AI judge overstated the newest agents’ success two- to threefold compared with human judges ([Center for AI Safety, 2026](https://safe.ai/blog/significant-increase-in-digital-labor-automation)); and in a randomised trial, experienced developers were slower with AI while believing they were faster ([Becker et al., 2025](https://arxiv.org/abs/2507.09089)).
The claims also come from interested parties, who publish their best results ([Singh et al., 2025](https://arxiv.org/abs/2504.20879)).
Yet where outside bodies graded the results, frontier claims have mostly held in direction, though often for a costlier or unreleased version ([Chollet, 2024](https://arcprize.org/blog/oai-o3-pub-breakthrough); [Google DeepMind, 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)).
The labour-market evidence is mixed.
Effects on pay and hours are close to zero in AI-exposed occupations in Denmark ([Humlum and Vestergaard, 2025](https://doi.org/10.2139/ssrn.5219933)), and US employment shows no economy-wide disruption ([Gimbel et al., 2025](https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs)), while employment of young workers in exposed occupations has fallen behind ([Brynjolfsson et al., 2025](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine); [Bhardwaj, 2026](https://arxiv.org/abs/2612.08082)).
Most firms use AI, but few use it deeply ([Ferrando et al., 2026](https://doi.org/10.2866/6856108)).
Small effects fit slow adoption as well as they fit the argument of this atlas.
This atlas was researched and drafted with Claude, a model made by Anthropic.
Some of its evidence was written by Anthropic or its staff, among it a study of Anthropic’s own employees, its filed accounts, reports on its models and the machine-checked proof of the Riemann hypothesis found with Claude.
Anthropic has an interest in how capable its models are believed to be; wherever such a source bears on a test, the text names it.

The atlas is ordered by six questions that any piece of work must answer before it can run without people. *Why?* Why are we doing this, and who decides (Part I)? *What?* What do we actually know (Part II)? *How?* How does it get done, and who is steering (Part III)? *Done?* Is it done, and does it stay done (Part IV)? *Who?* Who does it, who answers for it, and who has to agree (Part V)? *Worth it?* Is it worth it, and for whom (Part VI)?
Why and who lie at the edge of the work and hold the limits that secure a human role there; what, how and done lie inside it, where the dispute about the daily work turns; worth it lies around it, with what AI costs and pays, to whom, and what being needed is worth.
Each entry also names the level at which it binds, from the work itself through the person, the organization, the market and the economy to society, and whether the need for people grows as AI does more, stays fixed, or falls, where AI takes the work over (Figure 1).
Two further parts take the hypotheses together (Chapter [23](23-how-the-limits-act-together.md)) and read the grid as a whole, with measured series of the change and the bets on capability (Chapters [24](24-what-the-grid-shows.md)–[25](25-will-capability-or-its-funding-stall.md)).
Each entry states a claim about how AI changes work, gives an example, sets out *Tests* that would show the way open for AI, and reports the *Research so far*.
Each of the 276 tests carries its status as of December 2026: 13 are met, 30 met in part, 99 not met and 134 untested.
A met test always means the way is open for AI at that point: it counts against an entry that says people stay, and for an entry that says AI takes over.
Of the 87 tests of the limits that are not met, 40 are thresholds of present capability, marked †: a better model could meet them without any change in law, markets or behaviour, so they say that a limit holds today, not that it will.
The other 47 are the firmer evidence.
Where AI does take over, the atlas records it: in whole tasks such as translation, and in work that firms buy in rather than employ.
Driving is the one domain where several limits have given way together: robotaxis carry paying passengers with no person behind the wheel, which meets one test in full and four in part.
The next section says how to read the statuses, the sources of the limits and the marks.

Most of the mechanisms are known in some field, from organisation theory and economics to AI safety, reliability engineering, law and linguistics, and they are credited as such.
The closest overall view treats AI as a normal technology, whose effects arrive over decades through diffusion and institutions, and in which human work shifts towards specifying and controlling AI ([Narayanan and Kapoor, 2025](https://knightcolumbia.org/content/ai-as-normal-technology)).
Others doubt that current AI understands, reasons or generalises ([Marcus, 2018](https://arxiv.org/abs/1801.00631); [Chollet, 2019](https://arxiv.org/abs/1911.01547); [Mitchell, 2021](https://arxiv.org/abs/2104.12871); [Bender and Koller, 2020](https://doi.org/10.18653/v1/2020.acl-main.463)), or expect modest macroeconomic gains ([Acemoğlu, 2024](https://doi.org/10.1093/epolic/eiae042)).
What this atlas adds is the collection, the tests, and three hypotheses (Chapter [23](23-how-the-limits-act-together.md)) that build on others’ work: that all the limits must be overcome at once, after the weak-link view of automation ([Gans and Goldfarb, 2026](https://www.nber.org/papers/w34639)); that they draw on the same few people, after the span of evaluation for review and approval inside the firm ([Baumann and Wu, 2026](https://doi.org/10.2139/ssrn.7630858)), extended here to the other limits; and that many of them grow with AI activity, after verification as the cost that does not fall ([Catalini et al., 2026](https://arxiv.org/abs/2602.20946); [Kolb and Caron, 2026](https://arxiv.org/abs/2608.11512)).

<details><summary>References (37)</summary>

- Pascual Restrepo. We Won't Be Missed: Work and Growth in the AGI World. Technical Report w34423, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34423. https://www.nber.org/papers/w34423
- Anton Korinek and Donghyun Suh. Scenarios for the Transition to AGI. arXiv:2403.12107, 2024. URL https://arxiv.org/abs/2403.12107. https://arxiv.org/abs/2403.12107
- Tom Davidson. Could Advanced AI Drive Explosive Economic Growth? Open Philanthropy report, 25 June 2021, 2021. URL https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/. https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/
- Ege Erdil and Tamay Besiroglu. Explosive growth from AI automation: A review of the arguments. arXiv:2309.11690, 2023. URL https://arxiv.org/abs/2309.11690. https://arxiv.org/abs/2309.11690
- Philip Trammell and Anton Korinek. Economic Growth Under Transformative AI. Annual Review of Economics, 2026. doi:10.1146/annurev-economics-051624-061002. https://doi.org/10.1146/annurev-economics-051624-061002
- Jan Kulveit et al. Gradual Disempowerment: Systemic Existential Risks from Incremental AI Development. arXiv:2501.16946, 2025. URL https://arxiv.org/abs/2501.16946. https://arxiv.org/abs/2501.16946
- Aschenbrenner. Situational Awareness: The Decade Ahead. https://situational-awareness.ai/, 2024. https://situational-awareness.ai/
- Kokotajlo et al. Ai 2027. https://ai-2027.com/, 2025. https://ai-2027.com/
- Eth and Davidson. Will AI R&D Automation Cause a Software Intelligence Explosion? https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion, 2025. https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- Thomas Kwa et al. Measuring AI Ability to Complete Long Software Tasks. arXiv:2503.14499, 2025. URL https://arxiv.org/abs/2503.14499. https://arxiv.org/abs/2503.14499
- Kinniment et al. AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Q4 2026 capability update). https://metr.org/blog/2026-11-20-q4-2026-capability-update/, 2026. https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- Mantas Mazeika et al. Remote Labor Index: Measuring AI Automation of Remote Work. arXiv:2510.26787, 2025. URL https://arxiv.org/abs/2510.26787. https://arxiv.org/abs/2510.26787
- Scale AI. Remote Labor Index leaderboard. https://labs.scale.com/leaderboard/rli, 2026. URL https://labs.scale.com/leaderboard/rli. https://labs.scale.com/leaderboard/rli
- Levent Alpöge. Remark on a proof of the Riemann Hypothesis with Claude. Author's web page, 20 November 2026 (four-page note, untitled), 2026. URL https://alpo.ge/remark.pdf. https://alpo.ge/remark.pdf
- Daron Acemoğlu and Pascual Restrepo. Automation and New Tasks: How Technology Displaces and Reinstates Labor. The Journal of Economic Perspectives, 2019. doi:10.1257/jep.33.2.3. https://doi.org/10.1257/jep.33.2.3
- METR. Many SWE-bench-passing PRs would not be merged into main. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/, 2026. URL https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
- Center for AI Safety. A Significant Increase in Digital Labor Automation (Remote Labor Index update). https://safe.ai/blog/significant-increase-in-digital-labor-automation, 2026. https://safe.ai/blog/significant-increase-in-digital-labor-automation
- Joel Becker et al. Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity. arXiv:2507.09089, 2025. URL https://arxiv.org/abs/2507.09089. https://arxiv.org/abs/2507.09089
- Shivalika Singh et al. The Leaderboard Illusion. arXiv:2504.20879, 2025. URL https://arxiv.org/abs/2504.20879. https://arxiv.org/abs/2504.20879
- François Chollet. OpenAI o3 Breakthrough High Score on ARC-AGI-Pub. ARC Prize blog, 20 December 2024, 2024. URL https://arcprize.org/blog/oai-o3-pub-breakthrough. https://arcprize.org/blog/oai-o3-pub-breakthrough
- Google DeepMind. Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/, 2025. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/
- Anders Humlum and Emilie Vestergaard. Large Language Models, Small Labor Market Effects. SSRN Electronic Journal, 2025. doi:10.2139/ssrn.5219933. https://doi.org/10.2139/ssrn.5219933
- Gimbel et al. Evaluating the Impact of AI on the Labor Market: Current State of Affairs. https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs, 2025. https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs
- Brynjolfsson, Chandar, and Chen. Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine, 2025. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine
- Manu Bhardwaj. Young Workers and Generative-AI-Exposed Occupations: Evidence from the Current Population Survey, 2015-2026. arXiv:2612.08082, 2026. URL https://arxiv.org/abs/2612.08082. https://arxiv.org/abs/2612.08082
- Annalisa Ferrando et al. Adoption and investment in AI across the euro area. Insights from harmonised firm-level data. SSRN Electronic Journal, 2026. doi:10.2866/6856108. https://doi.org/10.2866/6856108
- Narayanan and Kapoor. AI as Normal Technology. https://knightcolumbia.org/content/ai-as-normal-technology, 2025. https://knightcolumbia.org/content/ai-as-normal-technology
- Gary Marcus. Deep Learning: A Critical Appraisal. arXiv:1801.00631, 2018. URL https://arxiv.org/abs/1801.00631. https://arxiv.org/abs/1801.00631
- François Chollet. On the Measure of Intelligence. arXiv:1911.01547, 2019. URL https://arxiv.org/abs/1911.01547. https://arxiv.org/abs/1911.01547
- Melanie Mitchell. Why AI is Harder Than We Think. arXiv:2104.12871, 2021. URL https://arxiv.org/abs/2104.12871. https://arxiv.org/abs/2104.12871
- Emily M. Bender and Alexander Koller. Climbing towards NLU: On Meaning, Form, and Understanding in the Age of Data. Proceedings of the conference - Association for Computational Linguistics. Meeting, 2020. doi:10.18653/v1/2020.acl-main.463. https://doi.org/10.18653/v1/2020.acl-main.463
- Daron Acemoğlu. The simple macroeconomics of AI. Economic Policy, 2024. doi:10.1093/epolic/eiae042. https://doi.org/10.1093/epolic/eiae042
- Gans and Goldfarb. O-Ring Automation. Technical Report w34639, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34639. https://www.nber.org/papers/w34639
- Oliver Baumann and Brian Wu. The Agentic Organization: From Span of Control to Span of Evaluation. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.7630858. https://doi.org/10.2139/ssrn.7630858
- Christian Catalini, Xiang Hui, and Jane Wu. Some Simple Economics of AGI. arXiv:2602.20946, 2026. URL https://arxiv.org/abs/2602.20946. https://arxiv.org/abs/2602.20946
- Christophe Kolb and Jim Caron. Cheap, Fallible Cognition and the Political Economy of Expertise. arXiv:2608.11512, 2026. URL https://arxiv.org/abs/2608.11512. https://arxiv.org/abs/2608.11512

</details>

---

[Contents](../README.md#contents) · [How to read the atlas →](00-how-to-read-the-atlas.md)
