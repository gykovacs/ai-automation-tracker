# 9. The slowest part sets the pace

*Part III. How?*

The parts of work depend on one another, and the slowest part sets the pace.
Speeding up what AI does well leaves the rest as the limit: review, coordination, the people who can steer agents, and the physical work.
Beyond the team, someone must still decide, win approvals and carry each result through other organisations, and that executive work keeps its own pace.

**Entries**

- [The slowest step caps the gain, and speeding it up exposes the next](#the-slowest-step-caps-the-gain-and-speeding-it-up-exposes-the-next)
- [Tasks that depend on each other get in each other’s way](#tasks-that-depend-on-each-other-get-in-each-others-way)
- [Steering agents is a scarce skill](#steering-agents-is-a-scarce-skill)
- [Producing is not delivering](#producing-is-not-delivering)
- [The physical world is automated slowly†](#the-physical-world-is-automated-slowly)

## The slowest step caps the gain, and speeding it up exposes the next

*Source of the limit: structural.*

Work is a chain: information is gathered, decisions made, results checked, goals revised.
Speeding up the links that AI does well makes the remaining links the bottleneck, and handing those to more agents may only move it again.

The slowest link also sets a cap. If a tenth of the time a process takes is human work that does not speed up and cannot run alongside the rest, the process can become at most ten times faster, however fast the rest becomes, and if every unit of output needs a fixed amount of human time, a fixed staff can produce at most so many units.
The cap moves only if the human share itself shrinks.
Review inside the team is the usual slowest link; this entry does not cover the decisions and approvals of people and organisations outside it.

**Example.** In 2025 a software firm told its engineers to double their output with AI.
Output per developer did double about ten months later, though only about 1.5 times could be traced to each developer’s own AI use, and the load on each code reviewer doubled.
Within months automated review covered more changes than human review, and the human reviews that remained were more often approvals without comment ([He et al., 2026](https://arxiv.org/abs/2607.01904)).

On OpenAI’s GDPval tasks, which take an expert about 404 minutes on average, GPT-5 worked 90 times faster than the expert, but checking its work took an expert about 109 minutes.
Once that review and the redoing of failed work were counted, it was only 1.12 to 1.39 times faster ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).

In a randomised trial of Microsoft’s internal support chatbot in 2023, the GPT-4 version passed 10% of engaged sessions to a human engineer and the GPT-3.5 version 8.4%, a difference that was not significant, in fewer than 400 sessions ([Peng et al., 2024](https://arxiv.org/abs/2401.10956)).
The newer model did not shrink the share of the work that still needed a person.

**Tests: what would show the way open for AI**

- **9.1a** · not met · checked 2026-12 — In firm-level panel data, end-to-end cycle time, from request to deployed and accepted result, falls in proportion to the speed-up of the automated stage. *Evidence:* At the one firm studied, AI-written changes took about 22% longer to merge and cycle time rose while output doubled ([He et al., 2026](https://arxiv.org/abs/2607.01904)); across 4,000+ teams, high-AI teams had 441.5% longer review and 480.4% longer commit-to-production lead time, in correlational vendor telemetry ([Faros AI, 2026](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)); earlier, Copilot raised project contributions by 5.9% and coordination time by 8% ([Song et al., 2024](https://arxiv.org/abs/2410.02091)).
- **9.1b** · untested · checked 2026-12 — † Automated review takes over most of review coverage with no rise in defects after merging, measured over a year.
- **9.1c** · not met · checked 2026-12 — A complete business process, such as claims handling, customer service or code delivery, runs without human touch for at least 95% of cases at maintained quality. Human time per unit of output falls more than tenfold. *Evidence:* Far below 95% untouched cases: 68% of production agents hand over to a person within ten steps ([Pan et al., 2025](https://arxiv.org/abs/2512.04123)), the best agent completed 30% of 175 simulated workplace tasks ([Xu et al., 2024](https://arxiv.org/abs/2412.14161)), and Alibaba’s agent handled under a tenth of chat volume, each chat supervised ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).
- **9.1d** · not met · checked 2026-12 — † The human share of process time shrinks when a newer model is deployed side by side with an older one on the same kind of task, measured in production logs rather than benchmarks. *Evidence:* On a proxy, escalation share rather than human time, the one randomised side-by-side trial found GPT-4 passing 10% of sessions to an engineer against 8.4% for GPT-3.5, not significant (*p = 0.579*, under 400 sessions) ([Peng et al., 2024](https://arxiv.org/abs/2401.10956)); model-release terms showed no added gain elsewhere ([He et al., 2026](https://arxiv.org/abs/2607.01904)).

**Research so far.** The best evidence is in software.
In the firm in the example, throughput rose by about 12% when each developer started using AI and kept growing after, but AI-written changes took about 22% longer from start to merge, and end-to-end cycle time rose across the firm ([He et al., 2026](https://arxiv.org/abs/2607.01904)).
In 207 GitHub projects (1.02 million pull requests), reviews involving AI agents reached decisions faster, but review quality did not improve ([Zhong et al., 2026](https://arxiv.org/abs/2607.13196)).
Across about 22,000 developers in more than 4,000 teams, a vendor’s telemetry finds that teams with high AI adoption, against those with low, had a median time in review 441.5% longer and a lead time from commit to production 480.4% longer, the latter measured in a tenth of the data; incidents per change rose 242.7% and changes merged without any review 31.3%, while AI agents reviewed a quarter of changes ([Faros AI, 2026](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)).
These are correlations across teams, not measured effects.
At the level of the economy, weak links slow the predicted acceleration of growth, though in that calibration growth still accelerates and can explode ([Jones and Tonetti, 2026](https://www.nber.org/papers/w36050)).
In open-source projects on GitHub, Copilot use raised project-level code contributions by 5.9%, but the coordination time needed to integrate them rose by 8%, with more discussion of the code ([Song et al., 2024](https://arxiv.org/abs/2410.02091)): writing the code sped up, fitting the pieces together slowed down.

The strongest counter is the same study: automated review absorbs part of the moved bottleneck within months ([He et al., 2026](https://arxiv.org/abs/2607.01904)).
Whether that holds without a quality cost is the second criterion.
It is untested: the firm’s record covers ten months against the year the test asks, and its flat merge, revert and follow-up-fix rates are short-term proxies for defects; elsewhere the evidence shows no quality gain and some signs of a quality cost ([Zhong et al., 2026](https://arxiv.org/abs/2607.13196); [Faros AI, 2026](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)).
At Atlassian, across more than 1,900 repositories, pull requests with AI review comments drew 35.6% fewer human comments and closed 30.8% faster at the median, but human reviewers kept the final decision and defects after merging were not measured (pp. 1–2, 7) ([Tantithamthavorn et al., 2026](https://arxiv.org/abs/2601.01129)).

For whole processes, in a survey of teams with agents in production, 68% of the agents (60 answering) run at most ten steps before a person steps in, and 74% (31 answering) depend mainly on human evaluation ([Pan et al., 2025](https://arxiv.org/abs/2512.04123)).
In a simulated software company, the best agent completed 30% of 175 workplace tasks on its own ([Xu et al., 2024](https://arxiv.org/abs/2412.14161)).
In Alibaba’s field experiment, the AI agent took under a tenth of the chat volume and people the rest ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).
The firm of the example shows the cap at work: human review did not keep pace with output.
Automated review took over part of it, the share of changes with any human review fell from 89% to 68%, and the reviews that remained were thinner ([He et al., 2026](https://arxiv.org/abs/2607.01904)).
In the chatbot trial of the example, the only side-by-side comparison of models, escalations stand in for human time ([Peng et al., 2024](https://arxiv.org/abs/2401.10956)).
The GDPval figures of the example have an expert read every output in full.
Firms that audit a sample, or send people only the cases a monitor has flagged, which in one study raised detection from 21% to 36% ([Kale et al., 2025](https://arxiv.org/abs/2508.19461)), pay a fraction of that review time, so the example’s figure is an upper bound on review cost, though a sample catches fewer errors than a full read.

So the bottleneck has moved to review, and the cap holds.
The first, third and fourth criteria are not met: cycle time rose at the one firm studied, whole processes are far from running untouched, and in the only side-by-side trial a newer model did not shrink the human share ([Peng et al., 2024](https://arxiv.org/abs/2401.10956)).
The second is untested.
The cap moves only as the human share shrinks, and automated review is the first sign of that ([He et al., 2026](https://arxiv.org/abs/2607.01904)).

<details><summary>References (12)</summary>

- Hao He et al. AI Writes Faster Than Humans Can Review: A Longitudinal Study of an Enterprise 2x Mandate. arXiv:2607.01904, 2026. URL https://arxiv.org/abs/2607.01904. https://arxiv.org/abs/2607.01904
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- Sida Peng et al. AI Revolution on Chat Bot: Evidence from a Randomized Controlled Experiment. arXiv:2401.10956, 2024. URL https://arxiv.org/abs/2401.10956. https://arxiv.org/abs/2401.10956
- Faros AI. AI Engineering Report 2026: The Acceleration Whiplash. https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf, 2026. URL https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf. https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf
- Fangchen Song, Ashish Agarwal, and Wen Wen. The Impact of Generative AI on Collaborative Open-Source Software Development: Evidence from GitHub Copilot. arXiv:2410.02091, 2024. URL https://arxiv.org/abs/2410.02091. https://arxiv.org/abs/2410.02091
- Melissa Z. Pan et al. Measuring Agents in Production. arXiv:2512.04123, 2025. URL https://arxiv.org/abs/2512.04123. https://arxiv.org/abs/2512.04123
- Frank F. Xu et al. TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks. arXiv:2412.14161, 2024. URL https://arxiv.org/abs/2412.14161. https://arxiv.org/abs/2412.14161
- Yiwei Wang et al. Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations. arXiv:2605.14830, 2026. URL https://arxiv.org/abs/2605.14830. https://arxiv.org/abs/2605.14830
- Suzhen Zhong et al. From Human-Centric to Agentic Code Review: The Impact of Different Generations of Generative AI Technology on Review Quality. arXiv:2607.13196, 2026. URL https://arxiv.org/abs/2607.13196. https://arxiv.org/abs/2607.13196
- Charles I. Jones and Christopher Tonetti. Past Automation and Future AI: How Weak Links Tame the Growth Explosion. Technical Report w36050, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w36050. https://www.nber.org/papers/w36050
- Kla Tantithamthavorn et al. RovoDev Code Reviewer: A Large-Scale Online Evaluation of LLM-based Code Review Automation at Atlassian. arXiv:2601.01129, 2026. URL https://arxiv.org/abs/2601.01129. https://arxiv.org/abs/2601.01129
- Neil Kale et al. Reliable Weak-to-Strong Monitoring of LLM Agents. arXiv:2508.19461, 2025. URL https://arxiv.org/abs/2508.19461. https://arxiv.org/abs/2508.19461

</details>

## Tasks that depend on each other get in each other’s way

*Source of the limit: structural.*

Coordination costs come from how the parts of the work depend on one another.
Agents working at the same time on parts that depend on each other produce conflicting results, and each conflict has to be found and reconciled.
More agents help on parts that are independent and add conflicts on parts that are not, so the coupling of the work, not the number of agents, limits what parallel agents can gain.

**Example.** The makers of the coding agent Devin illustrate the risk with a hypothetical: split “build a Flappy Bird clone” between two sub-agents, and one may build a background that looks like Super Mario Bros., the other a bird that does not look or move like the one in Flappy Bird, leaving a third agent to fit the two together ([Yan, 2025](https://cognition.com/blog/dont-build-multi-agents)).
In controlled tests, adding agents cut performance on sequential planning by 39% to 70% ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)).

Anthropic’s research system, in which a lead agent starts three to five sub-agents in parallel, cut research time by up to 90% on complex queries, which split into separate searches.
Given vague instructions, the sub-agents got in each other’s way: asked about the semiconductor shortage, one explored the 2021 car-chip crisis while two others duplicated each other’s work on 2025 supply chains.
Its builders judge that most coding tasks have fewer truly parallel parts than research ([Anthropic, 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

**Tests: what would show the way open for AI**

- **9.2a** · not met · checked 2026-12 — † N agents working in parallel on coupled work, such as shared files or sequential plans, achieve at least N/2 speed-up, with integration failures no more frequent than in a human team of the same size. *Evidence:* Far from an N/2 speed-up: two coding agents on possibly conflicting features succeeded about 30% less often than one ([Khatua et al., 2026](https://arxiv.org/abs/2601.13295)); on sequential planning, adding agents cut performance by 39–70% at the same token budget ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)); frameworks failed on 41–86.7% of runs ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657)); and structured branch-and-merge took longer (2,080 against 1,804 s; 1,583 against 693 s) ([Geng and Neubig, 2026](https://arxiv.org/abs/2603.21489)). No human-team comparison exists.
- **9.2b** · not met · checked 2026-12 — † Multi-agent systems beat the best single agent on sequential planning benchmarks. *Evidence:* On sequential planning every multi-agent variant did worse than the single agent, by 39% to 70% ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)); the gains with structured multi-agent coding come from decomposable shared-code tasks, not sequential planning ([Geng and Neubig, 2026](https://arxiv.org/abs/2603.21489)).

**Research so far.** Across six benchmarks, multi-agent set-ups gained as much as +80.8% on finance tasks that split into parts.
Once a single agent passed about 45% accuracy, adding agents made results worse.
Independent agents amplified errors 17.2 times, and central coordination contained this to 4.4 times ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)).
Seven popular multi-agent frameworks failed on 41% to 86.7% of runs ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657)).
On over 600 coding tasks in which two agents implement features that may conflict, agents succeeded about 30% less often together than one agent doing both ([Khatua et al., 2026](https://arxiv.org/abs/2601.13295)).
With a manager, isolated workspaces and merges gated by tests, two to four coding agents beat a single agent on accuracy, 63.3% against 57.2% on PaperBench with Claude Sonnet 4.5, but took longer, not less time: 2,080 against 1,804 seconds there, and 1,583 against 693 seconds on Commit0-Lite ([Geng and Neubig, 2026](https://arxiv.org/abs/2603.21489)).

So the coupling of the work, not the number of agents, sets the limit.
Neither criterion is met.
The strongest counter is that architecture matched to the task helps, and a predictive model picked the best architecture for 87% of held-out configurations ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)); structured branch-and-merge raises accuracy on shared code, though not speed ([Geng and Neubig, 2026](https://arxiv.org/abs/2603.21489)).
That moves the human work to deciding how to split the work.

<details><summary>References (6)</summary>

- Yan. Don't Build Multi-Agents. https://cognition.com/blog/dont-build-multi-agents, 2025. https://cognition.com/blog/dont-build-multi-agents
- Yubin Kim et al. Towards a Science of Scaling Agent Systems. arXiv:2512.08296, 2025. URL https://arxiv.org/abs/2512.08296. https://arxiv.org/abs/2512.08296
- Anthropic. How we built our multi-agent research system. https://www.anthropic.com/engineering/multi-agent-research-system, 2025. https://www.anthropic.com/engineering/multi-agent-research-system
- Arpandeep Khatua et al. CooperBench: Why Coding Agents Cannot be Your Teammates Yet. arXiv:2601.13295, 2026. URL https://arxiv.org/abs/2601.13295. https://arxiv.org/abs/2601.13295
- Mert Cemri et al. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025. URL https://arxiv.org/abs/2503.13657. https://arxiv.org/abs/2503.13657
- Jiayi Geng and Graham Neubig. Effective Strategies for Asynchronous Software Engineering Agents. arXiv:2603.21489, 2026. URL https://arxiv.org/abs/2603.21489. https://arxiv.org/abs/2603.21489

</details>

## Steering agents is a scarce skill

*Source of the limit: structural.*

Directing many AI agents well is a leadership skill: setting goals, splitting work, judging output, knowing when to step in.
It can be measured, it appears to be largely the same skill as leading people, and people differ widely in it.
Good leaders are scarce, so the number of agents an organisation can use well is limited by how many such people it has, not by how many agents it can run.
This entry covers how many people can direct agents well, not how much variety one controller can absorb.

**Example.** In a Harvard experiment, 249 people led teams of AI agents through puzzles in which each member held different clues.
A good leader (one standard deviation above average) solved 53% of the puzzle questions and a poor one 10%, averaged over their AI and human teams, and the same people’s scores leading human teams tracked their scores with agents closely ([Weidmann et al., 2025](https://www.nber.org/papers/w33662)).

In interviews with 14 developers who run coding agents in parallel, most ran two to four at once, three most often, and many arranged their screens so that one glance reached every agent.
In a lab study of 16 developers, a tool that tracked the agents and pointed to those waiting for input raised the peak from 2.31 to 3.25 agents ([Long et al., 2026](https://arxiv.org/abs/2609.33113)).
What held the number down was how many agents a person could follow.

**Tests: what would show the way open for AI**

- **9.3a** · untested · checked 2026-12 — A measured span of control: one median knowledge worker steers 20 or more concurrent agents on real work for a month. Defect and rework rates must be no worse than with 2 to 3 agents, judged by blinded reviewers.
- **9.3b** · untested · checked 2026-12 — Steering skill, measured by an AI-leadership test, becomes cheap to train. A one-week course raises the bottom quartile to the median, so the skill stops being scarce.
- **9.3c** · untested · checked 2026-12 — † Agents need no steering: agent-to-agent orchestration without human goal-setting matches human-steered teams on multi-day projects judged by clients.

**Research so far.** Skill in leading AI agents can be measured, and it tracks skill in leading people.
In that study, which was preregistered, the leaders were also randomly assigned to six human teams.
Their AI-test scores correlated 0.81 (disattenuated) with their causal contribution to human teams, and 0.69 after controlling for hard skills ([Weidmann et al., 2025](https://www.nber.org/papers/w33662)).
A leader one standard deviation above average raised team performance by about 0.65 standard deviations ([Weidmann et al., 2025](https://www.nber.org/papers/w33662)).
The best leaders asked more questions and scored higher on social and fluid intelligence.
So the skill is real and varies widely.

In deployment, at one AI developer, the share of time spent on meta-work for agents, such as writing specifications and reviews for them, is rising ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).

How far from the criterion: no study reports how many agents one person can steer before quality falls.
The developer studies of the example did not measure quality against the number of agents ([Long et al., 2026](https://arxiv.org/abs/2609.33113)).
The Weidmann task uses AI agents as team members in a puzzle, not as workers on long projects, so it shows the skill is shared but not how far it scales.
The strongest counter is that agents are getting better at working alone, on ever longer tasks ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
Longer autonomy means fewer interventions per agent, which raises the span even if the skill stays scarce.

<details><summary>References (4)</summary>

- Weidmann, Xu, and Deming. Measuring Human Leadership Skills with AI Agents. Technical Report w33662, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w33662. https://www.nber.org/papers/w33662
- Tao Long et al. ParallelPilot: Supporting Coordination and Monitoring in Parallel AI Coding. arXiv:2609.33113, 2026. URL https://arxiv.org/abs/2609.33113. https://arxiv.org/abs/2609.33113
- Wilmers et al. How employment is changing at Anthropic. https://www.anthropic.com/research/employment-at-anthropic, 2026. https://www.anthropic.com/research/employment-at-anthropic
- Kinniment et al. AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Q4 2026 capability update). https://metr.org/blog/2026-11-20-q4-2026-capability-update/, 2026. https://metr.org/blog/2026-11-20-q4-2026-capability-update/

</details>

## Producing is not delivering

*Source of the limit: structural.*

AI makes the artefacts of work cheap: code, drafts, analyses, designs.
A result is delivered only when someone has set priorities, decided, unblocked, agreed with other people and organisations, won the approvals and seen it through.
That executive work runs at the pace of people and institutions, not of models, and more output can bring more of it, so delivery speeds up far less than production.
This limit lies not in review inside the team but with those who decide, and with the organisations outside.

**Example.** In July 2023 NHS England gave £21 million to 12 imaging networks covering 66 hospital trusts to deploy AI tools for chest diagnostics, from suppliers already approved for a national framework.
Contracts expected by November 2023 were signed in March, May and September 2024 in the three networks studied in depth, and the tools were in clinical use in 24 of the 66 trusts by November 2024 and in 43 by June 2025.
The time went on selection panels, legal challenges from unsuccessful suppliers, networks with no authority to sign for their trusts, and governance meetings held too rarely to sign off (pp. 2, 4–7) ([Ramsay et al., 2025](https://doi.org/10.1016/j.eclinm.2025.103481)).

Insilico Medicine’s AI found a new target for lung fibrosis and designed a molecule against it: the preclinical candidate took 18 months, and the first trials in people were complete within 30 months of starting (p. 2603) ([Xu et al., 2025](https://doi.org/10.1038/s41591-025-03743-2)).
Its phase 2a trial ran from July 2023 to June 2024 at 21 hospitals in China (Methods).
The phase III trial announced in July 2026 is to enrol 320 patients at 47 centres for 52 weeks of treatment, and the drug is approved nowhere ([Insilico Medicine, 2026](https://insilico.com/news/xmjsn4l091-insilico-initiates-phase-iii-clinical-tr)).
The design took a year and a half; recruiting patients, running trials and winning approval take the rest.

**Tests: what would show the way open for AI**

- **9.4a** · not met · checked 2026-12 — Delivered results grow in proportion to AI-produced output: in firm or platform panel data over at least two years, results that have passed the steps beyond the team that made them, such as releases, launches or cases closed, rise as much as commits, drafts or designs do. *Evidence:* Delivery rises far less than output: across 500,000 GitHub developers, coding agents raised commits by 240% but releases by 30% (p. 2) ([Demirer et al., 2026](https://www.nber.org/papers/w35275)); in DORA’s survey of 39,000 professionals, 25% more AI adoption went with 1.5% lower delivery throughput (p. 40) ([DeBellis et al., 2024](https://dora.dev/report/2024)), and in 2025 with a small rise in throughput but more instability (pp. 38–42) ([DeBellis et al., 2025](https://dora.dev/research/2025/dora-report/)).
- **9.4b** · partly met · checked 2026-12 — Executive and coordination work shrinks with AI: in randomised or telemetry data over at least six months, the time and activity spent in meetings, triage, approvals and requests to others fall at least as much as time on solitary tasks. *Evidence:* Met where AI lets people work alone: open-source developers given Copilot cut their share of project-management activity by 24.9% and their peers by 79.3% (pp. 22, 25) ([Hoffmann et al., 2024](https://papers.ssrn.com/abstract=5046259)). Not where colleagues must agree: in 66 firms Copilot cut email time by 12% but left meeting time unchanged (pp. 8, 14) ([Dillon et al., 2025](https://www.nber.org/papers/w33795)), and cross-functional coordination did not move (p. 37) ([DeBellis et al., 2024](https://dora.dev/report/2024)).
- **9.4c** · untested · checked 2026-12 — Steps controlled by other organisations, such as procurement, contracts, ethics and regulatory approval, take less time for AI-produced work than the same pipeline’s pre-AI median, measured over its normal cycle: a year for a public tender, a decade for a drug.

**Research so far.** Research so far: the gap is measured best in software.
Across more than 500,000 GitHub developers, coding agents raised commits far more than releases ([Demirer et al., 2026](https://www.nber.org/papers/w35275)).
The authors expect the gap to narrow: autocomplete helps only with writing code, while newer agents reach higher layers of the work, so task-level effects and shipped software may converge as tools automate more of those layers (p. 41) ([Demirer et al., 2026](https://www.nber.org/papers/w35275)).
In DORA’s 2024 survey of more than 39,000 professionals, 25% more AI adoption went with 3.1% faster code review and 1.3% faster approval, but with 1.5% lower delivery throughput, 7.2% lower stability and no change in cross-functional coordination (0.1%); the authors conclude that AI “hasn’t cracked the code of helping us avoid the drudgery of meetings, bureaucracy” (pp. 3, 35, 37, 40) ([DeBellis et al., 2024](https://dora.dev/report/2024)).
In a randomised trial across 66 firms and 7,137 workers, Microsoft 365 Copilot cut time on email by 1.4 hours a week (12%) but did not change time in meetings, ruling out effects outside *-0.01* to *0.21* hours on a mean of 5.22; the authors read this as AI changing what a worker can change alone, not what needs colleagues to agree (pp. 2, 8, 14) ([Dillon et al., 2025](https://www.nber.org/papers/w33795)).
Across the US economy, Federal Reserve staff judge the contribution of generative AI to recent productivity growth likely small, the pickup mostly predating it (pp. 16–17) ([Carollo et al., 2026](https://doi.org/10.17016/feds.2026.074)).

The strongest counter-evidence is that delivery can follow.
In DORA’s 2025 survey of nearly 5,000 professionals, the association of AI adoption with delivery throughput turned from negative to positive, though instability still rose and friction did not change, AI tending “to turn up at the keyboard” (pp. 3, 38–42) ([DeBellis et al., 2025](https://dora.dev/research/2025/dora-report/)); both surveys give correlations, not effects.
Where AI lets people work alone, coordination shrinks: open-source developers given free Copilot cut project management as a share of their activity by 24.9% and worked with 79.3% fewer peers (pp. 22, 25) ([Hoffmann et al., 2024](https://papers.ssrn.com/abstract=5046259)).
And where one owner decides and nobody outside must approve, delivery can speed up end to end: Amazon reports moving tens of thousands of production applications to Java 17 with its coding agent, which it estimates saved 4,500 years of development work ([Cholkar, 2024](https://aws.amazon.com/blogs/devops/amazon-q-developer-just-reached-a-260-million-dollar-milestone/)); that is the company’s own estimate.
No study compares the time of procurement or approval for AI-produced work with a baseline before AI; the NHS delays of the example were measured against the plan ([Ramsay et al., 2025](https://doi.org/10.1016/j.eclinm.2025.103481)).

The first test is not met, the second is met only where AI removes the need to coordinate, and the third is untested.

<details><summary>References (10)</summary>

- Angus I. G. Ramsay et al. Procurement and early deployment of artificial intelligence tools for chest diagnostics in NHS services in England: a rapid, mixed method evaluation. EClinicalMedicine, 2025. doi:10.1016/j.eclinm.2025.103481. https://doi.org/10.1016/j.eclinm.2025.103481
- Zuojun Xu et al. A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: a randomized phase 2a trial. Nature Medicine, 2025. doi:10.1038/s41591-025-03743-2. https://doi.org/10.1038/s41591-025-03743-2
- Insilico Medicine. Insilico Initiates Phase III Clinical Trial for Rentosertib, Its AI-Empowered TNIK Inhibitor for Idiopathic Pulmonary Fibrosis. https://insilico.com/news/xmjsn4l091-insilico-initiates-phase-iii-clinical-tr, 2026. URL https://insilico.com/news/xmjsn4l091-insilico-initiates-phase-iii-clinical-tr. https://insilico.com/news/xmjsn4l091-insilico-initiates-phase-iii-clinical-tr
- Mert Demirer, Leon Musolff, and Liyuan Yang. Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools. NBER Working Paper w35275, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35275. https://www.nber.org/papers/w35275
- DeBellis et al. Accelerate State of DevOps Report 2024. https://dora.dev/report/2024, 2024. URL https://dora.dev/report/2024. https://dora.dev/report/2024
- DeBellis et al. State of AI-assisted Software Development 2025. https://dora.dev/research/2025/dora-report/, 2025. URL https://dora.dev/research/2025/dora-report/. https://dora.dev/research/2025/dora-report/
- Hoffmann et al. Generative AI and the Nature of Work. https://papers.ssrn.com/abstract=5046259, 2024. URL https://papers.ssrn.com/abstract=5046259. https://papers.ssrn.com/abstract=5046259
- Dillon et al. Shifting Work Patterns with Generative AI. NBER Working Paper w33795, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w33795. https://www.nber.org/papers/w33795
- Nicholas A. Carollo et al. Artificial Intelligence and the U.S. Economy: Current Evidence. Finance and Economics Discussion Series, 2026. doi:10.17016/feds.2026.074. https://doi.org/10.17016/feds.2026.074
- Cholkar. Amazon Q Developer just reached a \$260 million dollar milestone. https://aws.amazon.com/blogs/devops/amazon-q-developer-just-reached-a-260-million-dollar-milestone/, 2024. URL https://aws.amazon.com/blogs/devops/amazon-q-developer-just-reached-a-260-million-dollar-milestone/. https://aws.amazon.com/blogs/devops/amazon-q-developer-just-reached-a-260-million-dollar-milestone/

</details>

## The physical world is automated slowly†

*Source of the limit: capability.*

Building, repairing, caring and moving things are today automated far more slowly than thinking work.
Optimistic forecasts have the stock of robots doubling about once a year, which is fast, but from a small base, so the doing lags the thinking for years.
Where the thinking is automated and the doing is not, the doing becomes the bottleneck, and its share of costs and jobs rises.
Where work is mostly done on screens, this limit does not apply.

**Example.** The International Energy Agency estimates that about one in five planned data centre projects could be at risk of delay if grid constraints are not addressed, and waiting times for transformers and cables have doubled in three years ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)).
The thinking runs in software, but the buildings, power lines and transformers that carry it are built at the pace of physical work.

In 2025 almost 6,900 humanoid robots were sold worldwide, and many were offered for testing, research and pilot projects rather than for commercial use ([International Federation of Robotics, 2026](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Service_Robots.pdf)).
Even a yearly doubling from so small a base takes years to matter.

**Tests: what would show the way open for AI**

- **9.5a** · not met · checked 2026-12 — † A general-purpose robot completes at least 80% of a standard list of household or warehouse tasks in sites it has never seen, at least half as fast as a person, in independent trials. *Evidence:* Against the 80% bar, in simulation the BEHAVIOR Challenge winner completed 48.2% of 100 tasks ([He et al., 2026](https://arxiv.org/abs/2611.13818)); real homes were tested only in three of the developer’s own ([Physical Intelligence et al., 2025](https://arxiv.org/abs/2504.16054)), and demonstrated robots run two to ten times slower than people ([Rivière and Denain, 2026](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)).
- **9.5b** · not met · checked 2026-12 — General-purpose robots are deployed at a scale of at least a million units outside factory cells, at a cost per working hour below the local minimum wage. *Evidence:* The 4.66 million robots in service are narrow industrial ones ([International Federation of Robotics, 2025](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2025_Industrial_Robots.pdf)); almost 6,900 humanoids were sold in 2025, many for testing and pilots ([International Federation of Robotics, 2026](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Service_Robots.pdf)), far short of a million general-purpose units. Amazon’s more than a million robots mostly have limited autonomy, and household robots are two to ten times slower than people ([Rivière and Denain, 2026](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)); a leading general-purpose model was tested in only three homes ([Physical Intelligence et al., 2025](https://arxiv.org/abs/2504.16054)).

**Research so far.** Industrial robots are many but narrow. 542,076 were installed in 2024, and the operational stock reached about 4.66 million, growing 11% a year since 2019 ([International Federation of Robotics, 2025](https://ifr.org/img/worldrobotics/Executive_Summary_WR_2025_Industrial_Robots.pdf)).
General-purpose robots are at the research stage.
A vision-language-action model trained on about 400 hours of mobile-robot data, plus other robot and web data, cleaned kitchens and bedrooms in homes it had not seen.
It was evaluated in three such homes ([Physical Intelligence et al., 2025](https://arxiv.org/abs/2504.16054)).
In the 2026 BEHAVIOR Challenge, 100 household tasks run in simulation on private test instances with a time limit of 1.5 times the mean human time, the winning entry completed 48.2% of tasks in full and the runner-up 41.2% ([He et al., 2026](https://arxiv.org/abs/2611.13818)).
A review of developers’ own demonstrations finds household robots two to ten times slower than people ([Rivière and Denain, 2026](https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026)).
Robot foundation models promise faster progress ([Gemini Robotics Team et al., 2025](https://arxiv.org/abs/2503.20020)), and forecasts of an industrial explosion put the first robot doubling times at about a year, shrinking to weeks or days only later ([Davidson and Hadshar, 2025](https://www.forethought.org/research/the-industrial-explosion)).

Neither criterion is met.
The first may move fastest, since generalisation to new homes is now shown, but on a handful of sites.
The second depends on cost and production capacity, which grow at the double-digit annual rates above, not at the pace of software.

<details><summary>References (8)</summary>

- International Energy Agency. Energy and AI. https://www.iea.org/reports/energy-and-ai, 2025. https://www.iea.org/reports/energy-and-ai
- International Federation of Robotics. World Robotics 2026: Service Robots, Executive Summary. https://ifr.org/img/worldrobotics/Executive\_Summary\_WR\_2026\_-\_Service\_Robots.pdf, 2026. URL https://ifr.org/img/worldrobotics/Executive\_Summary\_WR\_2026\_-\_Service\_Robots.pdf. https://ifr.org/img/worldrobotics/Executive_Summary_WR_2026_-_Service_Robots.pdf
- Yelin He et al. WAM is capable in BEHAVIOR-1K: the 2nd-place solution to the 2026 BEHAVIOR Challenge. arXiv:2611.13818, 2026. URL https://arxiv.org/abs/2611.13818. https://arxiv.org/abs/2611.13818
- Physical Intelligence et al. \$\_0.5\$: a Vision-Language-Action Model with Open-World Generalization. arXiv:2504.16054, 2025. URL https://arxiv.org/abs/2504.16054. https://arxiv.org/abs/2504.16054
- Rivière and Denain. Where autonomy works: evaluating robot capabilities in 2026. https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026, 2026. URL https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026. https://epoch.ai/publications/where-autonomy-works-evaluating-robot-capabilities-in-2026
- International Federation of Robotics. World Robotics 2025: Industrial Robots, Executive Summary. https://ifr.org/img/worldrobotics/Executive\_Summary\_WR\_2025\_Industrial\_Robots.pdf, 2025. https://ifr.org/img/worldrobotics/Executive_Summary_WR_2025_Industrial_Robots.pdf
- Gemini Robotics Team et al. Gemini Robotics: Bringing AI into the Physical World. arXiv:2503.20020, 2025. URL https://arxiv.org/abs/2503.20020. https://arxiv.org/abs/2503.20020
- Davidson and Hadshar. The Industrial Explosion. https://www.forethought.org/research/the-industrial-explosion, 2025. https://www.forethought.org/research/the-industrial-explosion

</details>

## Where the chapter stands

The slowest link caps the gain and moves when sped up: when AI speeds one step, review, coordination and the physical work become the limit, and automated review absorbs only part of it.
Steering agents is measurably the same skill as leading people, but no study reports how many agents one person can steer before quality falls.
Producing is not delivering: coding agents raised commits far more than releases, AI left meeting time unchanged where colleagues must agree, and an AI tool funded for 66 NHS trusts waited months on contracts and sign-offs; only where people can work alone does coordination shrink.
The tests for whole processes are far off, and in the one side-by-side trial a newer model did not shrink the human share.

## Where the ideas come from

At the level of the economy, essential tasks that are never automated take a rising share of spending and cap growth ([Baumol, 1967](https://www.jstor.org/stable/1812111); [Aghion et al., 2019](https://doi.org/10.7208/chicago/9780226613475.003.0009)).
A recent calibration finds that weak links slow the predicted growth explosion, though growth still accelerates and can explode ([Jones and Tonetti, 2026](https://www.nber.org/papers/w36050)).
The strongest counter from growth theory is [Davidson (2021)](https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/).
He grants that one essential task that cannot be automated will in the end bottleneck growth, but a cap on the long-run rate does not stop a boom before it binds: growth can exceed 30% a year until spending on the human tasks becomes a large share of output, and if a growing share of the remaining tasks is automated each year, growth can keep accelerating without full automation.
In his Cobb-Douglas version, where human work is essential but not a strong complement, growth can rise without bound once the human share of goods and research production falls below about a quarter.
The cap in this chapter therefore holds where the parts of the work are poor substitutes and the human share stops shrinking; Davidson still puts more than a one-in-ten chance on explosive growth this century.
With output the product of task qualities ([Kremer, 1993](https://doi.org/10.2307/2118400)), automating some tasks frees the worker’s time for the rest and raises their quality, so better machines can raise labour income under partial automation; but full automation, which avoids sharing surplus with the worker, can pay even when machines are worse than people ([Gans and Goldfarb, 2026](https://www.nber.org/papers/w34639)).
The evidence at the level of the task points the other way, and it is strong.
In a controlled experiment, developers with an AI pair programmer finished a standard task 55.8% faster than those without ([Peng et al., 2023](https://arxiv.org/abs/2302.06590)), and about 80% of United States workers have at least a tenth of their tasks exposed to language models, 19% at least half ([Eloundou et al., 2023](https://arxiv.org/abs/2303.10130)).
This chapter takes speed-ups of that size as given; its question is how much of them survives in the whole chain.
The speed-up cap is Amdahl’s law ([Amdahl, 1967](https://doi.org/10.1145/1465482.1465560)).
Its counterpart, Gustafson’s law, notes that the cap binds on the time to finish a fixed task rather than on total output ([Gustafson, 1988](https://doi.org/10.1145/42411.42415)), unless every unit of output needs human time.
Coordination cost from task dependencies is a classic of software engineering ([Brooks, 1995](https://openlibrary.org/isbn/9780201835953); [Cataldo et al., 2006](https://doi.org/10.1145/1180875.1180929)).
Recent multi-agent experiments confirm it: at the same compute budget, adding agents helped greatly on tasks that split into independent parts and hurt badly on sequential planning ([Kim et al., 2025](https://arxiv.org/abs/2512.08296)), and multi-agent systems use about fifteen times the tokens of a chat, nearly four times those of a single agent ([Anthropic, 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

That perception and movement are harder for machines than reasoning is Moravec’s paradox ([Moravec, 1988](https://openlibrary.org/isbn/9780674576186)).
Robot foundation models promise to speed up the physical side ([Gemini Robotics Team et al., 2025](https://arxiv.org/abs/2503.20020)), but even optimistic forecasts of an industrial explosion expect the first robot doublings to take about a year each ([Davidson and Hadshar, 2025](https://www.forethought.org/research/the-industrial-explosion)).

<details><summary>References (17)</summary>

- William J. Baumol. Macroeconomics of Unbalanced Growth: The Anatomy of Urban Crisis. American Economic Review, 57 (3): 415–426, 1967. URL https://www.jstor.org/stable/1812111. https://www.jstor.org/stable/1812111
- Aghion, Jones, and Jones. Artificial Intelligence and Economic Growth. University of Chicago Press eBooks, 2019. doi:10.7208/chicago/9780226613475.003.0009. https://doi.org/10.7208/chicago/9780226613475.003.0009
- Charles I. Jones and Christopher Tonetti. Past Automation and Future AI: How Weak Links Tame the Growth Explosion. Technical Report w36050, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w36050. https://www.nber.org/papers/w36050
- Michael R. Kremer. The O-Ring Theory of Economic Development. The Quarterly Journal of Economics, 1993. doi:10.2307/2118400. https://doi.org/10.2307/2118400
- Gans and Goldfarb. O-Ring Automation. Technical Report w34639, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34639. https://www.nber.org/papers/w34639
- Sida Peng et al. The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv:2302.06590, 2023. URL https://arxiv.org/abs/2302.06590. https://arxiv.org/abs/2302.06590
- Tyna Eloundou et al. GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models. arXiv:2303.10130, 2023. URL https://arxiv.org/abs/2303.10130. https://arxiv.org/abs/2303.10130
- Gene M. Amdahl. Validity of the single processor approach to achieving large scale computing capabilities. AFIPS Spring Joint Computer Conference (SJCC), 1967. doi:10.1145/1465482.1465560. https://doi.org/10.1145/1465482.1465560
- John L. Gustafson. Reevaluating Amdahl's law. Communications of the ACM, 1988. doi:10.1145/42411.42415. https://doi.org/10.1145/42411.42415
- Frederick P. Brooks, Jr. The Mythical Man-Month: Essays on Software Engineering (Anniversary Edition). Addison-Wesley, Reading, MA, 1995. URL https://openlibrary.org/isbn/9780201835953. https://openlibrary.org/isbn/9780201835953
- Marcelo Cataldo et al. Identification of coordination requirements: implications for the Design of collaboration and awareness tools. ACM Conference on Computer Supported Cooperative Work (CSCW), 2006. doi:10.1145/1180875.1180929. https://doi.org/10.1145/1180875.1180929
- Yubin Kim et al. Towards a Science of Scaling Agent Systems. arXiv:2512.08296, 2025. URL https://arxiv.org/abs/2512.08296. https://arxiv.org/abs/2512.08296
- Anthropic. How we built our multi-agent research system. https://www.anthropic.com/engineering/multi-agent-research-system, 2025. https://www.anthropic.com/engineering/multi-agent-research-system
- Tom Davidson. Could Advanced AI Drive Explosive Economic Growth? Open Philanthropy report, 25 June 2021, 2021. URL https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/. https://www.openphilanthropy.org/research/could-advanced-ai-drive-explosive-economic-growth/
- Hans Moravec. Mind Children: The Future of Robot and Human Intelligence. Harvard University Press, 1988. URL https://openlibrary.org/isbn/9780674576186. https://openlibrary.org/isbn/9780674576186
- Gemini Robotics Team et al. Gemini Robotics: Bringing AI into the Physical World. arXiv:2503.20020, 2025. URL https://arxiv.org/abs/2503.20020. https://arxiv.org/abs/2503.20020
- Davidson and Hadshar. The Industrial Explosion. https://www.forethought.org/research/the-industrial-explosion, 2025. https://www.forethought.org/research/the-industrial-explosion

</details>

---

[← 8. Agents must be watched](08-agents-must-be-watched.md) · [Contents](../README.md#contents) · [10. AI changes how work is organised →](10-ai-changes-how-work-is-organised.md)
