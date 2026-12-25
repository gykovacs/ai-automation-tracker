# 19. How the hurdles act together

*Part VII. Taken together*

> The reasons interact.
> This part asks how they act together, which of them carry the weight, and what the strongest answer to them, redesigning the work, can and cannot do.

Each chapter so far made one argument.
Taken together, the reasons do more than add up: work must clear all of them at once, most of them draw on the same few people, and several grow as AI does more.
This chapter sets out how they interact, weighs the strongest answer, which is that work can be redesigned, and ranks the reasons by weight.
The first, third and fifth entries are the three hypotheses of the introduction; the second is the answer of redesign, the fourth the mechanism of the pool, the sixth the hurdles that capability does not lower, and the seventh a limit that may grow with it.

**Entries**

- [All the hurdles must be cleared at once](#all-the-hurdles-must-be-cleared-at-once)
- [Work can be redesigned around a hurdle, but not around all of them](#work-can-be-redesigned-around-a-hurdle-but-not-around-all-of-them)
- [The hurdles compete for the same few people](#the-hurdles-compete-for-the-same-few-people)
- [Attention works like a queue](#attention-works-like-a-queue)
- [Many hurdles grow with AI activity](#many-hurdles-grow-with-ai-activity)
- [Some hurdles do not fall as capability rises](#some-hurdles-do-not-fall-as-capability-rises)
- [As errors grow rarer, failures grow bigger](#as-errors-grow-rarer-failures-grow-bigger)

## All the hurdles must be cleared at once

*Source of the limit: structural.*

Work that clears most hurdles still needs people for the one it fails, unless the work can be redesigned around it.
Each hurdle can look small on its own and still bind in combination.
This is the structure of Kremer’s O-ring theory, named after the seal whose failure destroyed the Challenger shuttle, in which one failed part spoils the whole ([Kremer, 1993](https://doi.org/10.2307/2118400)), applied to the conditions of autonomy rather than to the quality of workers.
It is a hypothesis, and it has not been tested.

**Example.** Cruise’s driverless taxis drove themselves most of the time, yet by Cruise’s own account a remote-assistance session was opened about every four to five miles, often by the car itself and many resolved before a person looked; assistance was in session for 2–4% of driving time, with roughly one assistant for every 15–20 cars ([CNBC, 2023](https://www.cnbc.com/2023/11/06/cruise-confirms-robotaxis-rely-on-human-assistance-every-4-to-5-miles.html)).

In software, telemetry on more than 500,000 GitHub developers shows three generations of AI coding tools, ending with autonomous agents, raising commits cumulatively by about 240%, but projects by about 80% and releases by only about 30%: the gains shrink at each step that still waits on people.
The authors read this as weak links, with an elasticity of substitution between AI and human effort of about 0.23 in a deliberately stylised calibration ([Demirer et al., 2026](https://www.nber.org/papers/w35275)).

**Tests: what would show the limit giving way**

- **19.1a** · untested · checked 2026-12 — In cross-occupation data, the share of a task automated is predicted as well by the average of hurdle scores as by their minimum. The O-ring (minimum or product) specification should not improve out-of-sample fit by more than 5%.

**Research so far.** The O-ring structure is classic ([Kremer, 1993](https://doi.org/10.2307/2118400)).
Weak links are argued to tame explosive growth ([Jones and Tonetti, 2026](https://www.nber.org/papers/w36050)).
The GitHub telemetry of the example ([Demirer et al., 2026](https://www.nber.org/papers/w35275)) is evidence within one production chain, not across occupations.
The criterion is untested.

<details><summary>References (4)</summary>

- Michael R. Kremer. The O-Ring Theory of Economic Development. The Quarterly Journal of Economics, 1993. doi:10.2307/2118400. https://doi.org/10.2307/2118400
- CNBC. Cruise confirms robotaxis rely on human assistance every 4 to 5 miles. https://www.cnbc.com/2023/11/06/cruise-confirms-robotaxis-rely-on-human-assistance-every-4-to-5-miles.html, 2023. https://www.cnbc.com/2023/11/06/cruise-confirms-robotaxis-rely-on-human-assistance-every-4-to-5-miles.html
- Mert Demirer, Leon Musolff, and Liyuan Yang. Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools. NBER Working Paper w35275, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35275. https://www.nber.org/papers/w35275
- Charles I. Jones and Christopher Tonetti. Past Automation and Future AI: How Weak Links Tame the Growth Explosion. Technical Report w36050, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w36050. https://www.nber.org/papers/w36050

</details>

## Work can be redesigned around a hurdle, but not around all of them

*Source of the limit: structural.*

The strongest answer to the joint requirement is that work is not fixed.
A firm need not clear a hurdle if it can rebuild the work so that the hurdle no longer applies: make the output checkable, split coupled work, standardise what was local, or drop the part of the service that needed a person.
This is how general-purpose technologies have paid off before, and it is why counting today’s tasks understates what AI can take over.
But redesign has limits of its own.
It costs time and investment before it pays, it works on the whole cluster of practices at once rather than on one of them, and it often creates a new check or a new role where it removes an old one.
Some hurdles can be designed away: those of pace, coupling, checkability, cost and much of local knowledge.
Others cannot, because they are not features of the process: whose goals count, who answers for the result, what the law reserves, and a world that keeps moving.
Redesign moves the human share; it does not remove the hurdles that lie outside the process.

**Example.** In one AI-assisted software project, built by one developer who wrote no code by hand, the coding assistant ran past review checkpoints that existed only as conventions.
The process was redesigned so that the checkpoints became enforced gates.
That removed the hurdle of trusting the assistant to follow the process, but evaluation, needed at every iteration, stayed the binding constraint, even though the developer was also the user and domain expert ([Weber et al., 2026](https://arxiv.org/abs/2610.30916)).

Computers paid off in large US firms that changed organisation and skills with them.
A firm high on information technology, decentralised work organisation and human capital at once had about 7% higher predicted productivity than a firm at the mean on all three, while the mixed combinations did worse than the mean in almost all cases ([Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)).
Redesign worked on the cluster, not on the machine alone.

**Tests: what would show the limit giving way**

- **19.2a** · untested · checked 2026-12 — In firm panels, firms that reorganise whole processes around AI cut human hours per unit of output for the whole process, not only for single tasks, by more than half within five years, and the cut is not offset by new checking, coordination or accountability roles.
- **19.2b** · partly met · checked 2026-12 — Redesigned processes run without a person for the hurdles that lie outside the process (an answerable owner, a legally reserved decision, a changed goal), and this is accepted by courts, regulators and customers. *Evidence:* Met in part, for driving for hire: in Britain an authorised self-driving entity, a firm, answers for the driving ([UK Parliament, 2024](https://www.legislation.gov.uk/ukpga/2024/10)); elsewhere the EU AI Act requires oversight of high-risk systems by natural persons ([European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)); and in Utah’s prescription pilot two clinicians usually review each renewal, and fewer than 600 of 2,317 requests were completed by AI ([KUER, 2026](https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics)).

**Research so far.** Redesign is how earlier general-purpose technologies paid off: electric power raised factory productivity only after factories were rebuilt around it ([David, 1990](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html)), and computers paid off in the firms of the example ([Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)).
The investment in such redesign is largely unmeasured, so measured productivity first understates and later overstates the gain; for software, with an intangible multiplier of \$10, adjusted productivity was estimated at 18.2% above the measured level at the start of 2017 ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).
That AI’s largest gains will come from redesigning whole systems rather than from single tasks has been argued at book length ([Agrawal et al., 2022](https://openlibrary.org/isbn/9781647824198)); it was not read, and nothing specific is used from it.
For AI, the one documented case of redesign is the software project of the example ([Weber et al., 2026](https://arxiv.org/abs/2610.30916)).
The nearest case to a process run without a person is Utah’s pilot of AI prescription renewals, in which clinicians still review the renewals ([KUER, 2026](https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics)).
No firm panel measures whole-process human hours after AI redesign, so the first criterion is untested.
The second is met in part, for driving for hire: under Britain’s Automated Vehicles Act an authorised self-driving entity, a firm, answers for the driving, and US robotaxis carry passengers with no named person approving each ride ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887); [Swiss Re, 2026](https://www.swissre.com/reinsurance/insights/waymo-safety.html)).
Elsewhere it is not met: the EU AI Act requires oversight of high-risk systems by natural persons, and no court, regulator or market has accepted a process with no answerable party at all.

<details><summary>References (10)</summary>

- Barbara Weber, Olaf Zimmermann, and Marco Franceschetti. When Code Gets Cheap, Evaluation Gets Scarce: An Experience Report on AI-Assisted Agile Software Engineering. arXiv:2610.30916, 2026. URL https://arxiv.org/abs/2610.30916. https://arxiv.org/abs/2610.30916
- Timothy F. Bresnahan, Erik Brynjolfsson, and Lorin M. Hitt. Information Technology, Workplace Organization, and the Demand for Skilled Labor: Firm-Level Evidence. The Quarterly Journal of Economics, 2002. doi:10.1162/003355302753399526. https://doi.org/10.1162/003355302753399526
- UK Parliament. Automated Vehicles Act 2024. https://www.legislation.gov.uk/ukpga/2024/10, 2024. URL https://www.legislation.gov.uk/ukpga/2024/10. https://www.legislation.gov.uk/ukpga/2024/10
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- KUER. Utah AI prescription pilot (Doctronic) results and concerns. https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics, 2026. URL https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics. https://www.kuer.org/health/2026-10-22/utah-ai-prescription-pilot-doctronics
- Paul A. David. The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox. American Economic Review, 80 (2): 355–361, 1990. URL https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html. https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html
- Erik Brynjolfsson, Daniel Joseph Rock, and Chad Syverson. The Productivity J-Curve: How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 2020. doi:10.1257/mac.20180386. https://doi.org/10.1257/mac.20180386
- Agrawal, Gans, and Goldfarb. Power and Prediction: The Disruptive Economics of Artificial Intelligence. https://openlibrary.org/isbn/9781647824198, 2022. URL https://openlibrary.org/isbn/9781647824198. https://openlibrary.org/isbn/9781647824198
- Kristofer D. Kusano et al. Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 2025. doi:10.1080/15389588.2025.2499887. https://doi.org/10.1080/15389588.2025.2499887
- Swiss Re. How safe is the Waymo Driver today? Swiss Re report, December 2026, 2026. URL https://www.swissre.com/reinsurance/insights/waymo-safety.html. https://www.swissre.com/reinsurance/insights/waymo-safety.html

</details>

## The hurdles compete for the same few people

*Source of the limit: structural.*

Most of the reasons draw on the same scarce resource: the time and attention of people who can judge, decide and answer.
Each demand may look affordable alone; together they compete for a limited pool, and that is where the reasons add up. In the one firm where this has been measured, an AI developer studying its own staff (Anthropic, whose model helped draft this atlas), agents spent most of their session time waiting for a person, and the share of sessions spent on meta-work, mostly managing agents, more than doubled ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).
For review and approval inside a firm, this competition for the same accountable reviewers has been named the span of evaluation ([Baumann and Wu, 2026](https://doi.org/10.2139/ssrn.7630858)); here the same pool also carries the other reasons.
This entry covers the competition between reasons for one set of reviewers, approvers and answerers, not the growth of the total demand on them with activity.

**Example.** In a survey of 203 developers who use AI coding agents, 63% rated at least five of ten supervision tasks as very or extremely demanding, led by understanding code they had not written and tracking changes across files and sessions. 64% often approved at least one kind of agent action without close review, and half sometimes approved code they did not fully understand because rewriting it would take too long ([Wu et al., 2026](https://arxiv.org/abs/2611.10058)).

In Anthropic’s study of its own staff, agents directed by employees worked six hours for every human hour by August 2026.
Interactive sessions were about 80% idle, much of it waiting for a person, and meta-work, mostly managing agents, rose from 10% to 22% of sessions.
Reading all agent output would take even non-technical staff over half their work week, and the median employee spent 20% more time in meetings than a year before, partly because the company grew ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).

**Tests: what would show the limit giving way**

- **19.3a** · untested · checked 2026-12 — When one reason adds demand on a firm’s reviewers and approvers, such as more escalations from agents, the wait in another that draws on the same people, such as the time to a first code review, does not lengthen, measured in firm telemetry over a year.

**Research so far.** The firm-level record is the one in the example ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).
On GDPval, counting expert review, repeated until an output is accepted, turns most of the saving on inference into review cost ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).
This is one firm and one benchmark, and the firm is the maker of the model that helped draft this atlas.
The test is untested: it asks whether demand from one reason lengthens the wait in another for the same people, and no study sets one kind of demand against another’s wait; the firm’s record gives session shares and meeting time, which rose partly because the company grew.
The strongest counter is that these are early-stage numbers in a firm that adopts faster than almost any other.

<details><summary>References (4)</summary>

- Wilmers et al. How employment is changing at Anthropic. https://www.anthropic.com/research/employment-at-anthropic, 2026. https://www.anthropic.com/research/employment-at-anthropic
- Oliver Baumann and Brian Wu. The Agentic Organization: From Span of Control to Span of Evaluation. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.7630858. https://doi.org/10.2139/ssrn.7630858
- Yinan Wu et al. From Delegation to Action Approval: An Exploratory Study of Developers' Practices in Collaborating with AI Coding Agents. arXiv:2611.10058, 2026. URL https://arxiv.org/abs/2611.10058. https://arxiv.org/abs/2611.10058
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374

</details>

## Attention works like a queue

*Source of the limit: structural.*

Requests for a person’s judgement arrive unevenly.
When the people who must answer are busy most of the time, waiting times grow slowly at first and then explode as they near full load ([Kingman, 1961](https://doi.org/10.1017/s0305004100036094)).
Each switch between tasks costs time ([Monsell, 2003](https://doi.org/10.1016/s1364-6613(03)00028-7)) and leaves attention behind on the last one ([Leroy, 2009](https://doi.org/10.1016/j.obhdp.2009.04.002)), and frequent interruptions raise stress and effort even when people keep pace ([Mark et al., 2008](https://doi.org/10.1145/1357054.1357072)).
Models write far faster than people read: people process information at about ten bits per second ([Zheng and Meister, 2024](https://arxiv.org/abs/2408.10234)), so a chain of agents that multiplies the messages a person must read is paced by reading, not writing.
The human pool therefore needs slack, and adding a little more AI activity to a nearly full pool can stall the whole system suddenly.
Such thresholds have been measured only for queues outside AI; none has been measured for AI.
This entry covers how load turns into delay, not that the reasons share one pool of people.

**Example.** A simulation of a hypothetical acute hospital in England found that bed shortages begin to appear once average occupancy passes about 85%, and that at 90% or more a hospital faces regular shortages and periodic crises, though on average beds are still free ([Bagust et al., 1999](https://doi.org/10.1136/bmj.319.7203.155)).

Real wards show such a threshold.
In the discharge records of 82,280 high-risk patients in 83 German hospitals in 2004 and 2005, departmental occupancy had no measurable effect on deaths in the first seven days below a tipping point of about 92.5%, but above it the risk of death rose, and occupancy accounted for one in seven deaths among the patients who met it.
The authors trace the tipping point to staff who have used up their slack and are forced to ration care ([Kuntz et al., 2014](https://doi.org/10.1287/mnsc.2014.1917)).

**Tests: what would show the limit giving way**

- **19.4a** · untested · checked 2026-12 — In code-review or approval data, waiting time does not rise convexly as reviewer utilisation approaches 90%. Test: fit a Kingman-type curve to time-to-first-review against reviewer load.

**Research so far.** Heavy-traffic queueing gives waiting times that explode as utilisation nears one ([Kingman, 1961](https://doi.org/10.1017/s0305004100036094)).
Switch costs are real ([Monsell, 2003](https://doi.org/10.1016/s1364-6613(03)00028-7)), and attention residue lowers performance on the next task ([Leroy, 2009](https://doi.org/10.1016/j.obhdp.2009.04.002)); neither could be read in full, so no numbers are used.
In one experiment, interrupted people worked faster, at the cost of stress and effort ([Mark et al., 2008](https://doi.org/10.1145/1357054.1357072)).
An idle share of about 80% in agent sessions fits agents queueing for people, though interactive sessions are also idle by design while a person reads or thinks, so it does not show a queue ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).
Agent-authored pull requests, most of them merged and many only after human changes, feed the review queue as human ones do ([Watanabe et al., 2026](https://doi.org/10.1145/3798166)).
In vendor telemetry, the median wait for a first review rose 156.6% between each team’s quarters of lowest and highest AI adoption ([Faros AI, 2026](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)).
That fits a queue, but reviewer load was not measured, so no curve can be fitted.

Where the load grows steadily rather than in bursts, the pool can stretch, and the strain shows in thinner checks rather than longer waits.
At ICLR, a machine-learning conference, reviewed submissions rose from 1,565 in 2019 to 19,474 in 2026, and reviews written from 4,764 to 75,859, so reviews per paper stayed near four, partly because from 2025 every submission needed an author registered to review.
Per-report measures did not keep up: mean review length fell from its 2022 peak of 507 words to 439 in 2026, and mean reviewer confidence fell from 3.77 to 3.62.
The author notes that this is not a causal test, because the growth in submissions, the reviewing rule and a trial of AI feedback on reviews coincide ([Gan, 2026](https://arxiv.org/abs/2607.20807)).

No study has fitted queueing curves to AI review data.
The criterion is untested.

<details><summary>References (11)</summary>

- J. F. C. Kingman. The single server queue in heavy traffic. Mathematical Proceedings of the Cambridge Philosophical Society, 1961. doi:10.1017/s0305004100036094. https://doi.org/10.1017/s0305004100036094
- Stephen Monsell. Task switching. Trends in Cognitive Sciences, 2003. doi:10.1016/s1364-6613(03)00028-7. https://doi.org/10.1016/s1364-6613(03)00028-7
- Sophie Leroy. Why is it so hard to do my work? The challenge of attention residue when switching between work tasks. Organizational Behavior and Human Decision Processes, 2009. doi:10.1016/j.obhdp.2009.04.002. https://doi.org/10.1016/j.obhdp.2009.04.002
- Gloria Mark, Daniela Gudith, and Ulrich Klocke. The Cost of Interrupted Work: More Speed and Stress. CHI 2008, 2008. doi:10.1145/1357054.1357072. https://doi.org/10.1145/1357054.1357072
- Jieyu Zheng and Markus Meister. The Unbearable Slowness of Being: Why do we live at 10 bits/s? arXiv:2408.10234, 2024. URL https://arxiv.org/abs/2408.10234. https://arxiv.org/abs/2408.10234
- A Bagust, Michael Place, and John William Posnett. Dynamics of bed use in accommodating emergency admissions: stochastic simulation model. BMJ, 1999. doi:10.1136/bmj.319.7203.155. https://doi.org/10.1136/bmj.319.7203.155
- Ludwig Kuntz, Roman Mennicken, and Stefan Scholtes. Stress on the Ward: Evidence of Safety Tipping Points in Hospitals. Management Science, 2014. doi:10.1287/mnsc.2014.1917. https://doi.org/10.1287/mnsc.2014.1917
- Wilmers et al. How employment is changing at Anthropic. https://www.anthropic.com/research/employment-at-anthropic, 2026. https://www.anthropic.com/research/employment-at-anthropic
- M Watanabe et al. On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub. ACM Transactions on Software Engineering and Methodology, 2026. doi:10.1145/3798166. https://doi.org/10.1145/3798166
- Faros AI. AI Engineering Report 2026: The Acceleration Whiplash. https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf, 2026. URL https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf. https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf
- Li Gan. Execution and Evaluation: Task Content, Labor Demand, and the Evaluator Pipeline. arXiv:2607.20807, 2026. URL https://arxiv.org/abs/2607.20807. https://arxiv.org/abs/2607.20807

</details>

## Many hurdles grow with AI activity

*Source of the limit: structural.*

More AI activity produces more decisions, more collisions, more output to check, more artefacts to maintain and a faster-moving world, and replacing juniors with AI shrinks the supply of trained experts and fresh human works.
The attention needed per unit of output falls, but where output grows faster, the total rises: Jevons’ paradox, applied to human attention.
After AI coding tools, far more code was written ([He et al., 2025](https://arxiv.org/abs/2511.04427)), and in a telemetry study of GitHub developers, interactive coding agents raised lines of code by 958% but releases by only 20%, while developers deleted 12.2 times as many lines as before and added 7.0 times as many: AI lets them try far more, and human review filters most of it out ([Demirer et al., 2026](https://www.nber.org/papers/w35275)); scientists using language models post more papers whose polish says less about their quality ([Kusumegi et al., 2025](https://doi.org/10.1126/science.adw3000)).
Capability wears some hurdles down while activity builds others up, and keeping agents under control may grow with capability itself.
Hurdles that rest on a stock that feeds itself, such as trust, the supply of trained experts or the flow of fresh human work, may hold for a while and then give way quickly once activity has run them down.
The result is a race, not a march.
This entry covers how the total demand on human attention scales with output.

**Example.** From January to August 2026, arXiv’s mathematics listings rose by a third over the same months of 2025, from 35,307 to 47,127, about 12% above a counterfactual built from other fields, and single-author submissions rose by 55%. arXiv had already tightened who may post, citing an “unsustainable increase in nonscientific submissions”, higher rejection rates and the burden on its staff; the authors stress that their method finds the surge, not the share caused by AI ([Nee et al., 2026](https://arxiv.org/abs/2609.04872)).

Across 168,553 authors on arXiv, bioRxiv and SSRN, those who began drafting with language models posted 36.2%, 52.9% and 59.8% more preprints a month than comparable non-adopters.
In human-written papers, more complex prose went with a higher chance of publication; in papers written with a model the relation reversed, so polish stopped signalling merit, and reviewers had more to sort on substance ([Kusumegi et al., 2025](https://doi.org/10.1126/science.adw3000)).

**Tests: what would show the limit giving way**

- **19.5a** · untested · checked 2026-12 — Human checking effort per accepted unit of output falls by at least as much as output rises. Test: review hours per merged change stay constant or fall as AI-assisted changes double, in repository panels.
- **19.5b** · untested · checked 2026-12 — Self-feeding stocks (trust, trained experts, fresh human works) decline linearly with AI use, with no threshold, in panel data.

**Research so far.** Code volume rose far more than shipped work after AI tools.
In open-source projects, code volume rose after adoption while warnings and complexity stayed high ([He et al., 2025](https://arxiv.org/abs/2511.04427)).
In vendor telemetry, time in review, merges with no review at all and bugs per developer all rose with AI adoption; this is elapsed time rather than reviewer hours, and the report is not peer-reviewed ([Faros AI, 2026](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)).
Hiring of young workers is falling in AI-exposed occupations where AI substitutes ([Brynjolfsson et al., 2025](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine)), which shrinks the stock of future checkers.
The strongest counter is a null maintenance trial ([Borg et al., 2025](https://arxiv.org/abs/2507.00788)), which suggests that AI-written code need not be harder for the next developer to change, at least for a small feature in the short term.
No threshold for a self-feeding stock has been measured, so the second criterion is untested too.

<details><summary>References (7)</summary>

- Hao He et al. Speed at the Cost of Quality: How Cursor AI Increases Short-Term Velocity and Long-Term Complexity in Open-Source Projects. arXiv:2511.04427, 2025. URL https://arxiv.org/abs/2511.04427. https://arxiv.org/abs/2511.04427
- Mert Demirer, Leon Musolff, and Liyuan Yang. Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools. NBER Working Paper w35275, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35275. https://www.nber.org/papers/w35275
- Keigo Kusumegi et al. Scientific production in the era of large language models. Science, 2025. doi:10.1126/science.adw3000. https://doi.org/10.1126/science.adw3000
- Xiaoshn Nee, Haobo Zhong, and Xiaomin Ni. The Generative AI Gold Rush in Theoretical and Computational Research. arXiv:2609.04872, 2026. URL https://arxiv.org/abs/2609.04872. https://arxiv.org/abs/2609.04872
- Faros AI. AI Engineering Report 2026: The Acceleration Whiplash. https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf, 2026. URL https://pages.faros.ai/hubfs/AI\_Engineering\_Report\_2026\_The\_Acceleration\_Whiplash\_Faros.pdf. https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf
- Brynjolfsson, Chandar, and Chen. Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine, 2025. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine
- Markus Borg et al. Echoes of AI: Investigating the Downstream Effects of AI Assistants on Software Maintainability. arXiv:2507.00788, 2025. URL https://arxiv.org/abs/2507.00788. https://arxiv.org/abs/2507.00788

</details>

## Some hurdles do not fall as capability rises

*Source of the limit: institutional.*

Whose goals count, who answers for a decision, what the law reserves, what society chooses, and the unpredictable part of change are not lowered directly by better AI.
They move only if laws, norms or ownership change, which capability and accumulated evidence can influence but do not decide, and such changes take years.
The entries marked † are the opposite case: they rest partly on present capability, and they will weaken as it improves.

**Example.** A United States appeals court refused copyright to a picture made by an AI because copyright requires a human author: however good the picture, the law reserves authorship to people ([United States Court of Appeals for the District of Columbia Circuit, 2025](https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf)).

Britain’s highest court gave the same answer for patents, in a case brought by the same applicant.
In December 2023 the UK Supreme Court held that an inventor under the Patents Act 1977 must be a natural person, so the AI system DABUS could not be named on two applications, for a food or drink container and an emergency light beacon.
It decided on the assumption that the machine had made the inventions on its own, and set aside, as a question of policy, whether such inventions should be patentable ([Court, 2023](https://www.supremecourt.uk/cases/uksc-2021-0201)).

**Tests: what would show the limit giving way**

- **19.6a** · untested · checked 2026-12 — Within three years of a capability or safety record meeting a regulator’s own stated threshold, the rules on liability, licensing or copyright change to match it.

**Research so far.** No jurisdiction grants AI legal capacity of its own, even though an algorithm can already lawfully control an American limited liability company ([LoPucki, 2018](https://journals.library.wustl.edu/lawreview/article/id/3143/)).
Law moved in 2026 by ordinary litigation, not by capability.
An appeals court decided the first case on AI training data as ordinary copyright law ([United States Court of Appeals for the Third Circuit, 2026](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)).
Export rules changed by executive rule-making ([Bureau of Industry and Security, 2026](https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm)).
Neither change turned on what AI can do.
Driving is the nearest case: rules on driverless vehicles changed through permits and rule-making, and a British statute set its own safety threshold before any record met it ([UK Parliament, 2024](https://www.legislation.gov.uk/ukpga/2024/10)).
Its June 2026 consultation on that threshold says that deployments abroad already perform better than an average human driver, citing Waymo’s 56.7 million miles, but holds them to a careful and competent driver, a higher standard whose behaviours it is still setting out (p. 12) ([Department for Transport, 2026](https://assets.publishing.service.gov.uk/media/6a79a68429aec7cd59ccc07a/automated-vehicles-statement-safety-principles.pdf)).
No regulator has stated a threshold for liability or copyright.
The criterion is untested.

<details><summary>References (7)</summary>

- United States Court of Appeals for the District of Columbia Circuit. Thaler v. Perlmutter, No. 23-5233 (D.C. Cir., 18 March 2025). https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf, 2025. https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf
- UK Supreme Court. Thaler v Comptroller-General of Patents, Designs and Trade Marks \[2023\] UKSC 49. https://www.supremecourt.uk/cases/uksc-2021-0201, 2023. URL https://www.supremecourt.uk/cases/uksc-2021-0201. https://www.supremecourt.uk/cases/uksc-2021-0201
- LoPucki. Algorithmic Entities. https://journals.library.wustl.edu/lawreview/article/id/3143/, 2018. URL https://journals.library.wustl.edu/lawreview/article/id/3143/. https://journals.library.wustl.edu/lawreview/article/id/3143/
- United States Court of Appeals for the Third Circuit. Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc. (3d Cir. 2026). https://www2.ca3.uscourts.gov/opinarch/252153p.pdf, 2026. https://www2.ca3.uscourts.gov/opinarch/252153p.pdf
- Bureau of Industry and Security. Revision to License Review Policy for Advanced Computing Commodities (Final rule, 91 FR 1684, FR Doc. 2026-00789). https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm, 2026. https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm
- UK Parliament. Automated Vehicles Act 2024. https://www.legislation.gov.uk/ukpga/2024/10, 2024. URL https://www.legislation.gov.uk/ukpga/2024/10. https://www.legislation.gov.uk/ukpga/2024/10
- Department for Transport. Automated Vehicles: Statement of Safety Principles Consultation (CP 1598). https://assets.publishing.service.gov.uk/media/6a79a68429aec7cd59ccc07a/automated-vehicles-statement-safety-principles.pdf, 2026. URL https://assets.publishing.service.gov.uk/media/6a79a68429aec7cd59ccc07a/automated-vehicles-statement-safety-principles.pdf. https://assets.publishing.service.gov.uk/media/6a79a68429aec7cd59ccc07a/automated-vehicles-statement-safety-principles.pdf

</details>

## As errors grow rarer, failures grow bigger

*Source of the limit: structural.*

As models improve, their errors become rarer.
But the errors that remain may be the hardest to catch: they come with confidence and no warning, they pass a human check that has learned to trust the model, and they spread further, because a model that has earned trust is given more reach and is shared by more users.
So the number of failures falls while the cost of the worst ones may rise, which would make this one of the few limits that grows with capability.
It is a hypothesis about capability, trust and reach together; each link has evidence, but their joint effect has not been measured.
It combines four links: a model that does not know when it is wrong and a watch weakened by trust hide the error, and wider reach and shared models spread it.

**Example.** Boeing classed an unintended activation of MCAS, a new automatic trim function on the 737 MAX, as a “major” hazard of remote probability, on the assumption that pilots would recognise it as a runaway stabiliser and act at once; when the function was extended to low speeds in 2016, the classification was kept.
In October 2018 and March 2019 an erroneous reading from one angle-of-attack sensor set it off together with several other alerts, the crews did not respond as assumed, and 346 people died.
The NTSB found that the assumptions had not accounted for the effect of multiple alerts on pilots (pp. 2–8) ([National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf)).

Finance shows the same arc.
Long-Term Capital Management earned about 40% a year after fees in 1995 and 1996, and on the strength of that record and its principals’ stature its investors and lenders accepted minimal disclosure.
When it returned \$2.7 billion to investors at the end of 1997 it kept its positions, so that by August 1998 more than \$125 billion of assets rested on \$4.8 billion of capital, a leverage of more than 25 to 1.
After Russia’s default its losses “greatly exceeded what conventional risk models, estimated during more stable periods, suggested were probable”: \$1.8 billion in August alone, until fourteen firms put in about \$3.6 billion to avert a default ([on Financial Markets, 1999](https://www.cftc.gov/sites/default/files/tm/tmhedgefundreport.htm)).

**Tests: what would show the limit giving way**

- **19.7a** · partly met · checked 2026-12 — Across at least three successive versions of one model family, released over at least a year, the confidence the model states separates its right from its wrong answers no worse as its accuracy rises (the AUROC of confidence does not fall), and its confidence on the errors that remain falls. This holds on two held-out benchmarks, one of them formal reasoning or professional work. *Evidence:* Met in part, on one benchmark: on 1,500 MMLU items the AUROC of Opus rose from .708 (4.1) to .798 (4.5) and held at about .80 through 4.7 as accuracy rose, and its confidence on persisting errors fell from 89.1 to 81.2, though not from 4.5 to 4.7; Gemma’s larger gain came from removing errors ([Cacioli, 2026](https://arxiv.org/abs/2605.06673)). No second benchmark follows the same versions.
- **19.7b** · untested · checked 2026-12 — In incident records that count both exposure (miles, decisions or users) and harm (deaths, injuries, money lost or people affected), kept for at least five years, the harm per AI-caused incident does not rise as the reach of the systems involved grows, and the largest incident of each year does not grow faster than reach.

**Research so far.** Each link has evidence; the chain as a whole does not.
On confidence, scaling and shaping (instruction tuning and human feedback) made language models more often right, but in the GPT, LLaMA and BLOOM families they also traded answers once declined for plausible wrong ones: avoidance almost disappeared for GPT-4, incorrectness did not fall as correctness rose, and human supervisors, mostly non-experts, often took wrong answers to hard questions for right ones, so that the authors call relying on human oversight of these systems “a hazard” (pp. 64–68) ([Zhou et al., 2024](https://doi.org/10.1038/s41586-024-07930-y)).
On the check, a meta-analysis of 18 experiments found that a higher degree of automation improved routine performance (Kendall’s *τ = .51*) but worsened performance when the automation failed (*τ = -.34*), the more so (*+.68* and *-.90*) when automation moved from analysing information to choosing actions; its authors call this the lumberjack effect, “the higher they are, the farther they fall” (pp. 477, 483–484) ([Onnasch et al., 2013](https://doi.org/10.1177/0018720813501549)).
That the most successful automated systems, with rare need for intervention, may need the greatest investment in their operators was argued long ago (p. 777) ([Bainbridge, 1983](https://doi.org/10.1016/0005-1098(83)90046-8)).
On reach, more capable models act more alike.
In simulated markets the correlation of seven models’ trading, net of their response to prices, rose with general capability and not with a shared provider (*t = 3.94* to *4.88*, 21 pairs), and when every agent read the same misleading commentary, price errors at full participation reached five to seven times those of a market of noise traders (pp. 5, 7) ([Ross et al., 2026](https://arxiv.org/abs/2609.04373)).
No incident record yet sets harm per incident against reach.
The AI Incident Database draws on media reports and has no exposure denominator; for driverless cars in California, where one exists, incidents per million miles drifted down (not significantly) while counts stayed flat, and a severity-weighted series rose only marginally (*p = .078*), on a field that does not code known fatal crashes as severe (pp. 9, 32–33) ([Abraham et al., 2026](https://arxiv.org/abs/2604.19914)).
So the second criterion is untested.

The strongest counter-evidence is that confidence can improve with capability.
On 1,500 MMLU items the AUROC of Anthropic’s Opus models rose from .708 (version 4.1) to .798 (4.5) and held at about .80 through 4.7 as accuracy rose, and on the errors that persisted Opus 4.5 stated lower confidence than 4.1 (81.2 against 89.1); but this is one benchmark and one prompt, the step from 4.5 to 4.7 brought no such fall, and Gemma’s larger gain came from removing errors rather than doubting those left (pp. 6–7) ([Cacioli, 2026](https://arxiv.org/abs/2605.06673)).
So the first criterion is met in part.
Driving is the field counter: injury crashes fell as robotaxi reach grew ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)), and staged rollouts cap the reach of any one change ([CrowdStrike, 2024](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf)).
Both examples also failed on an assumption about the world rather than because the system improved; the entry claims only that capability, trust and reach together make such assumptions costlier to get wrong.

So far the hypothesis rests on its parts: the record of automation and one cross-family study support it, the one measurement of confidence across versions runs against it, and no incident record yet links the cost of failures to reach.

<details><summary>References (10)</summary>

- National Transportation Safety Board. Assumptions Used in the Safety Assessment Process and the Effects of Multiple Alerts and Indications on Pilot Performance (Safety Recommendation Report ASR-19-01). https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf, 2019. URL https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf. https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf
- President's Working Group on Financial Markets. Hedge Funds, Leverage, and the Lessons of Long-Term Capital Management. https://www.cftc.gov/sites/default/files/tm/tmhedgefundreport.htm, 1999. URL https://www.cftc.gov/sites/default/files/tm/tmhedgefundreport.htm. https://www.cftc.gov/sites/default/files/tm/tmhedgefundreport.htm
- Jon-Paul Cacioli. The Metacognitive Profile Atlas: Domain-level confidence discrimination in 33 frontier LLMs on MMLU. arXiv:2605.06673, 2026. URL https://arxiv.org/abs/2605.06673. https://arxiv.org/abs/2605.06673
- Lexin Zhou et al. Larger and more instructable language models become less reliable. Nature, 2024. doi:10.1038/s41586-024-07930-y. https://doi.org/10.1038/s41586-024-07930-y
- Linda Onnasch et al. Human Performance Consequences of Stages and Levels of Automation: An Integrated Meta-Analysis. Human Factors The Journal of the Human Factors and Ergonomics Society, 2013. doi:10.1177/0018720813501549. https://doi.org/10.1177/0018720813501549
- Lisanne Bainbridge. Ironies of automation. Automatica, 1983. doi:10.1016/0005-1098(83)90046-8. https://doi.org/10.1016/0005-1098(83)90046-8
- Jillian Ross et al. Why Better Models Can Create Riskier Systems: Evidence from LLM Agents in Financial Markets. arXiv:2609.04373, 2026. URL https://arxiv.org/abs/2609.04373. https://arxiv.org/abs/2609.04373
- Sophia Abraham et al. AI Incident Monitoring through a Public Health Lens. arXiv:2604.19914, 2026. URL https://arxiv.org/abs/2604.19914. https://arxiv.org/abs/2604.19914
- Kristofer D. Kusano et al. Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 2025. doi:10.1080/15389588.2025.2499887. https://doi.org/10.1080/15389588.2025.2499887
- CrowdStrike. External Technical Root Cause Analysis: Channel File 291. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf, 2024. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf

</details>

## Which reasons carry the weight

The chapters are not equally strong, and they do not limit the same thing.
Some limit *whether* work can run without people, some *how much* human work remains, some *how fast* automation comes, and some *how well* it goes.
And their source differs, as each entry states: structural, institutional, market or capability (the section on how to read the atlas defines them).
Of the 88 entries of the reasons, 60 are structural, 19 institutional, 4 market and 5 capability (the three claims about pay in Chapter [21](21-what-being-needed-is-worth.md) are counted apart); 7 carry the † in their title and four more in part of their text.
The ranking below follows the evidence only in part, and is open to dispute.

- **Load-bearing.** Checking (Chapter [9](09-trust-must-be-earned-outside-the.md)), wherever no independent test exists: someone must judge the result. Structural, with the most direct cost evidence, from one benchmark scenario with 2025 models: review time, not inference, dominated the cost of AI work, though that scenario has an expert read every output. Accountability (Chapter [11](11-accountability-stays-with-people.md)): load-bearing under duties of care and named-manager rules, where someone must answer for the result. Under strict liability and in driving for hire it has already given way to firms, and two of the atlas’s three met tests are there. A firm can answer, with people behind it as owners and principals (*Someone must own the risk of the venture*), so this reason keeps people at the edge of the work more surely than inside it. Purpose (Chapter [1](01-purpose-comes-from-people.md)) and the moving world (Chapter [2](02-the-world-keeps-moving.md)): structural; they make a human role likely at any level of capability, but not a large one, since one person can set goals for a great deal of work. The single pool of attention (*The hurdles compete for the same few people*) and the hurdles that grow with activity (this chapter): structural if the measurements generalise, but so far measured in one firm and in software. The setting of caution (Chapter [3](03-decisions-no-data-can-settle.md), *No single balance of false alarms and misses fits every use*), although its chapter is otherwise bounded: no data say what a miss costs against a false alarm, so someone must choose the balance for every use, not only for rare decisions; the right balance moves with crises, cycles and new evidence while a model’s moves only when its provider changes it, so it cannot be set once; and each new setting falls to the same few people who check and answer for the work.
- **Real but bounded.** Decisions without data (Chapter [3](03-decisions-no-data-can-settle.md)) and the fragile human in the loop (Chapter [6](06-the-person-in-the-loop-is.md)): structural, but they bind mainly on rare, high-stakes work. The human role in decisions without data is largely that of accountability, with one addition: no track record lets the party who answers hand the decision on. Watching agents (Chapter [7](07-agents-must-be-watched.md)): partly structural, partly a matter of today’s security. Knowledge that never reaches the model (Chapter [4](04-knowledge-that-never-reaches-the-model.md)): partly institutional (data that may not be shared), partly capability-dependent, and open to redesign. The consent of those affected and the preference for people (Chapters [12](12-those-affected-set-the-limits.md)–[13](13-people-prefer-people.md)): institutional; strong where they apply, but they apply to part of the work and can change. Fit and upkeep (Chapters [8](08-the-slowest-part-sets-the-pace.md) and [10](10-systems-must-be-kept-working.md)): structural in form, but the most open to redesign.
- **Delaying or warning.** Cost and adoption (Chapter [14](14-ai-is-not-free.md)): they slow automation and weaken as compute grows. Finite demand (Chapter [15](15-demand-is-finite.md)): it limits how much cheaper output is worth, not whether AI can produce it. Competition (Chapter [16](16-competition-pushes-automation-too-far-too.md)): it speeds automation rather than limiting it, and its limits show later as errors and reversals. Human work as raw material, shared models and dependence on a few providers (Chapters [5](05-human-work-is-ai-s-raw.md)–[18](18-dependence-on-a-few-providers-needs.md)): they say less that automation cannot happen than that it may not last, through thinning commons, correlated failures and fragile providers. 
 If the load-bearing reasons failed, the rest would delay a takeover but not prevent it. If only the minor ones failed, the argument would stand.

&lt;table class="status">&lt;caption>Status of the tests, December 2026.
The tests of what being needed is worth and of the bets on capability are counted apart: in the first a met test means a claim about pay is wrong, in the second that capability continues.
Of the 208 tests of the reasons, 75 (marked † in the text) are thresholds of present capability: 41 of those not met, 6 of those met in part and 28 of those untested.&lt;/caption>&lt;thead>&lt;tr>&lt;th>Question&lt;/th>&lt;th>met&lt;/th>&lt;th>in part&lt;/th>&lt;th>not met&lt;/th>&lt;th>untested&lt;/th>&lt;th>total&lt;/th>&lt;/tr>&lt;/thead>&lt;tbody>&lt;tr>&lt;td>What is the work for, and what must be known?&lt;/td>&lt;td>0&lt;/td>&lt;td>1&lt;/td>&lt;td>19&lt;/td>&lt;td>28&lt;/td>&lt;td>48&lt;/td>&lt;/tr>&lt;tr>&lt;td>Can we trust what was done?&lt;/td>&lt;td>0&lt;/td>&lt;td>6&lt;/td>&lt;td>26&lt;/td>&lt;td>14&lt;/td>&lt;td>46&lt;/td>&lt;/tr>&lt;tr>&lt;td>Who stands behind it?&lt;/td>&lt;td>2&lt;/td>&lt;td>5&lt;/td>&lt;td>11&lt;/td>&lt;td>16&lt;/td>&lt;td>34&lt;/td>&lt;/tr>&lt;tr>&lt;td>Does it pay?&lt;/td>&lt;td>0&lt;/td>&lt;td>4&lt;/td>&lt;td>20&lt;/td>&lt;td>15&lt;/td>&lt;td>39&lt;/td>&lt;/tr>&lt;tr>&lt;td>Does it last?&lt;/td>&lt;td>1&lt;/td>&lt;td>4&lt;/td>&lt;td>11&lt;/td>&lt;td>15&lt;/td>&lt;td>31&lt;/td>&lt;/tr>&lt;tr>&lt;td>Taken together&lt;/td>&lt;td>0&lt;/td>&lt;td>2&lt;/td>&lt;td>0&lt;/td>&lt;td>8&lt;/td>&lt;td>10&lt;/td>&lt;/tr>&lt;tr>&lt;td>All reasons&lt;/td>&lt;td>3&lt;/td>&lt;td>22&lt;/td>&lt;td>87&lt;/td>&lt;td>96&lt;/td>&lt;td>208&lt;/td>&lt;/tr>&lt;tr>&lt;td>What being needed is worth&lt;/td>&lt;td>0&lt;/td>&lt;td>0&lt;/td>&lt;td>0&lt;/td>&lt;td>8&lt;/td>&lt;td>8&lt;/td>&lt;/tr>&lt;tr>&lt;td>Will capability itself stall?&lt;/td>&lt;td>3&lt;/td>&lt;td>4&lt;/td>&lt;td>2&lt;/td>&lt;td>6&lt;/td>&lt;td>15&lt;/td>&lt;/tr>&lt;/tbody>&lt;/table>

The questions that would decide the matter are those of the load-bearing reasons, and most of them are open.
Checking falls if an AI judge from a different model family agrees with outcome-based grades as well as two independent experts agree with each other (untested), or if a certified procedure can hand at least 90% of agent work to an AI judge while staying within the error of human graders (not met).
Accountability falls if, under negligence, a court holds a firm liable for an AI decision that no named person approved (untested: robotaxi claims are settled by insurers, not decided in court, though the related test for licensed activities is met for driving for hire in the United States).
The single pool falls if added demand from one reason does not lengthen the wait in another that draws on the same people (untested: the one firm with telemetry reports session shares and meeting time, not waits), and the growth of the hurdles if review hours per accepted change stay flat as output doubles (untested).
The joint requirement falls if the share of a task that is automated is predicted as well by the average of its hurdles as by the weakest (untested).
And redesign defeats the argument if firms that rebuild whole processes around AI cut their human hours per unit of output without new checking, coordination or accountability roles taking them up (untested).
These are the questions to watch.
Where AI can take over, what remains for people and what that remaining work is worth follow in Part VIII (Chapters [20](20-where-ai-can-take-over-and.md) and [21](21-what-being-needed-is-worth.md)).

## Where the chapter stands

The joint requirement (*All the hurdles must be cleared at once*) and the queue (*Attention works like a queue*) remain untested: the joint prediction has not been tested at all, and for the queue the one firm-level idle share fits it but does not show it.
The one-pool claim (*The hurdles compete for the same few people*) now has a firm-level measurement at one AI developer: sessions idle most of the time, which fits agents waiting for people, and meta-work doubling.
It also has a benchmark-level one: review time erases most of the inference saving.
Neither sets the demand from one reason against the wait in another, so its test is untested, and the firm is Anthropic, studying its own staff.
The growth claim (*Many hurdles grow with AI activity*) is supported by code-volume evidence and contested by one null trial on maintenance.
The institutional claim (*Some hurdles do not fall as capability rises*) held in part in 2026: the year’s changes to copyright and trade came through courts and rule-making, while driving rules moved over years, partly ahead of the largest safety record.
Redesign (*Work can be redesigned around a hurdle, but not around all of them*) is the strongest counter to the joint requirement; it has paid off for earlier technologies, but the one documented AI case moved the constraint rather than removing it.
For driving for hire, a firm now answers in place of a person, so there a hurdle outside the process has given way in part.
Driving is the counter-case to the joint requirement: in robotaxi areas the hand-back was designed away, a firm answers for the driving, a regulator accepts no named approver, and injury crashes fell, so several hurdles gave way together.
It is the one domain where redesign and law beat the joint requirement, and it took about a decade.
The newest hypothesis (*As errors grow rarer, failures grow bigger*), that the worst failures may grow costlier as errors grow rarer, has evidence for each of its links, from the record of automation and one study across model families, but the one measurement of confidence across model versions runs against it, on one benchmark, and no incident record yet sets the cost of failures against reach: its first test is met in part and its second untested.

## Where the ideas come from

That output can be limited by its weakest input is the O-ring theory of production ([Kremer, 1993](https://doi.org/10.2307/2118400)).
The same weak-link structure among intermediate goods has been used to explain income differences between countries: where a chain has several weak links, “fixing one or two of them will not change the overall strength of the chain” ([Jones, 2011](https://doi.org/10.1257/mac.3.2.1)).
In that calibration, however, the difference between near-Leontief and Cobb-Douglas complementarity “is not nearly as large as the weak link intuition might suggest”, because capital and labour substitute around a weak sector ([Jones, 2011](https://doi.org/10.1257/mac.3.2.1)); this is the strongest form of the redesign counter in the literature.
Recent calibrations find that a small share of tasks that are never automated is enough to turn a growth explosion into growth at the rate at which people improve: with 3% of tasks essential and human, growth eventually falls to that rate ([Jones and Tonetti, 2026](https://www.nber.org/papers/w36050)).
In a model of complementary tasks, automating some of them raises the value of the rest, adoption comes in bundles, and linear exposure indices overstate displacement because what matters is the structure of a job’s bottlenecks, not its average task exposure ([Gans and Goldfarb, 2026](https://www.nber.org/papers/w34639)).
That inputs to a new technology are complements, so that organisation, skills and technology must change together, is the cluster-of-complementarities view ([Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)), and its cost in time is the productivity J-curve ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386); [David, 1990](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html)).
That a fall in the cost of answers makes the capacity for skilled verification bind is formalised in a model in which verified output is limited, task by task, by the lesser of machine output and verification capacity ([Kolb and Caron, 2026](https://arxiv.org/abs/2608.11512)); in one software project, evaluation became the binding constraint even though it was nearly free, because the scarcity lay in whether a check was run at all ([Weber et al., 2026](https://arxiv.org/abs/2610.30916)).
Queueing theory explains why a nearly full pool of attention stalls ([Kingman, 1961](https://doi.org/10.1017/s0305004100036094)).
That agentic delegation inside a firm is limited by a span of evaluation, and that activities sending their exceptions to the same reviewers compete for it, so that adding one can force restrictions on another, has been argued by [Baumann and Wu (2026)](https://doi.org/10.2139/ssrn.7630858), who also note that shared models make exceptions arrive together and that attention unused in a quiet period cannot be stored for a surge; they give propositions, not data.
This chapter builds on that work.
It applies the weak-link structure, which [Gans and Goldfarb (2026)](https://www.nber.org/papers/w34639) apply to tasks, to the conditions of autonomy, and it extends the single pool of review and authorisation that [Baumann and Wu (2026)](https://doi.org/10.2139/ssrn.7630858) describe inside the firm to the other conditions, such as purpose, a moving world, consent and upkeep, with a queueing account of why a nearly full pool stalls.
Neither has been tested directly.
The strongest counter is redesign: the history of general-purpose technologies is a history of work rebuilt around their limits ([David, 1990](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html); [Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)), and much of the apparent joint requirement may dissolve once processes are rebuilt. *Status:* the mechanisms are known; their joint effect on AI and work is untested.

<details><summary>References (11)</summary>

- Michael R. Kremer. The O-Ring Theory of Economic Development. The Quarterly Journal of Economics, 1993. doi:10.2307/2118400. https://doi.org/10.2307/2118400
- Charles I. Jones. Intermediate Goods and Weak Links in the Theory of Economic Development. American Economic Journal: Macroeconomics, 2011. doi:10.1257/mac.3.2.1. https://doi.org/10.1257/mac.3.2.1
- Charles I. Jones and Christopher Tonetti. Past Automation and Future AI: How Weak Links Tame the Growth Explosion. Technical Report w36050, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w36050. https://www.nber.org/papers/w36050
- Gans and Goldfarb. O-Ring Automation. Technical Report w34639, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34639. https://www.nber.org/papers/w34639
- Timothy F. Bresnahan, Erik Brynjolfsson, and Lorin M. Hitt. Information Technology, Workplace Organization, and the Demand for Skilled Labor: Firm-Level Evidence. The Quarterly Journal of Economics, 2002. doi:10.1162/003355302753399526. https://doi.org/10.1162/003355302753399526
- Erik Brynjolfsson, Daniel Joseph Rock, and Chad Syverson. The Productivity J-Curve: How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 2020. doi:10.1257/mac.20180386. https://doi.org/10.1257/mac.20180386
- Paul A. David. The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox. American Economic Review, 80 (2): 355–361, 1990. URL https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html. https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html
- Christophe Kolb and Jim Caron. Cheap, Fallible Cognition and the Political Economy of Expertise. arXiv:2608.11512, 2026. URL https://arxiv.org/abs/2608.11512. https://arxiv.org/abs/2608.11512
- Barbara Weber, Olaf Zimmermann, and Marco Franceschetti. When Code Gets Cheap, Evaluation Gets Scarce: An Experience Report on AI-Assisted Agile Software Engineering. arXiv:2610.30916, 2026. URL https://arxiv.org/abs/2610.30916. https://arxiv.org/abs/2610.30916
- J. F. C. Kingman. The single server queue in heavy traffic. Mathematical Proceedings of the Cambridge Philosophical Society, 1961. doi:10.1017/s0305004100036094. https://doi.org/10.1017/s0305004100036094
- Oliver Baumann and Brian Wu. The Agentic Organization: From Span of Control to Span of Evaluation. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.7630858. https://doi.org/10.2139/ssrn.7630858

</details>

---

[← 18. Dependence on a few providers needs a fallback](18-dependence-on-a-few-providers-needs.md) · [Contents](../README.md#contents) · [20. Where AI can take over, and what remains for people →](20-where-ai-can-take-over-and.md)
