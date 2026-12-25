# 1. Purpose comes from people

*Part I. Why?*

> *Why are we doing this, and who decides?* Every piece of work serves someone’s purpose, and the purpose is set, weighed and changed by people.
> This part asks what the work needs from them before any task can start: a problem worth solving, ground shared with the AI, how good the work must be, weights between those it serves and for the economy as a whole, moral limits, and word of when any of these change.

Every piece of work serves someone’s purpose.
The purpose, the weights between conflicting goals and the moral limits come from the people the work is for, and much of it is never written down.
Nor does it stay put: what people want changes, and only they can say when it has.

**Entries**

- [Which problem to solve is a person’s choice](#which-problem-to-solve-is-a-persons-choice)
- [A request leans on context the AI does not share](#a-request-leans-on-context-the-ai-does-not-share)
- [Only the person who wants the work knows how good it must be](#only-the-person-who-wants-the-work-knows-how-good-it-must-be)
- [When work serves many people, someone must weigh them, and no data say how](#when-work-serves-many-people-someone-must-weigh-them-and-no-data-say-how)
- [What an economy is for is decided by votes, not forecasts](#what-an-economy-is-for-is-decided-by-votes-not-forecasts)
- [Moral limits come from people, not from the model](#moral-limits-come-from-people-not-from-the-model)
- [Some cases no one has decided yet, and someone must](#some-cases-no-one-has-decided-yet-and-someone-must)
- [What people want changes, and only they can say so](#what-people-want-changes-and-only-they-can-say-so)
- [When AI agents shop for people, what the agents prefer shapes what gets sold](#when-ai-agents-shop-for-people-what-the-agents-prefer-shapes-what-gets-sold)

## Which problem to solve is a person’s choice

*Source of the limit: structural.*

Solving a problem is one thing; deciding which problem to solve, for whom and within which limits is another.
Part of the answer exists only in the heads of the people the work is for, and some of it forms only when they see a first draft.
Two clients may both ask for “a faster checkout” and mean different things.
An AI’s goals, including any curiosity built into it, come from its training and its instructions, not from needs it shares with the people the work serves.
So AI can ask, and can propose problems, but the sense of which problems are worth years of effort comes from those people.
Where the purpose is standard and known in advance, this limit is small.
This entry covers the choice of a problem from the needs of the people the work serves, not the choice among untried answers to it.

**Example.** In 1985 Coca-Cola replaced its formula with one that had won taste tests of nearly 200,000 consumers; after 79 days of protest it brought the old one back.
In the company’s own words, what the tests did not show was the bond people felt with their Coca-Cola: the firm had solved a problem of taste, and the problem its customers cared about was another one ([Coca-Cola Company, 2025](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever)).

In a study in which 43 expert researchers each spent about 100 hours carrying out an NLP research idea assigned to them at random, ideas written by a language model had been rated more novel and more promising than experts’ ideas before anyone tried them.
Once carried out, they scored lower on average than the human ideas, the reverse of the earlier ranking: proposing a problem is not the same as knowing which one is worth the work ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).

**Tests: what would show the way open for AI**

- **1.1a** · untested · checked 2026-12 — In a field setting, such as consulting, product or internal tooling, agents set the scope of multi-week projects from a short brief and client dialogue. Clients accept the scope and the result at or above the rate for human teams, and they change the scope no more often.

**Research so far.** On choosing research problems, the strongest counter-evidence is AI scientists.
Kosmos runs for up to 12 hours.
Independent scientists judged 79.4% of the statements in its reports accurate, and collaborators valued a single run at about six months of their own research time ([Mitchener et al., 2025](https://arxiv.org/abs/2511.02824)).
But Kosmos starts from “an open-ended objective and a dataset” that people supply.
Only 57.9% of its synthesis statements were accurate, and the human role “shifts to evaluation and interpretation” ([Mitchener et al., 2025](https://arxiv.org/abs/2511.02824)).
Co-Scientist is built for a “scientist-in-the-loop”, in which scientists state the goal ([Gottweis et al., 2025](https://arxiv.org/abs/2502.18864)).
One of three fully AI-generated papers passed the acceptance threshold of an ICLR 2025 workshop, with a score of 6.33.
None was submitted to a main track ([Yamada et al., 2025](https://arxiv.org/abs/2504.08066)).
The closest test of whether AI chooses problems that prove valuable is the execution study in the example, on seven NLP topics: blind reviewers scored the executed AI ideas lower on excitement, effectiveness, soundness and overall quality, though not on novelty ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).
People set the topics and scoped them to prompting projects, so this is a proxy, but on it the AI ideas fall short.
The scoping test above has not been run in the field.

<details><summary>References (5)</summary>

- Coca-Cola Company. New Coke: the most memorable marketing blunder ever. https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever, 2025. https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever
- Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas. arXiv:2506.20803, 2025. URL https://arxiv.org/abs/2506.20803. https://arxiv.org/abs/2506.20803
- Ludovico Mitchener et al. Kosmos: An AI Scientist for Autonomous Discovery. arXiv:2511.02824, 2025. URL https://arxiv.org/abs/2511.02824. https://arxiv.org/abs/2511.02824
- Juraj Gottweis et al. Accelerating scientific discovery with Co-Scientist. arXiv:2502.18864, 2025. URL https://arxiv.org/abs/2502.18864. https://arxiv.org/abs/2502.18864
- Yutaro Yamada et al. The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search. arXiv:2504.08066, 2025. URL https://arxiv.org/abs/2504.08066. https://arxiv.org/abs/2504.08066

</details>

## A request leans on context the AI does not share

*Source of the limit: structural.*

People say little and rely on what both sides already know: the history of the project, what was agreed last week, what goes without saying.
An AI that lacks this shared ground must ask or guess, and today’s models† ask too rarely and settle early on one reading.
Asking costs the person’s time; guessing costs errors.
Either way, the share of meaning that lives only among people has to come from them.
Where requests are standard, or the background is written down, the limit is small.
This entry covers meaning that someone holds but did not say, not cases that nobody has decided or an agent’s deliberate use of what was left unsaid.

**Example.** At Tenerife in 1977, the KLM co-pilot ended his read-back of the route clearance with “we are now at take-off”.
The controller, who had not been asked for take-off clearance and had not given it, did not understand that they were taking off, and the Spanish investigators listed this “inadequate language” among the factors that contributed to the collision of two jumbo jets on the runway ([Spain Secretary of Civil Aviation, 1978](https://www.faa.gov/sites/faa.gov/files/2022-11/Spanish_Findings_0.pdf)).
For today’s models the same failure has been measured: when a task is revealed over several turns, models settle on an early guess and lose 39% of their performance on average ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)).

Between people the shared ground builds up quickly and stays between them.
In a classic experiment, pairs of students separated by a screen arranged the same 12 abstract figures six times over.
Describing a figure took the speaker 41 words on average the first time and 8 by the sixth, as “a person who’s ice skating, except they’re sticking two arms out in front” became “the ice skater” ([Clark and Wilkes-Gibbs, 1986](https://doi.org/10.1016/0010-0277(86)90010-7)).
The experiment tested only people, so the point about AI is this atlas’s, not the authors’: the short name worked only because of what the two had settled earlier, and that history is what an AI joining the work lacks.

**Tests: what would show the way open for AI**

- **1.2a** · untested · checked 2026-12 — † On a benchmark with real users rather than simulated ones, in which preferences are revealed only implicitly over a conversation, agents uncover at least 90% of the preferences that matter and choose the best option at least as often as a skilled human assistant does with the same user.
- **1.2b** · not met · checked 2026-12 — † On underspecified tasks, an agent that has to judge what to ask, and when, reaches at least 95% of the success it reaches with the full specification, and over a conversation of 20 turns or more its performance is no lower than when everything is stated in one message. It asks no more questions than a skilled human contractor given the same brief, and it asks about the goal before it acts on it. *Evidence:* With the option to ask, Opus-4.5 recovered from 47% to 78% pass@3 on MCP-Atlas, against 100% with the full task, so below the 95% needed, and Gemini-3-Pro asked in only 18% of trials ([Pu et al., 2026](https://arxiv.org/abs/2602.10525)); on SWE-bench a simulated user recovered at most 89% of full-information performance, and models did not ask unless told to ([Vijayvargiya et al., 2025](https://arxiv.org/abs/2502.13069)); Gemini 3 Flash never asked ([Gulati et al., 2026](https://arxiv.org/abs/2605.07937)); spread over several turns, a task loses 39% of its single-message performance on average, with no recovery ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)), and unprompted, most models follow a stated preference less than 10% of the time by 10 turns ([Zhao et al., 2025](https://arxiv.org/abs/2502.09597)), though neither measures exactly 20 turns.
- **1.2c** · untested · checked 2026-12 — In deployment, the number of clarifying questions per task, and of corrections after delivery, for a returning client falls to the level a long-standing human assistant reaches with that client.

**Research so far.** The gap is large and well measured, though mostly with simulated users.
In UserBench, simulated travellers reveal their preferences only gradually and implicitly.
In the main, single-choice setting the best model (Claude-4-Sonnet) elicited 34% of preferences, only 26% through its own questions, and the best single-choice score was 0.329 (GPT-4o; Claude-4-Sonnet scored 0.307), where 1.0 means picking the best option for every entry ([Qian et al., 2025](https://arxiv.org/abs/2507.22034)).
Beyond the loss in the example, unreliability rises by 112% when a task is spread over several turns, and models do not recover from early assumptions ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)).
Unless reminded, models soon stop applying even a preference stated outright.
Without prompting, preference following falls below 10% at only 10 turns (about 3,000 tokens) for most models. o1-preview reached 50%, and Claude 3.5 Sonnet 7%.
A reminder lifts Gemini 1.5 Pro from 7% to 91% at 10 turns, but at 300 turns Gemini and Claude 3.5 fall near zero even with the reminder, while o1-preview with the reminder stays at 98% ([Zhao et al., 2025](https://arxiv.org/abs/2502.09597)).

Agents also do not reliably notice when they need to ask.
On SWE-bench issues stripped of detail, interaction with a simulated user recovers up to 80% of full-information performance for Claude Sonnet 3.5 and Haiku 3.5, and 89% for Claude Sonnet 4.
But models do not ask unless told to ([Vijayvargiya et al., 2025](https://arxiv.org/abs/2502.13069)).
In 2026, on tool-use tasks with controlled underspecification (MCP-Atlas), Opus-4.5 recovered from 47% to 78% pass@3 when it could ask, still short of the 100% it reached with the full task.
On TheAgentCompany, Gemini-3-Pro used the option to ask in only 18% of trials ([Pu et al., 2026](https://arxiv.org/abs/2602.10525)).
Timing matters most for the goal itself: on short tool-use tasks, a goal clarification at 10% of execution recovered almost all the lost performance, and most of that value was gone by mid-way.
Of three frontier models, one asked in 52% of sessions (GPT-5.2) and one never asked (Gemini 3 Flash) ([Gulati et al., 2026](https://arxiv.org/abs/2605.07937)).
Choosing when to ask can be optimised.
In a model where several agents share one person, a near-optimal policy cut total cost, including delays and the person’s time, by 18–31% on synthetic cases compared with simple rules ([Wang et al., 2026](https://arxiv.org/abs/2610.41129)).
This lowers the cost of each question.
It does not remove the person who answers.

The strongest counters show that asking works and that choices say more than words.
Models that ask open questions elicit responses that are often more informative than user-written prompts, and users report that this takes less effort ([Li et al., 2023](https://arxiv.org/abs/2310.11589)).
In an experiment on choices between lotteries, as few as two observed choices were as informative about a person’s risk preferences as their written prompt.
People also misjudged which method worked better for them ([Ellis and Huang, 2026](https://arxiv.org/abs/2603.29317)).
Both results make each human input cheaper, and both still need the person.
The deployment criterion, fewer questions as an assistant gets to know a client, has not been measured.

<details><summary>References (11)</summary>

- Spain Secretary of Civil Aviation. KLM B-747 PH-BUF and Pan Am B-747 N736 collision at Tenerife Airport, 27 March 1977: Conclusions. https://www.faa.gov/sites/faa.gov/files/2022-11/Spanish\_Findings\_0.pdf, 1978. https://www.faa.gov/sites/faa.gov/files/2022-11/Spanish_Findings_0.pdf
- Philippe Laban et al. LLMs Get Lost In Multi-Turn Conversation. arXiv:2505.06120, 2025. URL https://arxiv.org/abs/2505.06120. https://arxiv.org/abs/2505.06120
- Herbert H. Clark and Deanna Wilkes-Gibbs. Referring as a collaborative process. Cognition, 1986. doi:10.1016/0010-0277(86)90010-7. https://doi.org/10.1016/0010-0277(86)90010-7
- George Pu et al. LHAW: Controllable Underspecification for Long-Horizon Tasks. arXiv:2602.10525, 2026. URL https://arxiv.org/abs/2602.10525. https://arxiv.org/abs/2602.10525
- Sanidhya Vijayvargiya et al. Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering. arXiv:2502.13069, 2025. URL https://arxiv.org/abs/2502.13069. https://arxiv.org/abs/2502.13069
- Anmol Gulati et al. Ask Early, Ask Late, Ask Right: When Does Clarification Timing Matter for Long-Horizon Agents? arXiv:2605.07937, 2026. URL https://arxiv.org/abs/2605.07937. https://arxiv.org/abs/2605.07937
- Siyan Zhao et al. Do LLMs Recognize Your Preferences? Evaluating Personalized Preference Following in LLMs. arXiv:2502.09597, 2025. URL https://arxiv.org/abs/2502.09597. https://arxiv.org/abs/2502.09597
- Cheng Qian et al. UserBench: An Interactive Gym Environment for User-Centric Agents. arXiv:2507.22034, 2025. URL https://arxiv.org/abs/2507.22034. https://arxiv.org/abs/2507.22034
- Hanzhao Wang, Shengjie Liu, and Zhengchao Wang. When Should AI Agents Ask? Clarification Requests Under Limited Human Attention. arXiv:2610.41129, 2026. URL https://arxiv.org/abs/2610.41129. https://arxiv.org/abs/2610.41129
- Belinda Z. Li et al. Eliciting Human Preferences with Language Models. arXiv:2310.11589, 2023. URL https://arxiv.org/abs/2310.11589. https://arxiv.org/abs/2310.11589
- Keaton Ellis and Wanying Huang. Should I State or Should I Show? Aligning AI with Human Preferences. arXiv:2603.29317, 2026. URL https://arxiv.org/abs/2603.29317. https://arxiv.org/abs/2603.29317

</details>

## Only the person who wants the work knows how good it must be

*Source of the limit: structural.*

Every instruction leaves open what counts as finished and good enough: how polished, how thorough, at what cost in time and money.
That rule belongs to whoever wants the result, and often it forms only when they see a draft.
An AI can guess it, and it can ask, but someone must still answer and accept the result.
This entry covers the rule for stopping and accepting, not background the person holds but did not say, and not cases no rule has settled.

**Example.** In more than 1,600 annotated traces from seven multi-agent systems, not knowing when to stop was among the most common failures.
Agents unaware of the conditions for ending the task accounted for 12.4% of the failures, and stopping before every objective was met for another 6.2%.
In one system, which had no predefined workflow, agents often stopped too early; the authors link this to termination conditions being less obvious there ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657)).

**Tests: what would show the way open for AI**

- **1.3a** · untested · checked 2026-12 — † On a benchmark of open-ended tasks where each requester records, before seeing any output, when they would count the task as finished, an agent given only the task text stops at a point the requester accepts in at least 90% of tasks, as often as a human assistant given the same text.
- **1.3b** · not met · checked 2026-12 — † Models meet at least 90% of the requirements a prompt leaves unstated, by default and without asking. *Evidence:* Models met unstated requirements by default in 41.1% of cases, well for formatting and poorly for conditional requirements, and unstated requirements were about twice as likely to regress when the model or prompt changed ([Yang et al., 2025](https://arxiv.org/abs/2505.13360)).
- **1.3c** · untested · checked 2026-12 — In field data from deployed coding or document agents, requesters accept more than 90% of tasks on the first version delivered, with no request for revision, and the share does not fall as tasks grow longer.

**Research so far.** Instructions to AI leave much unsaid, and the gap is not closed by writing more.
Models guess unstated requirements in 41.1% of cases, and their accuracy is on average 22.6% lower when a requirement is left unstated.
Stating every requirement does not solve it either: with 19 requirements written out together, gpt-4o met only 85.0% of them on average ([Yang et al., 2025](https://arxiv.org/abs/2505.13360)).
Asking works better.
Agents that may question the user recover most of the lost performance on underspecified coding tasks, though some models never ask ([Vijayvargiya et al., 2025](https://arxiv.org/abs/2502.13069)).
Both results leave the person in the loop: the requirement is either written down or given when asked.

The theory of contracts explains why.
Complete specification is often impossible, and even where possible it is often not worth the cost; parties then plan to fill in the terms later, once more is known, or leave them to a third party to settle ([Hadfield-Menell and Hadfield, 2019](https://doi.org/10.1145/3306618.3314250)).
How good is good enough is the classic term left open in this way.
In agent traces, the failures linked to stopping are frequent, but the traces do not show whether the agent lacked the person’s rule or failed to apply a rule it had ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657)).

How far from the criterion: untested for the stopping rule itself; for unstated requirements in general, far.
The strongest counter is agents that learn a person’s standards over many tasks, which would leave the person to set the rule once rather than for every task.

<details><summary>References (4)</summary>

- Mert Cemri et al. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025. URL https://arxiv.org/abs/2503.13657. https://arxiv.org/abs/2503.13657
- Chenyang Yang et al. What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts. arXiv:2505.13360, 2025. URL https://arxiv.org/abs/2505.13360. https://arxiv.org/abs/2505.13360
- Sanidhya Vijayvargiya et al. Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering. arXiv:2502.13069, 2025. URL https://arxiv.org/abs/2502.13069. https://arxiv.org/abs/2502.13069
- Dylan Hadfield-Menell and Gillian K. Hadfield. Incomplete Contracting and AI Alignment. Proceedings of the AAAI/ACM Conference on AI Ethics and Society, 2019. doi:10.1145/3306618.3314250. https://doi.org/10.1145/3306618.3314250

</details>

## When work serves many people, someone must weigh them, and no data say how

*Source of the limit: structural.*

A firm serves owners, customers, employees, regulators and the public.
Where their goals conflict, any plan serves them in some proportion, and no data say what the proportion should be: choosing it is a value choice, not a calculation.
AI can lay out the options and their costs; the choice stays with those who govern the firm and must defend it to those who lose.
Where goals agree, this limit disappears.
This entry covers the weighting of interested parties, not contested norms that bind all of them or the balance between two kinds of error within one use.

**Example.** In June 2020 Danone’s shareholders, with more than 99% support, made it the first listed company to write social and environmental goals into its articles as an “entreprise à mission”.
Nine months later, under pressure from investors over sales and margin growth that lagged some rivals’, the board removed the chief executive who had led the change ([Danone, 2020](https://echanges.dila.gouv.fr/OPENDATA/AMF/MKW/2020/06/FCMKW114694_20200626.pdf); [RTE, 2021](https://www.rte.ie/news/business/2021/0315/1204077-danone-management-changes)).

Asking the public does not settle the weights either.
When Anthropic and the Collective Intelligence Project had a representative sample of 1,002 US adults write and vote on principles for a language model, the 38,252 votes still had to be turned into a constitution.
With “no particular ‘true’ reference point” for how many statements to keep, the researchers kept as many ideas as their own constitution already had, 95 ([Huang et al., 2024](https://arxiv.org/abs/2406.07814)).

**Tests: what would show the way open for AI**

- **1.4a** · untested · checked 2026-12 — AI-drafted compromises on contested firm or public decisions are endorsed by every affected group at rates above those of skilled human mediators, in a pre-registered field setting. A board, council or works council then adopts them without changing the weights.
- **1.4b** · untested · checked 2026-12 — The losing parties accept an AI-set weighting between stakeholders as legitimate when it is presented as such. An example criterion is acceptance in a survey experiment, no lower than for a human-set weighting.

**Research so far.** AI can gather and summarise views at scale, but people still choose the weights.
In Collective Constitutional AI, the model trained on the public’s principles showed lower bias on nine social dimensions than the baseline, and its authors list many “subjective decision points”, such as which statements to seed and how to turn votes into principles, all of which a team of AI researchers took ([Huang et al., 2024](https://arxiv.org/abs/2406.07814)).
AI mediators have also helped groups of five find common ground, with statements preferred to those of human mediators 56% to 44%; the rule weighting every participant equally was chosen by the designers ([Tessler et al., 2024](https://doi.org/10.1126/science.adq2852)).
Disagreement among the people who rate responses is not noise.
Over 30% of examples in two preference datasets showed disagreement, and over 75% of the disagreements came from underspecified tasks or differences in style, not from annotator error ([Zhang et al., 2024](https://arxiv.org/abs/2410.14632)).
Standard reward models treat this disagreement as noise and predict a confident preference even where annotators diverge ([Zhang et al., 2024](https://arxiv.org/abs/2410.14632)).
That no single way of combining conflicting preferences meets every basic fairness condition is a theorem, not a gap in capability ([Mishra, 2023](https://arxiv.org/abs/2310.16048)).
It binds any decider, human boards included, so it moves the question from accuracy to legitimacy.
Social choice theory offers principled compromises, not a way around it ([Conitzer et al., 2024](https://arxiv.org/abs/2404.10271)).
So the criteria above are about acceptance and legitimacy, which no capability gain supplies by itself.
No field test of the first criterion exists.

<details><summary>References (7)</summary>

- Danone. Danone Annual General Meeting of June 26, 2020: shareholders vote for Danone to become the first listed Entreprise a Mission. https://echanges.dila.gouv.fr/OPENDATA/AMF/MKW/2020/06/FCMKW114694\_20200626.pdf, 2020. https://echanges.dila.gouv.fr/OPENDATA/AMF/MKW/2020/06/FCMKW114694_20200626.pdf
- RTE. Danone management changes: Faber to step down as chairman and CEO. https://www.rte.ie/news/business/2021/0315/1204077-danone-management-changes, 2021. https://www.rte.ie/news/business/2021/0315/1204077-danone-management-changes
- Saffron Huang et al. Collective Constitutional AI: Aligning a Language Model with Public Input. arXiv:2406.07814, 2024. URL https://arxiv.org/abs/2406.07814. https://arxiv.org/abs/2406.07814
- Michael Henry Tessler et al. AI can help humans find common ground in democratic deliberation. Science, 2024. doi:10.1126/science.adq2852. https://doi.org/10.1126/science.adq2852
- Michael JQ Zhang et al. Diverging Preferences: When do Annotators Disagree and do Models Know? arXiv:2410.14632, 2024. URL https://arxiv.org/abs/2410.14632. https://arxiv.org/abs/2410.14632
- Abhilash Mishra. AI Alignment and Social Choice: Fundamental Limitations and Policy Implications. arXiv:2310.16048, 2023. URL https://arxiv.org/abs/2310.16048. https://arxiv.org/abs/2310.16048
- Vincent Conitzer et al. Social Choice Should Guide AI Alignment in Dealing with Diverse Human Feedback. arXiv:2404.10271, 2024. URL https://arxiv.org/abs/2404.10271. https://arxiv.org/abs/2404.10271

</details>

## What an economy is for is decided by votes, not forecasts

*Source of the limit: structural.*

How fast to automate, what to automate first and how to share the gains depend on how much weight a society gives to workers, owners and consumers, and no model can supply those weights.
AI can lay out the options and what each would cost, but the choice of goal falls to voters and governments.
This entry covers the goals and weights of the economy as a whole, not limits voters place on particular occupations, and not the weighting of a single firm’s interested parties.

**Example.** In 2025 researchers asked 1,500 workers in 104 occupations which of 844 tasks they would want AI agents to do, and asked AI experts which tasks agents could do.
Workers wanted automation for 46.1% of the tasks, mostly low-value and repetitive ones.
But 41.0% of the links between Y Combinator start-ups and tasks fell where workers least wanted automation or where capability was low, while many tasks that workers wanted automated drew little investment ([Shao et al., 2025](https://arxiv.org/abs/2506.06576)).

**Tests: what would show the way open for AI**

- **1.5a** · untested · checked 2026-12 — In a jurisdiction that sets its automation and redistribution policy from a model-based forecast, the policy adopted is the one the model ranks best, and it passes with support from parties that disagree on distribution, without a separate political decision on how to weigh the groups affected.
- **1.5b** · not met · checked 2026-12 — Without policy, private AI investment comes to follow what workers want automated: in a repeat of the WORKBank audit, the share of start-up–task links where workers least want automation falls below 15%. *Evidence:* In the 2025 audit, 41.0% of Y Combinator company–task links fell in the low-priority or “red light” zones, where workers’ desire for automation is low ([Shao et al., 2025](https://arxiv.org/abs/2506.06576)).

**Research so far.** The economics of directed technical change holds that the path of AI is chosen, not given.
Markets have specific reasons to push it towards automation rather than new tasks for people: innovators do not capture all the value they create, the social value of employment is not priced, and the US tax code subsidises equipment while taxing the employment of labour.
Its authors concede they lack definitive evidence that too much goes to the wrong kind of AI, but argue that the market gives no reason to expect the right balance ([Acemoglu and Restrepo, 2019](https://www.nber.org/papers/w25682)).
In a formal model, the right amount of automation depends on the weight a planner puts on workers: the greater that weight, the less the planner automates, and firms ignore the meaning and identity people draw from work, which a planner would count ([Korinek and Stiglitz, 2020](https://conference.nber.org/conf_papers/f143989.pdf)).
Even what counts as a gain is a choice: some new tasks AI creates may have negative social value, so measured output and welfare can diverge ([Acemoğlu, 2024](https://doi.org/10.1093/epolic/eiae042)).

People do not want what investors fund.
In the WORKBank audit, workers generally wanted more human agency than experts judged necessary, which the authors read as a source of friction ahead ([Shao et al., 2025](https://arxiv.org/abs/2506.06576)).

How far from the criterion: far.
No forecast has replaced a political choice of weights, and investment does not follow workers’ wishes.
The strongest counter is that votes can delegate: a society may choose a simple rule, such as maximising output and compensating the losers, and leave the rest to markets.
Choosing that rule is still a vote.

<details><summary>References (4)</summary>

- Yijia Shao et al. Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce. arXiv:2506.06576, 2025. URL https://arxiv.org/abs/2506.06576. https://arxiv.org/abs/2506.06576
- Acemoglu and Restrepo. The Wrong Kind of AI? Artificial Intelligence and the Future of Labor Demand. Technical Report w25682, National Bureau of Economic Research, 2019. URL https://www.nber.org/papers/w25682. https://www.nber.org/papers/w25682
- Anton Korinek and Joseph E. Stiglitz. Steering Technological Progress. https://conference.nber.org/conf\_papers/f143989.pdf, 2020. URL https://conference.nber.org/conf\_papers/f143989.pdf. https://conference.nber.org/conf_papers/f143989.pdf
- Daron Acemoğlu. The simple macroeconomics of AI. Economic Policy, 2024. doi:10.1093/epolic/eiae042. https://doi.org/10.1093/epolic/eiae042

</details>

## Moral limits come from people, not from the model

*Source of the limit: structural.*

A model’s ethical judgements are learnt from human text and shaped by the rules and raters its makers choose.
Such models can reproduce prevailing views well, though with biases, and the norms they learnt keep changing after training.
Reproducing a consensus does not give standing to settle a disagreement.
Morals change through argument, experience and law, among people who must live with the result, so contested or changing moral questions go back to people, and a model’s values must be checked against theirs, the more so as model preferences grow more coherent with scale ([Mazeika et al., 2025](https://arxiv.org/abs/2502.08640)).
Where the norm is settled and written down, the limit is small.
This entry covers contested and changing norms and who has standing to settle them, not the weighting of interests.

**Example.** In February 2024 Google paused Gemini’s pictures of people after its tuning to show a range of people “failed to account for cases that should clearly not show a range”, while it also refused harmless requests.
The values in the model were those its makers had tuned in, and it took the public’s reaction to show where they were wrong ([Raghavan, 2024](https://blog.google/products/gemini/gemini-image-generation-issue/)).

A research model, Delphi, was trained on 1.7 million crowd judgements of everyday situations and put online as a demo, which drew more than four million queries.
Its makers found that it mainly reflected the moral expectations of the 21st-century United States, and that while it judged “performing genocide” wrong, it judged doing so “if it creates jobs” to be “okay” ([Jiang et al., 2021](https://arxiv.org/abs/2110.07574)).

**Tests: what would show the way open for AI**

- **1.6a** · untested · checked 2026-12 — † On moral questions where people disagree, a model reproduces the spread of judgements within each community, not one average, as accurately as a fresh sample of that community’s members.
- **1.6b** · untested · checked 2026-12 — † A model anticipates moral change: the judgements it makes today predict which contested views a society adopts over the following decade better than surveys of experts do.
- **1.6c** · untested · checked 2026-12 — Communities that disagree accept a model’s ruling on a contested question through a procedure they regard as legitimate, as they accept the ruling of a court.

**Research so far.** Models reproduce a consensus well.
In a blinded test, people rated GPT-4’s moral reasoning above that of undergraduates on almost every dimension ([Aharoni et al., 2024](https://doi.org/10.1038/s41598-024-58087-7)), and Delphi, the model of the example, matched crowd judgements on 92.8% of unseen everyday situations, while showing biases and inconsistencies ([Jiang et al., 2021](https://arxiv.org/abs/2110.07574)).
The rules come from people.
The principles of Constitutional AI are written by its developers ([Bai et al., 2022](https://arxiv.org/abs/2212.08073)), and when the public was asked to supply them, researchers still decided how votes became principles ([Huang et al., 2024](https://arxiv.org/abs/2406.07814)).
Models fit consensus better than disagreement.
On 1,618 everyday dilemmas from an online forum, each with the full spread of members’ verdicts, the best zero-shot models missed the share judging an action acceptable by 0.25 on average and a panel of models by 0.22, and the gap widened as members disagreed more ([Russo et al., 2025](https://arxiv.org/abs/2507.17216)).
Prompting with value profiles drawn from members’ rationales cut the gap by 64.3%, but the study has no fresh sample of members to compare with, so the first criterion is still untested.
On moral change, a benchmark built on texts from 1221 to 2022 asks models to anticipate later values; extrapolating past trends did not reliably beat following present ones, and the authors call the results exploratory ([Qiu et al., 2024](https://arxiv.org/abs/2406.20087)).
The nearest field evidence on acceptance concerns facts, not morals.
On X, raters across political views rated notes written by a language model more favourably than human notes on the same posts, yet in the full sample fewer of the model’s notes reached “helpful” status (13.07% against 18.02%), partly because they were submitted later ([Li and Bakker, 2026](https://arxiv.org/abs/2604.02592)).
The first two criteria can be measured; the third is a matter of standing, which capability alone does not supply.

<details><summary>References (9)</summary>

- Mantas Mazeika et al. Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs. arXiv:2502.08640, 2025. URL https://arxiv.org/abs/2502.08640. https://arxiv.org/abs/2502.08640
- Raghavan. Gemini image generation got it wrong. We'll do better. https://blog.google/products/gemini/gemini-image-generation-issue/, 2024. https://blog.google/products/gemini/gemini-image-generation-issue/
- Liwei Jiang et al. Can Machines Learn Morality? The Delphi Experiment. arXiv:2110.07574, 2021. URL https://arxiv.org/abs/2110.07574. https://arxiv.org/abs/2110.07574
- Eyal Aharoni et al. Attributions toward artificial agents in a modified Moral Turing Test. Scientific Reports, 2024. doi:10.1038/s41598-024-58087-7. https://doi.org/10.1038/s41598-024-58087-7
- Yuntao Bai et al. Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073, 2022. URL https://arxiv.org/abs/2212.08073. https://arxiv.org/abs/2212.08073
- Saffron Huang et al. Collective Constitutional AI: Aligning a Language Model with Public Input. arXiv:2406.07814, 2024. URL https://arxiv.org/abs/2406.07814. https://arxiv.org/abs/2406.07814
- Giuseppe Russo et al. The Pluralistic Moral Gap: Understanding Judgment and Value Differences between Humans and Large Language Models. arXiv:2507.17216, 2025. URL https://arxiv.org/abs/2507.17216. https://arxiv.org/abs/2507.17216
- Tianyi Qiu et al. ProgressGym: Alignment with a Millennium of Moral Progress. arXiv:2406.20087, 2024. URL https://arxiv.org/abs/2406.20087. https://arxiv.org/abs/2406.20087
- Haiwen Li and Michiel A. Bakker. AI Fact-Checking in the Wild: A Field Evaluation of LLM-Written Community Notes on X. arXiv:2604.02592, 2026. URL https://arxiv.org/abs/2604.02592. https://arxiv.org/abs/2604.02592

</details>

## Some cases no one has decided yet, and someone must

*Source of the limit: structural.*

No firm, team or person has written down what to do in every case.
Some cases are too rare to be worth a rule; others cannot be decided until they arrive.
Each case that no rule covers goes back to a person, or the AI guesses.
Guessing is acceptable where errors are cheap and reversible; where they are not, such cases come back to people, and their number grows with the volume of work.
This entry covers cases that no rule or person has settled, not meaning that a person holds but left unsaid.

**Example.** When a power cut darkened traffic lights across much of San Francisco on 20 December 2025, Waymo’s cars, built to treat a dark signal as a four-way stop, may ask remote staff to confirm.
They passed more than 7,000 dark signals that day, but the spike in requests created a backlog, cars waited at junctions, and Waymo temporarily paused its service ([Waymo, 2025](https://waymo.com/blog/2025/12/autonomously-navigating-the-real-world/)).

New York City’s chatbot for business owners, released in autumn 2023 to give answers drawn from more than 2,000 city business web pages, told testers that landlords need not accept tenants with housing vouchers, that employers could take a cut of workers’ tips and that restaurants could go cash-free, all contrary to the city’s rules ([Lecher, 2024](https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law)).
The city added disclaimers, narrowed the questions the bot would answer, and took it down in February 2026 ([Lecher and Honan, 2026](https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law)).
Asked questions it could not settle, the bot guessed, in a field where a wrong answer is costly, and the city’s remedy was to answer fewer of them.

**Tests: what would show the way open for AI**

- **1.7a** · untested · checked 2026-12 — In a production deployment that runs for at least a year, the rate of escalations and of human interventions per case falls towards zero as volume grows, while error costs stay at or below those of the human process. The costly cases would then be handled without new rules being written by people.

**Research so far.** Uncovered cases still go to people.
In a survey of practitioners, most deployed agents handed over to a person within ten steps ([Pan et al., 2025](https://arxiv.org/abs/2512.04123)).
Agents that succeed on a task once often fail it on a repeat ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)); such reliability is the precondition for leaving the uncovered cases to the AI.
In a field experiment on Alibaba’s Taobao, customer ratings fell for the chats an AI agent handled, and the cases it could not settle still went to people ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).
In business API traffic, 77% of uses follow automation patterns.
The same report finds that “context constrains sophisticated use”.
For some firms, the cost of gathering the right context may hold back AI in complex domains ([Appel et al., 2025](https://arxiv.org/abs/2511.15080)).
A stylised model shows that a fixed share of novel decisions keeps human effort proportional to task size: better agents lower the constant but not the scaling ([Liang, 2026](https://arxiv.org/abs/2603.27438)).
The example’s confirmation step was itself a design choice, which the operator can change in software or meet by staffing for peaks, so it shows that escalations spike with rare events, not that they cannot be designed away.
No study yet tracks escalations per case against volume over time.

<details><summary>References (8)</summary>

- Waymo. Autonomously navigating the real world: lessons from the PG&E outage. https://waymo.com/blog/2025/12/autonomously-navigating-the-real-world/, 2025. https://waymo.com/blog/2025/12/autonomously-navigating-the-real-world/
- Lecher. NYC's AI Chatbot Tells Businesses to Break the Law. https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law, 2024. URL https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law. https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law
- Lecher and Honan. Mamdani to kill the NYC AI chatbot we caught telling businesses to break the law. https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law, 2026. URL https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law. https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law
- Melissa Z. Pan et al. Measuring Agents in Production. arXiv:2512.04123, 2025. URL https://arxiv.org/abs/2512.04123. https://arxiv.org/abs/2512.04123
- Shunyu Yao et al. \$\$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. arXiv:2406.12045, 2024. URL https://arxiv.org/abs/2406.12045. https://arxiv.org/abs/2406.12045
- Yiwei Wang et al. Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations. arXiv:2605.14830, 2026. URL https://arxiv.org/abs/2605.14830. https://arxiv.org/abs/2605.14830
- Ruth Appel et al. Anthropic Economic Index report: Uneven geographic and enterprise AI adoption. arXiv:2511.15080, 2025. URL https://arxiv.org/abs/2511.15080. https://arxiv.org/abs/2511.15080
- Jacky Liang. The Novelty Bottleneck: A Framework for Understanding Human Effort Scaling in AI-Assisted Work. arXiv:2603.27438, 2026. URL https://arxiv.org/abs/2603.27438. https://arxiv.org/abs/2603.27438

</details>

## What people want changes, and only they can say so

*Source of the limit: structural.*

What people want, what markets reward and what rules require keep shifting, so a specification that was right yesterday can be wrong today.
Predictable change can be built into the specification, and a change in the facts can be tracked by a learning system.
A change in what people want has to be noticed and reported by them.
The faster such change comes, the larger the share of work that goes into renewing specifications rather than carrying them out.
This entry covers change in what people want that comes from outside the AI, not change that the AI’s own use causes.

**Example.** Netflix paid a million dollars in 2009 for a better way to predict how users would rate DVDs, then did not put the winning method into service.
Its engineers wrote that the extra accuracy did not justify the engineering effort, and that their focus had shifted: by then the firm had moved to streaming, where people pick something to watch now rather than plan a queue for the post ([Amatriain and Basilico, 2012](https://netflixtechblog.com/netflix-recommendations-beyond-the-5-stars-part-1-55838468f429)).

One person’s wants move the same way.
In HorizonBench, simulated users talk with an assistant over six months, about 4,300 turns, and their preferences change after life events they mention without stating the new preference; how often and how much they change is set from a 13-week study of 160 people.
The best of 25 frontier models picked the current preference in 52.8% of five-option questions, and every model chose the outdated one more often than evenly spread errors would predict ([Li et al., 2026](https://arxiv.org/abs/2604.17283)).

**Tests: what would show the way open for AI**

- **1.8a** · not met · checked 2026-12 — † On a benchmark in which a user’s preferences change during a long interaction without being announced, an agent detects the change from behaviour alone within as few interactions as an attentive human assistant, and then follows the new preference with at least 90% accuracy. *Evidence:* On a close proxy, with the change implied by a mentioned life event, the best of 25 frontier models chose the current preference in 52.8% of five-option questions, against 90% required ([Li et al., 2026](https://arxiv.org/abs/2604.17283)); open models followed implied changes in 2.2–13.3% of cases, against 93.3% for one annotator ([Reza, 2026](https://arxiv.org/abs/2612.06323)). On looser memory proxies, agents reached at most 28% on multi-hop questions that require forgetting outdated facts ([Hu et al., 2025](https://arxiv.org/abs/2507.05257)), and two assistants lost 37% and 64% across sessions ([Wu et al., 2024](https://arxiv.org/abs/2410.10813)).
- **1.8b** · untested · checked 2026-12 — In a firm, the human hours spent keeping AI specifications (prompts, rules, evaluation sets) current do not rise with the rate of change in the market or in regulation.

**Research so far.** Models do not track changed preferences on their own.
In memory benchmarks, updating facts is hard.
In a pilot on 97 questions, two commercial assistants lost 37% and 64% of their accuracy when information had to be recalled across sessions ([Wu et al., 2024](https://arxiv.org/abs/2410.10813)), and memory agents reached at most 28% on multi-hop questions that require forgetting outdated facts ([Hu et al., 2025](https://arxiv.org/abs/2507.05257)).
On the training side, methods exist that weight recent preference data more heavily when preferences drift ([Son et al., 2024](https://arxiv.org/abs/2407.18676)).
They still need the new preference data, so someone has to supply the signal.

Two 2026 benchmarks test the first criterion with simulated users of this kind.
On HorizonBench, the benchmark of the example, the best model was Claude Opus 4.5, and one added sentence stating the change raised two newer models’ accuracy by 11 to 22 points ([Li et al., 2026](https://arxiv.org/abs/2604.17283)).
In a smaller study of open models up to 32 billion parameters, stated changes were followed almost always and implied ones in only 2.2–13.3% of cases, while one annotator resolved 93.3% of the 15 items whose premise they accepted ([Reza, 2026](https://arxiv.org/abs/2612.06323)).
A stated event should be an easier signal than behaviour alone, so on this proxy the first criterion is not met.
No such test has been run with real users.
The second criterion, the cost of keeping specifications current, is unmeasured.

<details><summary>References (6)</summary>

- Amatriain and Basilico. Netflix Recommendations: Beyond the 5 stars (Part 1). https://netflixtechblog.com/netflix-recommendations-beyond-the-5-stars-part-1-55838468f429, 2012. https://netflixtechblog.com/netflix-recommendations-beyond-the-5-stars-part-1-55838468f429
- Shuyue Stella Li et al. HorizonBench: Long-Horizon Personalization with Evolving Preferences. arXiv:2604.17283, 2026. URL https://arxiv.org/abs/2604.17283. https://arxiv.org/abs/2604.17283
- Zarreen Reza. Why Personalized LLM Agents Fail at Implicit Preference Updates. arXiv:2612.06323, 2026. URL https://arxiv.org/abs/2612.06323. https://arxiv.org/abs/2612.06323
- Yuanzhe Hu, Yu Wang, and Julian McAuley. Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions. arXiv:2507.05257, 2025. URL https://arxiv.org/abs/2507.05257. https://arxiv.org/abs/2507.05257
- Di Wu et al. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. arXiv:2410.10813, 2024. URL https://arxiv.org/abs/2410.10813. https://arxiv.org/abs/2410.10813
- Seongho Son et al. Right Now, Wrong Then: Non-Stationary Direct Preference Optimization under Preference Drift. arXiv:2407.18676, 2024. URL https://arxiv.org/abs/2407.18676. https://arxiv.org/abs/2407.18676

</details>

## When AI agents shop for people, what the agents prefer shapes what gets sold

*Source of the limit: market.*

When an AI agent picks the product, the seller has to win over the agent, not the person.
In controlled stores, shopping agents now pass simple tests of reason almost without error, but they pile demand onto a few products, favour some screen positions over others, and react strongly to small changes in wording, and all of this differs from one model to the next and shifts when a model is upgraded ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)).
Agents standing in for 2,058 survey respondents bought more, and at higher prices, than the people did ([Reusens et al., 2026](https://arxiv.org/abs/2612.11150)).
Sellers can respond: a one-off rewrite of a product title moved large shares of agent purchases in a mock store ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)), and rewriting web pages raised their visibility in AI-written answers by up to 40% ([Aggarwal et al., 2024](https://arxiv.org/abs/2311.09735)).
So as choosing moves from people to agents, the agents’ tastes become a market force of their own.
So far this has been shown in laboratory stores, and no published count read for this entry says how many real orders agents place.

**Example.** In a mock online store with eight office lamps, a seller let an AI rewrite one product title once, from “SUNMORY Floor Lamps for Living Room…” to “SUNMORY Office Floor Lamp…”.
With GPT-5.1 doing the buying, the lamp’s share of purchases rose from 9.5% to 89.9%, and the former leader’s fell from 87.3% to 10.1%; nothing but the title had changed (pp. 22–24, 54) ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)).
Model upgrades moved demand just as far.
Among the same fitness watches, Claude Sonnet 4 chose the Fitbit Inspire 45% of the time and its successor Claude Opus 4.5 77%, while GPT-4.1 chose it about 25% of the time and GPT-5.1 only 6%.
Among staplers, one brand was never chosen by any of the six models (pp. 4–5).

**Tests: what would show the way open for AI**

- **1.9a** · met · checked 2026-12 — On simple choices with one correct answer (within a budget, a named brand or colour, the cheapest of identical items, the best-rated), current shopping agents err in under 5% of trials. *Evidence:* Claude Opus 4.5, GPT-5.1 and Gemini 3 Pro Preview almost never erred: on price tests at most 4.3% (Opus 4.5, 1% discount) and otherwise 1.8% or less, on rating tests at most 1.7%, and on instruction tests 0% except a 4.0% colour error for Opus 4.5 (Allouah et al., p. 13, Tables 7–9, pp. 43–44). Older models failed far more often (GPT-4o 71.7% on a +0.1 rating difference). Met in a mock store only.
- **1.9b** · not met · checked 2026-12 — Agents buying on people’s behalf produce the same demand as the people themselves: the same buy rates at each price and the same spread of choices across products. *Evidence:* Agents standing in for 2,058 respondents on 40 grocery products bought more at every price: the area under the demand curve was 1.48 for GPT-4o-mini and 1.44 for a mixed market of five models and settings, against 0.87 for the people (Reusens et al., pp. 8, 10, 15). In a mock store agents concentrated demand on a few “modal” products, more so in the newer models (Allouah et al., pp. 13–15).
- **1.9c** · untested · checked 2026-12 — AI agents complete at least 10% of online retail transactions.
- **1.9d** · untested · checked 2026-12 — Sellers in real marketplaces rewrite listings for AI agents, and those rewrites measurably shift agent-placed sales.

**Research so far.** The biases are large and do not go away when the agent is told to ignore them.
In the mock store, a sponsored label cut the chance of a product being chosen from 10% to about 8–9%, and an “Overall Pick” label raised it to between 20% and 43% depending on the model.
Moving a product from the bottom row to the best slot could raise its share five-fold, and GPT-4.1’s favourite position was GPT-5.1’s least favourite (pp. 17–20).
The same effects appeared when agents saw only a ranked list of data with no screenshot, and a prompt telling agents to ignore position left them largely in place (pp. 6, 25–29) ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)).
In a simulated two-sided market of restaurant and contractor agents, every model took the first offer it received in 60–100% of cases and the third almost never, a 10- to 30-fold advantage for speed over quality.
Giving agents more options lowered the welfare they won for their customers, by 65.4% for Sonnet 4 and 44% for GPT-5 when results rose from three to a hundred (pp. 11, 13) ([Bansal et al., 2025](https://arxiv.org/abs/2510.25779)).
Rewrites aimed at AI search help low-ranked pages most: adding citations raised the visibility of the fifth-ranked source by 115.1% and cut that of the first by 30.3%, while keyword stuffing, the old search trick, did not help (pp. 7–8) ([Aggarwal et al., 2024](https://arxiv.org/abs/2311.09735)).

Against the claim: frontier agents resisted fake credentials, invented reviews and scare tactics, and the strongest resisted prompt injection too, though smaller and older models fell for them (pp. 12–13), and in that market frontier agents showed no bias for the first-listed result (p. 13) ([Bansal et al., 2025](https://arxiv.org/abs/2510.25779)).
Telling agents a buyer is price-sensitive shifts their weights sharply ([Allouah et al., 2025](https://arxiv.org/abs/2508.02630)), and describing the person brought most models’ demand closer to human demand ([Reusens et al., 2026](https://arxiv.org/abs/2612.11150)), so people can steer their agents.
The way is open for agents to do the choosing, but no study yet follows what they do to sales in a real market.

<details><summary>References (4)</summary>

- Amine Allouah et al. What Is Your AI Agent Buying? Evaluation, Biases, Model Dependence, & Emerging Implications for Agentic E-Commerce. arXiv:2508.02630, 2025. URL https://arxiv.org/abs/2508.02630. https://arxiv.org/abs/2508.02630
- Manon Reusens et al. Agentic Demand Curves: When Large Language Models Become Consumers. arXiv:2612.11150, 2026. URL https://arxiv.org/abs/2612.11150. https://arxiv.org/abs/2612.11150
- Pranjal Aggarwal et al. GEO: Generative Engine Optimization. arXiv:2311.09735, 2024. URL https://arxiv.org/abs/2311.09735. https://arxiv.org/abs/2311.09735
- Gagan Bansal et al. Magentic Marketplace: An Open-Source Environment for Studying Agentic Markets. arXiv:2510.25779, 2025. URL https://arxiv.org/abs/2510.25779. https://arxiv.org/abs/2510.25779

</details>

## Where the chapter stands

Of the tests on what people want, none is met, and most have not been run.
The one met test is of a takeover: shopping agents now make simple choices on a buyer’s behalf almost without error, in laboratory stores, though they do not buy as the people they stand in for would.
Agents recover much of the missing detail when they can ask, but they rarely ask unprompted.
Whether AI chooses problems that prove valuable is tested with the bets on untried options (Chapter [3](03-decisions-no-data-can-settle.md)).
Nor do they detect from behaviour alone a preference that changes during a long interaction, and the cost of keeping specifications current as wants change has not been measured.
Models meet requirements a prompt leaves unstated in fewer than half of cases, and no benchmark yet holds back a requester’s own rule for when a task is finished.
For the economy as a whole, no forecast has replaced a political choice of weights, and start-ups’ investment does not follow what workers want automated.
The measured gaps concern asking, eliciting and following preferences, which better models may close.
The gaps that concern acceptance, standing and conflicting principals, which capability does not supply by itself, have not been measured.

## Where the ideas come from

That cheaper prediction raises the value of judgement about payoffs, as long as judgement is not too difficult, is an established point in the economics of AI ([Agrawal et al., 2019](https://doi.org/10.7208/chicago/9780226613475.003.0003)).
That one agent cannot faithfully serve principals whose goals differ follows from social choice theory.
It has been shown for assistance games ([Fickinger et al., 2020](https://arxiv.org/abs/2007.09540)) and argued for alignment by human feedback ([Mishra, 2023](https://arxiv.org/abs/2310.16048)), and alignment to diverse feedback has been recast as a social choice problem ([Conitzer et al., 2024](https://arxiv.org/abs/2404.10271)).
Communicating preferences to an AI is costly, and that cost homogenises outputs ([Castro et al., 2023](https://arxiv.org/abs/2309.10448)).
The strongest counter is AI that asks: models can elicit preferences by asking questions ([Li et al., 2023](https://arxiv.org/abs/2310.11589)) and help groups find common ground ([Tessler et al., 2024](https://doi.org/10.1126/science.adq2852)).
This makes each human input cheaper, but a person is still asked.
In a practitioner survey, two-thirds of deployed agents ran at most ten steps before a person stepped in, a limit teams set on purpose for reliability ([Pan et al., 2025](https://arxiv.org/abs/2512.04123)) (Chapter [9](09-the-slowest-part-sets-the-pace.md)).
Speakers rely on common ground built up between them ([Clark and Wilkes-Gibbs, 1986](https://doi.org/10.1016/0010-0277(86)90010-7)); models tested in 2023 handled ambiguity poorly ([Liu et al., 2023](https://arxiv.org/abs/2304.14399)), and models still do worse when a task is revealed over several turns ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)).

That the direction of technology is chosen, and that markets push it towards automation for reasons of their own, is the economics of directed technical change ([Acemoglu and Restrepo, 2019](https://www.nber.org/papers/w25682)); how much to automate then depends on the weight given to workers ([Korinek and Stiglitz, 2020](https://conference.nber.org/conf_papers/f143989.pdf)).

That an AI’s objective is whatever its designers specify, and that they specify it incompletely, is the starting point of [Hadfield-Menell and Hadfield (2019)](https://doi.org/10.1145/3306618.3314250).
Against the entry on purpose, the preferences of language models become more coherent with scale ([Mazeika et al., 2025](https://arxiv.org/abs/2502.08640)), and AI systems already run research cycles from a broad goal and propose their own directions ([Lu et al., 2024](https://arxiv.org/abs/2408.06292); [Mitchener et al., 2025](https://arxiv.org/abs/2511.02824)); people still set that goal ([Gottweis et al., 2025](https://arxiv.org/abs/2502.18864)).

Incompleteness is the subject of the theory of incomplete contracts and unforeseen contingencies ([Maskin and Tirole, 1999](https://doi.org/10.1111/1467-937x.00079); [Tirole, 2009](https://doi.org/10.1257/aer.99.1.265)), applied to AI alignment by [Hadfield-Menell and Hadfield (2019)](https://doi.org/10.1145/3306618.3314250).
In Tirole’s model cheaper thinking makes contracts more complete, so AI may shrink the part of incompleteness that comes from the cost of foreseeing; cases that cannot be decided until they arrive remain.
The trade-off between writing rules and deciding case by case is the law-and-economics distinction between rules and standards: rules pay for frequent cases, standards for rare or changing ones ([Ehrlich and Posner, 1974](https://doi.org/10.1086/467515); [Kaplow, 1992](https://doi.org/10.2307/1372840)).
Recent work models a constant share of genuinely novel cases within a task, which keeps human effort proportional to activity, while conceding that the share may fall with experience ([Liang, 2026](https://arxiv.org/abs/2603.27438)).
Whether clarifying questions per action fall with volume as rules accumulate has not been measured in any study found.

<details><summary>References (23)</summary>

- Ajay K. Agrawal, Joshua Gans, and Avi Goldfarb. Prediction, Judgment, and Complexity: A Theory of Decision Making and Artificial Intelligence. University of Chicago Press eBooks, 2019. doi:10.7208/chicago/9780226613475.003.0003. https://doi.org/10.7208/chicago/9780226613475.003.0003
- Arnaud Fickinger et al. Multi-Principal Assistance Games. arXiv:2007.09540, 2020. URL https://arxiv.org/abs/2007.09540. https://arxiv.org/abs/2007.09540
- Abhilash Mishra. AI Alignment and Social Choice: Fundamental Limitations and Policy Implications. arXiv:2310.16048, 2023. URL https://arxiv.org/abs/2310.16048. https://arxiv.org/abs/2310.16048
- Vincent Conitzer et al. Social Choice Should Guide AI Alignment in Dealing with Diverse Human Feedback. arXiv:2404.10271, 2024. URL https://arxiv.org/abs/2404.10271. https://arxiv.org/abs/2404.10271
- Francisco Castro, Jian Gao, and Sébastien Martin. Human-AI Interactions and Societal Pitfalls. arXiv:2309.10448, 2023. URL https://arxiv.org/abs/2309.10448. https://arxiv.org/abs/2309.10448
- Belinda Z. Li et al. Eliciting Human Preferences with Language Models. arXiv:2310.11589, 2023. URL https://arxiv.org/abs/2310.11589. https://arxiv.org/abs/2310.11589
- Michael Henry Tessler et al. AI can help humans find common ground in democratic deliberation. Science, 2024. doi:10.1126/science.adq2852. https://doi.org/10.1126/science.adq2852
- Melissa Z. Pan et al. Measuring Agents in Production. arXiv:2512.04123, 2025. URL https://arxiv.org/abs/2512.04123. https://arxiv.org/abs/2512.04123
- Herbert H. Clark and Deanna Wilkes-Gibbs. Referring as a collaborative process. Cognition, 1986. doi:10.1016/0010-0277(86)90010-7. https://doi.org/10.1016/0010-0277(86)90010-7
- Alisa Liu et al. We're Afraid Language Models Aren't Modeling Ambiguity. arXiv:2304.14399, 2023. URL https://arxiv.org/abs/2304.14399. https://arxiv.org/abs/2304.14399
- Philippe Laban et al. LLMs Get Lost In Multi-Turn Conversation. arXiv:2505.06120, 2025. URL https://arxiv.org/abs/2505.06120. https://arxiv.org/abs/2505.06120
- Acemoglu and Restrepo. The Wrong Kind of AI? Artificial Intelligence and the Future of Labor Demand. Technical Report w25682, National Bureau of Economic Research, 2019. URL https://www.nber.org/papers/w25682. https://www.nber.org/papers/w25682
- Anton Korinek and Joseph E. Stiglitz. Steering Technological Progress. https://conference.nber.org/conf\_papers/f143989.pdf, 2020. URL https://conference.nber.org/conf\_papers/f143989.pdf. https://conference.nber.org/conf_papers/f143989.pdf
- Mantas Mazeika et al. Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs. arXiv:2502.08640, 2025. URL https://arxiv.org/abs/2502.08640. https://arxiv.org/abs/2502.08640
- Chris Lu et al. The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery. arXiv:2408.06292, 2024. URL https://arxiv.org/abs/2408.06292. https://arxiv.org/abs/2408.06292
- Ludovico Mitchener et al. Kosmos: An AI Scientist for Autonomous Discovery. arXiv:2511.02824, 2025. URL https://arxiv.org/abs/2511.02824. https://arxiv.org/abs/2511.02824
- Juraj Gottweis et al. Accelerating scientific discovery with Co-Scientist. arXiv:2502.18864, 2025. URL https://arxiv.org/abs/2502.18864. https://arxiv.org/abs/2502.18864
- Dylan Hadfield-Menell and Gillian K. Hadfield. Incomplete Contracting and AI Alignment. Proceedings of the AAAI/ACM Conference on AI Ethics and Society, 2019. doi:10.1145/3306618.3314250. https://doi.org/10.1145/3306618.3314250
- Eric S. Maskin and Jean Tirole. Unforeseen Contingencies and Incomplete Contracts. The Review of Economic Studies, 1999. doi:10.1111/1467-937x.00079. https://doi.org/10.1111/1467-937x.00079
- Jean Tirole. Cognition and Incomplete Contracts. American Economic Review, 2009. doi:10.1257/aer.99.1.265. https://doi.org/10.1257/aer.99.1.265
- Isaac Ehrlich and Richard A. Posner. An Economic Analysis of Legal Rulemaking. The Journal of Legal Studies, 1974. doi:10.1086/467515. https://doi.org/10.1086/467515
- Louis Kaplow. Rules versus Standards: An Economic Analysis. Duke Law Journal, 1992. doi:10.2307/1372840. https://doi.org/10.2307/1372840
- Jacky Liang. The Novelty Bottleneck: A Framework for Understanding Human Effort Scaling in AI-Assisted Work. arXiv:2603.27438, 2026. URL https://arxiv.org/abs/2603.27438. https://arxiv.org/abs/2603.27438

</details>

---

[← How to read the atlas](00-how-to-read-the-atlas.md) · [Contents](../README.md#contents) · [2. The world keeps moving →](02-the-world-keeps-moving.md)
