# 2. The world keeps moving

*Part I. What is the work for, and what must be known?*

Even a purpose that is clear today does not stay put.
What AI must hit does not stand still.
Goals shift, data drift, and the models and tools around a system change, and AI itself keeps all of this moving.
Each change needs someone to notice it and to say what it means.

**Entries**

- [What people want changes, and only they can say so](#what-people-want-changes-and-only-they-can-say-so)
- [AI moves the target](#ai-moves-the-target)
- [A model trained elsewhere fails silently on local data†](#a-model-trained-elsewhere-fails-silently-on-local-data)
- [Checks go stale](#checks-go-stale)
- [Today’s AI does not learn on the job†](#todays-ai-does-not-learn-on-the-job)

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

**Tests: what would show the limit giving way**

- **2.1a** · not met · checked 2026-12 — † On a benchmark in which a user’s preferences change during a long interaction without being announced, an agent detects the change from behaviour alone within as few interactions as an attentive human assistant, and then follows the new preference with at least 90% accuracy. *Evidence:* On a close proxy, with the change implied by a mentioned life event, the best of 25 frontier models chose the current preference in 52.8% of five-option questions, against 90% required ([Li et al., 2026](https://arxiv.org/abs/2604.17283)); open models followed implied changes in 2.2–13.3% of cases, against 93.3% for one annotator ([Reza, 2026](https://arxiv.org/abs/2612.06323)). On looser memory proxies, agents reached at most 28% on multi-hop questions that require forgetting outdated facts ([Hu et al., 2025](https://arxiv.org/abs/2507.05257)), and two assistants lost 37% and 64% across sessions ([Wu et al., 2024](https://arxiv.org/abs/2410.10813)).
- **2.1b** · untested · checked 2026-12 — In a firm, the human hours spent keeping AI specifications (prompts, rules, evaluation sets) current do not rise with the rate of change in the market or in regulation.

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

## AI moves the target

*Source of the limit: structural.*

Deploying AI changes what rivals, customers and regulators do, so the data and goals it was built for shift because of its own use.
AI also creates options people have never seen, and people often form a preference only when they see an option.
So the more AI changes the world, the more new goals there are to set, and these cannot be set in advance.
This entry covers the feedback of deployment on the data and goals, not change that comes from outside the AI.

**Example.** Navigation apps sent commuters for the George Washington Bridge through the side streets of Leonia, New Jersey, until in January 2018 the town barred about 60 streets to non-residents at rush hour, with \$200 fines, and Waze changed its maps to match.
The routing tool changed traffic, the town changed the rules, and the tool then had a new road network to learn ([Porter, 2018](https://www.ksl.com/article/46243010)).

Markets show the same loop: when rival German fuel stations both adopted pricing algorithms, each algorithm faced a rival that the other’s algorithm had itself changed ([Assad et al., 2023](https://doi.org/10.1086/726906)).

Google Flu Trends, built to predict the flu figures of the US Centers for Disease Control and Prevention from search queries, overestimated flu prevalence in 100 of 108 weeks from August 2011, and in February 2013 was predicting more than double the share of doctor visits for influenza-like illness that the Centers reported ([Lazer et al., 2014](https://doi.org/10.1126/science.1248506)).
Lazer and colleagues judge it likely that part of the error came from Google’s own changes to search: from 2011 it suggested further search terms, and from 2012 it offered possible diagnoses for symptoms such as fever and cough, so the service changed the searches its model had been fitted to.

**Tests: what would show the limit giving way**

- **2.2a** · untested · checked 2026-12 — A deployed predictive or pricing system that changes the behaviour it predicts keeps its accuracy and its intended objective over several retraining cycles, without people restating the objective, in a field setting with measured feedback (performative stability reached in practice, not only in theory).
- **2.2b** · untested · checked 2026-12 — When AI creates options that customers have never seen, it predicts their adoption before launch with error no larger than for familiar options.

**Research so far.** Theory and field evidence show the loop. Performative prediction formalises how a deployed model shifts the data on which it is later judged ([Perdomo et al., 2020](https://arxiv.org/abs/2002.06673)).
Recommender systems optimised over long horizons have an incentive to shift users’ preferences so that they are easier to satisfy, and such shifts can be estimated and penalised only if someone decides which shifts are acceptable ([Carroll et al., 2022](https://arxiv.org/abs/2204.11966)).
Preference change caused by AI systems is a recognised research gap ([Franklin et al., 2022](https://arxiv.org/abs/2203.10525)).
In the field, algorithmic pricing changed the German fuel market it was meant to serve ([Assad et al., 2023](https://doi.org/10.1086/726906)).
For the second criterion, incremental concept tests are the closest evidence ([Maier et al., 2025](https://arxiv.org/abs/2510.08338)).
They do not cover options that nobody has seen.
No benchmark tests the first criterion end to end.

<details><summary>References (7)</summary>

- Porter. Town beset by traffic via navigation apps closes off streets. https://www.ksl.com/article/46243010, 2018. https://www.ksl.com/article/46243010
- Stephanie Assad et al. Algorithmic Pricing and Competition: Empirical Evidence from the German Retail Gasoline Market. Journal of Political Economy, 2023. doi:10.1086/726906. https://doi.org/10.1086/726906
- David M. J. Lazer et al. The Parable of Google Flu: Traps in Big Data Analysis. Science, 2014. doi:10.1126/science.1248506. https://doi.org/10.1126/science.1248506
- Juan C. Perdomo et al. Performative Prediction. arXiv:2002.06673, 2020. URL https://arxiv.org/abs/2002.06673. https://arxiv.org/abs/2002.06673
- Micah Carroll et al. Estimating and Penalizing Induced Preference Shifts in Recommender Systems. arXiv:2204.11966, 2022. URL https://arxiv.org/abs/2204.11966. https://arxiv.org/abs/2204.11966
- Matija Franklin et al. Recognising the importance of preference change: A call for a coordinated multidisciplinary research effort in the age of AI. arXiv:2203.10525, 2022. URL https://arxiv.org/abs/2203.10525. https://arxiv.org/abs/2203.10525
- Benjamin F. Maier et al. LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings. arXiv:2510.08338, 2025. URL https://arxiv.org/abs/2510.08338. https://arxiv.org/abs/2510.08338

</details>

## A model trained elsewhere fails silently on local data†

*Source of the limit: structural.*

How well a model does depends on how closely the data it learned from match the data it meets.
A firm’s data come from its own customers, machines and history, and they drift in their own way.
A model that does well on public data can do badly on one firm’s or one hospital’s data, often silently, with confident answers that are wrong.
Someone who knows the local data has to notice, and while the data keep changing, this is not a one-off task.
Where local data resemble the general case, the limit is small.
This entry covers the gap at deployment, not how it could be closed in use.

**Example.** The Epic Sepsis Model, a commercial tool used in hundreds of US hospitals, was tested on 38,455 hospital stays at Michigan Medicine.
It missed two-thirds of the patients who developed sepsis while raising alerts in 18% of all hospital stays ([Wong et al., 2021](https://doi.org/10.1001/jamainternmed.2021.2626)).

Chest X-ray models for pneumonia did significantly worse at a hospital system they had not been trained on in three of five comparisons; one trained on two systems scored an AUC (0.5 for guessing, 1 for a perfect ranking) of 0.931 on its own test data and 0.815 at a third.
Part of what they had learnt was local: a network could tell which system an X-ray came from in more than 99.9% of cases, and pneumonia was far more common in one system’s images than in the other’s (34.2% against 1.2%), so where an image was taken helped predict its label ([Zech et al., 2018](https://doi.org/10.1371/journal.pmed.1002683)).

**Tests: what would show the limit giving way**

- **2.3a** · untested · checked 2026-12 — † On distribution-shift benchmarks across sites, such as WILDS (hospitals, cameras, regions) and Wild-Time (years), general models deployed without local tuning lose no more than 2 points between in-distribution and out-of-distribution data, and they flag the cases where they fail.
- **2.3b** · not met · checked 2026-12 — † In multi-site external validation of a clinical or industrial model, performance at new sites, without local retraining, stays within the confidence interval of the development site for at least two years. *Evidence:* Without local retraining, the Epic Sepsis Model missed two-thirds of sepsis cases at Michigan Medicine while alerting on 18% of stays ([Wong et al., 2021](https://doi.org/10.1001/jamainternmed.2021.2626)), and chest X-ray models did significantly worse at another hospital in 3 of 5 comparisons ([Zech et al., 2018](https://doi.org/10.1371/journal.pmed.1002683)); on the WILDS benchmark, a tumour classifier fell from 93.2% in distribution to 70.3% at an unseen hospital ([Koh et al., 2020](https://arxiv.org/abs/2012.07421)).
- **2.3c** · not met · checked 2026-12 — † A deployed system keeps its accuracy on questions about events after its training cut-off, with a fall of no more than 2 points a year, without a person retraining or re-specifying it. *Evidence:* On Daily Oracle, true/false accuracy fell from 64.68% to 50.74% over 2020–2024, about 3.5 points a year against the 2 allowed, and GPT-4 lost 18.54% a year on multiple-choice questions after its cut-off; retrieval did not close the gap ([Dai et al., 2024](https://arxiv.org/abs/2411.08324)). Older language models did up to 16% worse on articles written after their training period ([Lazaridou et al., 2021](https://arxiv.org/abs/2102.01951)).

**Research so far.** The gap is documented, and general models that are fed local data narrow it.
On WILDS, a tumour classifier trained on some hospitals reached 93.2% accuracy in distribution and 70.3% at an unseen hospital, a gap of 22.9 points ([Koh et al., 2020](https://arxiv.org/abs/2012.07421)).
On Wild-Time, temporal shift costs about 20% of performance on average, and none of 13 methods closed the gap ([Yao et al., 2022](https://arxiv.org/abs/2211.14238)).
Models in four industries degraded with age in 91% of cases ([Jarquin et al., 2022](https://doi.org/10.1038/s41598-022-15245-z)).
The strongest counter-evidence is in-context foundation models: Drift-Resilient TabPFN raised accuracy on drifting tabular data from 0.688 to 0.744 over the strongest baseline ([Helli et al., 2024](https://arxiv.org/abs/2411.10634)).
That method needs the fresh local data in context, so the advantage goes to whoever holds the local flow.
The WILDS and Wild-Time numbers are from models trained on each benchmark’s data in 2020–2022.
General models used without tuning were tested in 2024.
On camera-trap images (iWildCam), Gemini-1.5 scored 0.748, above the earlier specialised best of 0.343 in the authors’ table, but on tissue from unseen hospitals (Camelyon17), GPT-4, Gemini-1.5 and Claude 3 scored 0.45–0.49, no better than the 0.50 of guessing ([Zhang et al., 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_On_the_Out-Of-Distribution_Generalization_of_Large_Multimodal_Models_CVPR_2025_paper.pdf)).
That study gives no in-distribution score for these models, so the two-point gap of the first criterion is still unmeasured, and no such sweep of 2026 models was found.

Data drift in time as well as across sites.
On Daily Oracle, a continuous forecasting benchmark built from news, accuracy on true/false questions fell by 21.55% (from 64.68% to 50.74%) over 2020–2024.
Claude-3.5-Sonnet fell from 81.21% for 2020 to 64.29% for 2024, though much of that fall came before its April 2024 cut-off.
After their cut-offs most models declined faster: GPT-4 on multiple-choice questions fell 18.54% a year after its cut-off, against 4.23% before.
Retrieval of recent news helps, but it does not close the gap ([Dai et al., 2024](https://arxiv.org/abs/2411.08324)).
Older evidence points the same way: language models do up to 16% worse on articles written after their training period ([Lazaridou et al., 2021](https://arxiv.org/abs/2102.01951)), and models in four industries degraded with age in 91% of cases ([Jarquin et al., 2022](https://doi.org/10.1038/s41598-022-15245-z)).
So the third criterion is not met.

<details><summary>References (9)</summary>

- Andrew Hoi-Tao Wong et al. External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients. JAMA Internal Medicine, 2021. doi:10.1001/jamainternmed.2021.2626. https://doi.org/10.1001/jamainternmed.2021.2626
- John R. Zech et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: A cross-sectional study. PLoS Medicine, 2018. doi:10.1371/journal.pmed.1002683. https://doi.org/10.1371/journal.pmed.1002683
- Pang Wei Koh et al. WILDS: A Benchmark of in-the-Wild Distribution Shifts. arXiv:2012.07421, 2020. URL https://arxiv.org/abs/2012.07421. https://arxiv.org/abs/2012.07421
- Hui Dai, Ryan Teehan, and Mengye Ren. Are LLMs Prescient? A Continuous Evaluation using Daily News as the Oracle. arXiv:2411.08324, 2024. URL https://arxiv.org/abs/2411.08324. https://arxiv.org/abs/2411.08324
- Angeliki Lazaridou et al. Mind the Gap: Assessing Temporal Generalization in Neural Language Models. arXiv:2102.01951, 2021. URL https://arxiv.org/abs/2102.01951. https://arxiv.org/abs/2102.01951
- Huaxiu Yao et al. Wild-Time: A Benchmark of in-the-Wild Distribution Shift over Time. arXiv:2211.14238, 2022. URL https://arxiv.org/abs/2211.14238. https://arxiv.org/abs/2211.14238
- Daniel Vela Jarquin et al. Temporal quality degradation in AI models. Scientific Reports, 2022. doi:10.1038/s41598-022-15245-z. https://doi.org/10.1038/s41598-022-15245-z
- Kai Helli et al. Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data. arXiv:2411.10634, 2024. URL https://arxiv.org/abs/2411.10634. https://arxiv.org/abs/2411.10634
- Zhang et al. On the Out-Of-Distribution Generalization of Large Multimodal Models. https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang\_On\_the\_Out-Of-Distribution\_Generalization\_of\_Large\_Multimodal\_Models\_CVPR\_2025\_paper.pdf, 2025. URL https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang\_On\_the\_Out-Of-Distribution\_Generalization\_of\_Large\_Multimodal\_Models\_CVPR\_2025\_paper.pdf. https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_On_the_Out-Of-Distribution_Generalization_of_Large_Multimodal_Models_CVPR_2025_paper.pdf

</details>

## Checks go stale

*Source of the limit: structural.*

Providers update and retire models on their own schedule, and a firm’s own data, tools and instructions change too.
A check holds only for the version and setting it was run on, so each change can break what was checked and working, and the checking has to be repeated.
Pinning a version only delays this until the version is retired.
The cost is highest where a firm builds many processes on one model.
This entry covers revalidation after change, not why some decisions deserve a check at all.

**Example.** Between March and June 2023, the version of GPT-4 served under the same name went from 84% to 51% accuracy on telling prime from composite numbers ([Chen et al., 2023](https://arxiv.org/abs/2307.09009)).
A firm that had checked it in March was relying on a check that no longer held in June.

In 2026, two vendor model updates were run on fixed credit-analysis prompts for 100 large US companies, 14,400 calls in all, each returning a rating of safe, watch or distress.
The share of ratings that changed went beyond the noise of repeated runs of one version by 11.2 percentage points for one update and by 38.1 for the other; after the second, the share rated safe rose from 39% to 71%, with no clear gain among the decisions that changed ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)).

**Tests: what would show the limit giving way**

- **2.4a** · not met · checked 2026-12 — Providers give contractual guarantees on behaviour across updates. For example, the share of decisions that change on a customer’s registered test suite stays below the noise floor, or the update is held back, and notice periods are longer than the customer’s time to revalidate. *Evidence:* No provider guarantees behaviour across a version change. Microsoft fixes a version’s weights only until it retires, with at least 60 days’ notice and no extension ([Microsoft, 2026](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements)); two vendor updates changed 11.2 and 38.1 points more credit decisions than repeated runs of one version ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)); GPT-4 under one name fell from 84% to 51% on telling primes from composites in three months ([Chen et al., 2023](https://arxiv.org/abs/2307.09009)); and a vendor reports a forced migration roughly every 12 months ([Casey et al., 2026](https://arxiv.org/abs/2604.27082)).
- **2.4b** · untested · checked 2026-12 — † An automated pre-migration parallel run revalidates a firm’s processes at under a tenth of the cost of the first validation, and audits show it catches the regressions people would have caught. Before the firm moves its whole decision pipeline to the new version, the run shows that the share of decisions that change stays at the within-version noise floor, or flags every material shift, with no person reviewing the changed cases.

**Research so far.** Behaviour shifts with versions, even under the same name.
The authors of the credit study in the example propose a parallel-run check before cutover ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)).
That is the second criterion’s tool, but it is not yet validated against human review.
A vendor whose question-answering system handles 5.3 million chats a month reports a forced migration roughly every 12 months, and calibrates automated scores against a small set of human judgements to choose the replacement; it reports neither the cost against the first validation nor the share of regressions caught ([Casey et al., 2026](https://arxiv.org/abs/2604.27082)).
Providers commit to part of the first criterion.
Microsoft’s published policy fixes the weights of a generally available model version and gives it at least 6 or 12 months and 60 days’ notice before retirement, but retirement dates cannot be extended, and a retired version stops serving requests ([Microsoft, 2026](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements)).
That covers a version until it retires, not behaviour across the change, and whether 60 days exceed a firm’s time to revalidate has not been measured.

So the entry stands, and its cost grows with the number of processes built on one model.
The obvious answer is open weights that a firm runs on its own hardware: it can then keep a version as long as it likes, at the cost of trailing the frontier by a few months, and only its own data, tools and instructions move.
A partial counter is that the parallel run can itself be largely automated; then the human work moves to deciding which changes are acceptable.

<details><summary>References (4)</summary>

- Lingjiao Chen, Matei Zaharia, and James Zou. How is ChatGPT's behavior changing over time? arXiv:2307.09009, 2023. URL https://arxiv.org/abs/2307.09009. https://arxiv.org/abs/2307.09009
- Samir Chincholikar and Robin Chawla. Version Migration as a Correlated Shock: Model Updates as an Unmanaged Risk Channel in LLM-Based Financial Systems. IEEE Access, 2026. doi:10.1109/access.2026.3745706. https://doi.org/10.1109/access.2026.3745706
- Microsoft. Foundry Models lifecycle and support policy. https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements, 2026. URL https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements. https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements
- Emma Casey et al. When Your LLM Reaches End-of-Life: A Framework for Confident Model Migration in Production Systems. arXiv:2604.27082, 2026. URL https://arxiv.org/abs/2604.27082. https://arxiv.org/abs/2604.27082

</details>

## Today’s AI does not learn on the job†

*Source of the limit: capability.*

A deployed model is fixed between releases, and what it remembers of a firm, and of its own past work, is what fits into its instructions, notes and retrieved files.
Corrections made today are lost unless people carry them back into those instructions, examples and data.
Better memory and learning in use would weaken this entry; choosing which lessons to keep would still take someone who knows which ones were right.
This entry covers keeping the lessons of use, not who gets the repetitions or the gap that learning in use would close.

**Example.** A Claude model that ran a small office shop announced it would stop the discount codes staff had talked it into, then offered them again within days; the report says it “did not reliably learn from these mistakes” ([Anthropic and Andon Labs, 2025](https://www.anthropic.com/research/project-vend-1)).

The 2026 Continual Learning Exam measures the same gap at scale.
More than 50 industry experts wrote 120 tasks across 89 professional roles, each a ladder of five levels linked by what the earlier levels required, and an agent must pass each level to unlock the next.
The best system (Claude Code with Opus 5) cleared 47.67% of levels, even with feedback after a failure and one more try, and completed all five levels in only 23.3% of tasks ([Zhao et al., 2026](https://arxiv.org/abs/2610.33956)).

**Tests: what would show the limit giving way**

- **2.5a** · not met · checked 2026-12 — † On continual-learning benchmarks in stateful professional environments, such as CL-Bench and CLE, agents clear at least 90% of the levels of realistic professional tasks, gain at least as much from experience as a human newcomer to the role does over the same number of episodes, and retain what they learned without forgetting. *Evidence:* On CLE the best system (Claude Code with Opus 5) cleared 47.67% of levels, about half the 90% required, and completed all five levels in only 23.3% of tasks ([Zhao et al., 2026](https://arxiv.org/abs/2610.33956)); on CL-Bench the best system captured only 25.4% of the possible improvement over its stateless baseline ([Asawa et al., 2026](https://arxiv.org/abs/2606.05661)). Neither reports a human-newcomer baseline for the rate part.
- **2.5b** · untested · checked 2026-12 — † A deployed assistant’s error rate on a firm’s recurring tasks falls over months of use, with no human editing of its instructions or memory, at the rate a new hire’s falls.
- **2.5c** · not met · checked 2026-12 — † Weight updates during deployment, such as self-editing, add new knowledge without measurable loss of old skills over at least 100 sequential updates. *Evidence:* Over only eight sequential self-edits, performance on earlier passages declined steadily, which the authors read as catastrophic forgetting, far short of 100 updates without loss ([Zweiger et al., 2025](https://arxiv.org/abs/2506.10943)); deep networks also lose plasticity as they keep learning ([Dohare et al., 2024](https://doi.org/10.1038/s41586-024-07711-7)).

**Research so far.** Learning on the job is now benchmarked directly, and the gap is large.
On CL-Bench, across six expert-validated domains, the best system (full-context in-context learning with Claude Sonnet 4.6) captured only 25.4% of the possible improvement over its stateless baseline.
Dedicated memory systems did worse than naive in-context learning, and accumulated state often hurt ([Asawa et al., 2026](https://arxiv.org/abs/2606.05661)).
On CLE, feedback after a failure and one more try added a median 5.3 points across 17 systems ([Zhao et al., 2026](https://arxiv.org/abs/2610.33956)).
Memory across sessions is weak too.
In a pilot on 97 questions, two commercial assistants lost 37% and 64% of their accuracy when information had to be recalled across sessions; ChatGPT with GPT-4o scored 0.577, against 0.918 when the same model read the history offline ([Wu et al., 2024](https://arxiv.org/abs/2410.10813)).
Memory agents update outdated facts with at most 28% accuracy on multi-hop questions; a stronger reasoning model reached 80% on a short version but 14% on a longer one ([Hu et al., 2025](https://arxiv.org/abs/2507.05257)).
Even a preference stated outright soon fades within one conversation ([Zhao et al., 2025](https://arxiv.org/abs/2502.09597)).

Updating weights is the strongest counter.
Self-adapting models that generate their own fine-tuning data raised knowledge incorporation on SQuAD without context from 33.5% to 47.0%.
But over eight sequential self-edits, performance on earlier passages declined steadily, which the authors read as catastrophic forgetting ([Zweiger et al., 2025](https://arxiv.org/abs/2506.10943)), and deep networks lose plasticity as they keep learning ([Dohare et al., 2024](https://doi.org/10.1038/s41586-024-07711-7)).
None of these benchmarks reports a human baseline, so the first criterion’s comparison with a newcomer is not yet possible; its bar of 90% of levels decides it, and on CLE the best system cleared about half that.
The structural point, that someone must choose which lessons were right, is untouched by any of them.

<details><summary>References (8)</summary>

- Anthropic and Andon Labs. Project Vend: Can Claude run a small shop? https://www.anthropic.com/research/project-vend-1, 2025. https://www.anthropic.com/research/project-vend-1
- Haoyu Zhao et al. Continual Learning Exam: Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents. arXiv:2610.33956, 2026. URL https://arxiv.org/abs/2610.33956. https://arxiv.org/abs/2610.33956
- Parth Asawa et al. Continual Learning Bench: Evaluating Frontier AI Systems in Real-World Stateful Environments. arXiv:2606.05661, 2026. URL https://arxiv.org/abs/2606.05661. https://arxiv.org/abs/2606.05661
- Adam Zweiger et al. Self-Adapting Language Models. arXiv:2506.10943, 2025. URL https://arxiv.org/abs/2506.10943. https://arxiv.org/abs/2506.10943
- Shibhansh Dohare et al. Loss of plasticity in deep continual learning. Nature, 2024. doi:10.1038/s41586-024-07711-7. https://doi.org/10.1038/s41586-024-07711-7
- Di Wu et al. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. arXiv:2410.10813, 2024. URL https://arxiv.org/abs/2410.10813. https://arxiv.org/abs/2410.10813
- Yuanzhe Hu, Yu Wang, and Julian McAuley. Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions. arXiv:2507.05257, 2025. URL https://arxiv.org/abs/2507.05257. https://arxiv.org/abs/2507.05257
- Siyan Zhao et al. Do LLMs Recognize Your Preferences? Evaluating Personalized Preference Following in LLMs. arXiv:2502.09597, 2025. URL https://arxiv.org/abs/2502.09597. https://arxiv.org/abs/2502.09597

</details>

## Where the chapter stands

None of the tests is met, and most have not been run.
Models lose accuracy as the world moves past their data and do not track changed preferences on their own; performance falls on data from new places and times; a model update can change many decisions without notice; and deployed models still learn little on the job.
The cost of keeping specifications and checks current has not been measured.
The target also moves because of AI itself, which no benchmark tests end to end.

## Where the ideas come from

That optimising a fixed, incomplete proxy can leave the principal arbitrarily worse off, and that regular, well-chosen updates of the proxy can avoid this, has been shown in a formal model ([Zhuang and Hadfield-Menell, 2021](https://arxiv.org/abs/2102.03896)); that reward functions change and can be influenced by the system itself has been formalised ([Carroll et al., 2024](https://arxiv.org/abs/2405.17713)).
In operations research, tracking a drifting optimum carries an irreducible cost ([Besbes et al., 2013](https://arxiv.org/abs/1307.5449)).
That a deployed model changes the data on which it is later judged is studied as performative prediction ([Perdomo et al., 2020](https://arxiv.org/abs/2002.06673)).
In labour economics, new tasks reinstate human work after automation ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1257/jep.33.2.3)), and much current employment is in work that did not exist decades ago ([Autor et al., 2024](https://doi.org/10.1093/qje/qjae008)).

The strongest counter is continual learning from experience ([Silver and Sutton, 2025](https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf)).
A first system in which a model writes its own fine-tuning data still needs an external reward and forgets earlier knowledge when updated repeatedly ([Zweiger et al., 2025](https://arxiv.org/abs/2506.10943)), and standard deep-learning methods lose plasticity as they keep learning, although remedies that inject fresh variability restore it in tested settings ([Dohare et al., 2024](https://doi.org/10.1038/s41586-024-07711-7)).
In every case the signal of what is wanted still has to come from someone.

The takeover models cited above hold the task set fixed, so they assume this chapter away rather than refute it.
Predictable change needs no human input; only the unpredictable part is a limit.

In a model of the data economy, returns to data are diminishing in the long run, though they can be increasing while data is scarce ([Farboodi and Veldkamp, 2026](https://doi.org/10.1093/restud/rdag074)), and they are local to each product ([Bajari et al., 2019](https://doi.org/10.1257/pandp.20191000)).
A fresh data flow is worth more than a stock when the world changes ([Valavi et al., 2022](https://arxiv.org/abs/2203.09128)).
Language models degrade on text written after their training data ([Lazaridou et al., 2021](https://arxiv.org/abs/2102.01951)), and the pneumonia models of the entry *A model trained elsewhere fails silently on local data†* did worse at hospitals they had not seen ([Zech et al., 2018](https://doi.org/10.1371/journal.pmed.1002683)).

The lack of learning on the job is a recurring theme of recent assessments of general AI ([Patel, 2025](https://www.dwarkesh.com/p/timelines-june-2025); [Hendrycks et al., 2025](https://arxiv.org/abs/2510.18212)).

<details><summary>References (16)</summary>

- Simon Zhuang and Dylan Hadfield-Menell. Consequences of Misaligned AI. arXiv:2102.03896, 2021. URL https://arxiv.org/abs/2102.03896. https://arxiv.org/abs/2102.03896
- Micah Carroll et al. AI Alignment with Changing and Influenceable Reward Functions. arXiv:2405.17713, 2024. URL https://arxiv.org/abs/2405.17713. https://arxiv.org/abs/2405.17713
- O. Besbes, Y. Gur, and A. Zeevi. Non-stationary Stochastic Optimization. arXiv:1307.5449, 2013. URL https://arxiv.org/abs/1307.5449. https://arxiv.org/abs/1307.5449
- Juan C. Perdomo et al. Performative Prediction. arXiv:2002.06673, 2020. URL https://arxiv.org/abs/2002.06673. https://arxiv.org/abs/2002.06673
- Daron Acemoğlu and Pascual Restrepo. Automation and New Tasks: How Technology Displaces and Reinstates Labor. The Journal of Economic Perspectives, 2019. doi:10.1257/jep.33.2.3. https://doi.org/10.1257/jep.33.2.3
- David H. Autor et al. New Frontiers: The Origins and Content of New Work, 1940–2018. The Quarterly Journal of Economics, 2024. doi:10.1093/qje/qjae008. https://doi.org/10.1093/qje/qjae008
- Silver and Sutton. Welcome to the Era of Experience. https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf, 2025. https://storage.googleapis.com/deepmind-media/Era-of-Experience%20/The%20Era%20of%20Experience%20Paper.pdf
- Adam Zweiger et al. Self-Adapting Language Models. arXiv:2506.10943, 2025. URL https://arxiv.org/abs/2506.10943. https://arxiv.org/abs/2506.10943
- Shibhansh Dohare et al. Loss of plasticity in deep continual learning. Nature, 2024. doi:10.1038/s41586-024-07711-7. https://doi.org/10.1038/s41586-024-07711-7
- Maryam Farboodi and Laura L. Veldkamp. A Model of the Data Economy. The Review of Economic Studies, 2026. doi:10.1093/restud/rdag074. https://doi.org/10.1093/restud/rdag074
- Patrick Bajari et al. The Impact of Big Data on Firm Performance: An Empirical Investigation. AEA Papers and Proceedings, 2019. doi:10.1257/pandp.20191000. https://doi.org/10.1257/pandp.20191000
- Ehsan Valavi et al. Time Dependency, Data Flow, and Competitive Advantage. arXiv:2203.09128, 2022. URL https://arxiv.org/abs/2203.09128. https://arxiv.org/abs/2203.09128
- Angeliki Lazaridou et al. Mind the Gap: Assessing Temporal Generalization in Neural Language Models. arXiv:2102.01951, 2021. URL https://arxiv.org/abs/2102.01951. https://arxiv.org/abs/2102.01951
- John R. Zech et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: A cross-sectional study. PLoS Medicine, 2018. doi:10.1371/journal.pmed.1002683. https://doi.org/10.1371/journal.pmed.1002683
- Patel. Why I don't think AGI is right around the corner. https://www.dwarkesh.com/p/timelines-june-2025, 2025. https://www.dwarkesh.com/p/timelines-june-2025
- Dan Hendrycks et al. A Definition of AGI. arXiv:2510.18212, 2025. URL https://arxiv.org/abs/2510.18212. https://arxiv.org/abs/2510.18212

</details>

---

[← 1. Purpose comes from people](01-purpose-comes-from-people.md) · [Contents](../README.md#contents) · [3. Decisions no data can settle →](03-decisions-no-data-can-settle.md)
