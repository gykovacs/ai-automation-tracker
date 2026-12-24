# 16. Shared models make everyone alike

*Part VIII. What happens when everyone does it?*

What feeds the models also makes them alike.
When everyone uses the same few models, everyone gets similar answers and makes similar mistakes.

**Entries**

- [Models lean towards the typical†](#models-lean-towards-the-typical)
- [Shared models fail together](#shared-models-fail-together)
- [When many firms fail together, the public pays](#when-many-firms-fail-together-the-public-pays)
- [An economy on shared models needs variety from people, or a person to choose](#an-economy-on-shared-models-needs-variety-from-people-or-a-person-to-choose)

## Models lean towards the typical†

*Source of the limit: capability.*

A language model learns the whole spread of human text, but to write well it is made to cut off the unreliable tail of that spread, and preference training then pushes it towards answers most raters like.
So its output is more typical than people’s, and different models resemble one another.
Where value lies in surprise, as in poetry, design, research and strategy, the prize is the unexpected choice that, once seen, feels right; wider sampling gives the unexpected, not the right.
Quality is not the issue: models trained on one author’s works now write prose that expert readers prefer.
Range is.
And as the typical gets cheap, its value falls, so value moves towards what models are least drawn to.
Where the standard answer is what is wanted, this limit does not apply.
This entry covers the narrow range of one model’s output, not what the economy loses when all firms use such models.

**Example.** Asked a thousand times for a joke in 2023, ChatGPT gave 1,008 jokes, of which 917 were variants of the same 25, all of them existing jokes; the top four alone, led by the scarecrow “outstanding in his field”, made up about half ([Jentzsch and Kersting, 2023](https://arxiv.org/abs/2306.04563)).

Teaching materials show the same pull.
Asked directly for maths problems, models made 81% of them computation tasks, against about 49% of problems written by people; in feedback on student essays, corrections made up 56% of model comments against 25% of human ones, while problems and comments that ask students to connect or evaluate ideas, already uncommon, became rarer still.
Overall the model outputs were 78% more similar lexically and 51% more similar semantically than the human-written ones ([Tan et al., 2026](https://arxiv.org/abs/2611.14828)).

**Tests: what would show the limit giving way**

- **16.1a** · not met · checked 2026-12 — † On diversity benchmarks such as NoveltyBench and Infinity-Chat, default model outputs (no special prompting) match the diversity of a comparable human population. *Evidence:* At default settings all 20 models tested were significantly less diverse than human writers on NoveltyBench ([Zhang et al., 2025b](https://arxiv.org/abs/2504.05228)); in teaching tasks model outputs were 78% more similar lexically and 51% more semantically than human-written ones ([Tan et al., 2026](https://arxiv.org/abs/2611.14828)); on creativity tests models’ responses are far more alike than people’s ([Wenger and Kenett, 2026](https://doi.org/10.1093/pnasnexus/pgag042)); and in 79% of cases a model’s answers to one open query exceed 0.8 average similarity ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954)). Parity came only with special prompting.
- **16.1b** · untested · checked 2026-12 — In blind judging by experts, not only lay readers, AI work wins juried prizes or top placements where novelty is the criterion (literary, design or research awards), at a rate comparable to human entrants.
- **16.1c** · not met · checked 2026-12 — † AI-proposed research ideas keep their novelty advantage after they are carried out, judged blind by experts. *Evidence:* In the one study that carried ideas out, AI-proposed research ideas, rated more novel than experts’ beforehand, lost that edge once executed and scored no higher than the experts’ ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).

**Research so far.** At default settings, models are less diverse than people, but much of the gap can be prompted away.
NoveltyBench finds that 20 leading models produce significantly less diversity than human writers, and larger models in a family are often less diverse.
Yet asking a model to regenerate with its earlier answers in view lets Claude 3 Opus, GPT-4o and Gemini 2.0 Pro roughly match the diversity of human writers ([Zhang et al., 2025b](https://arxiv.org/abs/2504.05228)).
Verbalized sampling raises the diversity of creative writing 1.6–2.1-fold and recovers 66.8% of the base model’s diversity, which locates part of the collapse in alignment data that favour typical text ([Zhang et al., 2025a](https://arxiv.org/abs/2510.01171)).
Responses of a model to the same open-ended query are similar: in 79% of cases, their average pairwise similarity exceeds 0.8 ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954)).
A reanalysis finds that much of this similarity also appears between responses that express different ideas, which weakens the “hivemind” reading ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)).
On standard creativity tests, models match humans individually, but their responses are far more similar to each other than human responses are ([Wenger and Kenett, 2026](https://doi.org/10.1093/pnasnexus/pgag042)).
Professional authors’ text is on average 66.2% more original, by a measure of reuse of existing text, than that of language models, and prompting for creativity did not close that gap ([Lu et al., 2024](https://arxiv.org/abs/2410.04265)).
In the teaching tasks of the example, prompting for diversity changed mainly surface features ([Tan et al., 2026](https://arxiv.org/abs/2611.14828)).

The strongest counter-evidence concerns audiences.
Lay readers could not tell AI poems from those of canonical poets and rated the AI poems more favourably ([Porter and Édouard Machery, 2024](https://doi.org/10.1038/s41598-024-76900-1)).
Research ideas from models were rated more novel than experts’ ideas, but they lost that edge once carried out ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).
Without special prompting, the first criterion is not met; with prompting it is met in part.
No study has tested the second, on juried novelty.
The nearest case is a fully AI-generated paper that scored above the average acceptance threshold at a machine learning workshop that accepted 70% of submissions, a pass rather than a prize ([Lu et al., 2026](https://doi.org/10.1038/s41586-026-10265-5)).
The third has failed in the one execution study so far.
That value moves to the improbable as the probable gets cheap is an economic claim.
No study measures it directly.

<details><summary>References (11)</summary>

- Sophie Jentzsch and Kristian Kersting. ChatGPT is fun, but it is not funny! Humor is still challenging Large Language Models. arXiv:2306.04563, 2023. URL https://arxiv.org/abs/2306.04563. https://arxiv.org/abs/2306.04563
- Mei Tan et al. LLMs and the Homogenization of Teaching. arXiv:2611.14828, 2026. URL https://arxiv.org/abs/2611.14828. https://arxiv.org/abs/2611.14828
- Yiming Zhang et al. NoveltyBench: Evaluating Language Models for Humanlike Diversity. arXiv:2504.05228, 2025b. URL https://arxiv.org/abs/2504.05228. https://arxiv.org/abs/2504.05228
- Emily Wenger and Yoed Nissan Kenett. Large language models are homogeneously creative. PNAS Nexus, 2026. doi:10.1093/pnasnexus/pgag042. https://doi.org/10.1093/pnasnexus/pgag042
- Liwei Jiang et al. Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond). arXiv:2510.22954, 2025. URL https://arxiv.org/abs/2510.22954. https://arxiv.org/abs/2510.22954
- Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas. arXiv:2506.20803, 2025. URL https://arxiv.org/abs/2506.20803. https://arxiv.org/abs/2506.20803
- Jiayi Zhang et al. Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity. arXiv:2510.01171, 2025a. URL https://arxiv.org/abs/2510.01171. https://arxiv.org/abs/2510.01171
- Rylan Schaeffer et al. How Strong Is the Evidence for the Artificial Hivemind? Reevaluating Evidence for the Open-Ended Homogeneity of Language Models. arXiv:2609.33936, 2026. URL https://arxiv.org/abs/2609.33936. https://arxiv.org/abs/2609.33936
- Ximing Lu et al. AI as Humanity's Salieri: Quantifying Linguistic Creativity of Language Models via Systematic Attribution of Machine Text against Web Text. arXiv:2410.04265, 2024. URL https://arxiv.org/abs/2410.04265. https://arxiv.org/abs/2410.04265
- Brian C. Porter and Édouard Machery. AI-generated poetry is indistinguishable from human-written poetry and is rated more favorably. Scientific Reports, 2024. doi:10.1038/s41598-024-76900-1. https://doi.org/10.1038/s41598-024-76900-1
- Chris Lu et al. Towards end-to-end automation of AI research. Nature, 2026. doi:10.1038/s41586-026-10265-5. https://doi.org/10.1038/s41586-026-10265-5

</details>

## Shared models fail together

*Source of the limit: structural.*

When many firms rely on the same few models, they make the same mistakes at the same time.
Losses that strike many policyholders at once are hard to insure.
Insurers have begun to exclude AI risks from standard cover ([Insurance Journal, 2026b](https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm)), which leaves the risk with the firm and with the people who must contain it.
The same correlation limits AI that checks AI.

**Example.** On 19 July 2024 one faulty update to a security program used by many firms crashed Windows computers across the world at once, grounding airlines and disrupting hospitals and banks ([CrowdStrike, 2024](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf); [Parametrix, 2024](https://cdn.prod.website-files.com/64b69422439318309c9f1e44/66a24d5478783782964c1f6f_CrowdStrikes%20Impact%20on%20the%20Fortune%20500_%202024%20_Parametrix%20Analysis.pdf)).
About a quarter of the Fortune 500 were hit, with losses estimated at \$5.4 billion, of which only an estimated 10–20% was insured ([Parametrix, 2024](https://cdn.prod.website-files.com/64b69422439318309c9f1e44/66a24d5478783782964c1f6f_CrowdStrikes%20Impact%20on%20the%20Fortune%20500_%202024%20_Parametrix%20Analysis.pdf)).

Shared failure also shows in who is failed.
Commercial services from Google, Microsoft, Amazon and others that read sentiment, faces and speech, tested on eleven datasets, failed the same cases more often than independent errors would, so some users were misclassified by every service.
When Amazon’s sentiment service cut its error rate on one dataset by 2.5% between 2020 and 2021, none of its 303 improvements was on a case that the other two services had both failed ([Toups et al., 2023](https://arxiv.org/abs/2307.05862)).

**Tests: what would show the limit giving way**

- **16.2a** · untested · checked 2026-12 — † Across frontier models from different providers, agreement conditional on both being wrong is no higher than among independent human experts answering the same held-out multiple-choice items.
- **16.2b** · partly met · checked 2026-12 — Insurers offer affirmative AI cover without aggregate exclusions for foundation-model failure. *Evidence:* Affirmative cover exists, such as a Lloyd’s coverholder’s policies since April 2025 that pay when an AI system underperforms ([Armilla AI, 2025](https://www.armilla.ai/resources/armilla-launches-affirmative-ai-liability-insurance-with-lloyds-underwriter-chaucer)), but no public product covers aggregation across many insureds ([Leung et al., 2026](https://arxiv.org/abs/2605.18784)); generative-AI exclusions for general liability have been available since January 2026 ([Insurance Journal, 2026a](https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm)), and insurers have begun to exclude AI risks from standard cover ([Insurance Journal, 2026b](https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm)).

**Research so far.** Errors are strongly correlated.
On HELM, pairs of models agree about 60% of the time when both are wrong, against 33% by chance; people’s errors are correlated too ([Hedden and Raghavan, 2026](https://arxiv.org/abs/2604.06047)), and in one dermatology comparison human dermatologists were more alike than the models ([Toups et al., 2023](https://arxiv.org/abs/2307.05862)), but no study found measures human experts on the same multiple-choice items, so the first criterion is untested.
The nearest measurement is on paper ratings: across 1,404 submissions to six machine-learning venues, the scoring errors of eight models from eight families correlated at 0.36 to 0.62, two to four times the correlation between human reviewers, and after correction for measurement error the human figure fell from 0.19 to 0.00 while the models’ stayed at 0.34 (p. 4, Table 12) ([Wei et al., 2026](https://arxiv.org/abs/2612.05742)).
Larger and more accurate models are more correlated, even across providers and architectures ([Kim et al., 2025](https://arxiv.org/abs/2506.07962)).
In the study of the example, improvements to one service rarely helped those failed by all ([Toups et al., 2023](https://arxiv.org/abs/2307.05862)).

Insurance is adjusting.
A coding of 55 AI threat classes against 26 insurance products finds that foundation-model concentration is the clearest new insurability frontier, because one upstream failure correlates losses across many insureds ([Leung et al., 2026](https://arxiv.org/abs/2605.18784)).
Cover is growing in both directions, with affirmative policies for AI failures and exclusions of AI from standard policies.
But in a coding of public products, none covers aggregation across many insureds ([Leung et al., 2026](https://arxiv.org/abs/2605.18784)), and the announcements of affirmative cover do not say how losses from one shared model failing across many insureds are capped.

How far from the criterion: far.
Correlation rises with capability ([Kim et al., 2025](https://arxiv.org/abs/2506.07962)).
The strongest counter is that welfare costs of monoculture are debated ([Hedden and Raghavan, 2026](https://arxiv.org/abs/2604.06047)).

<details><summary>References (10)</summary>

- Insurance Journal. Insurer Interest in AI Coverage Exclusions Growing as Risk Becomes Omnipresent. https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm, 2026b. https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm
- CrowdStrike. External Technical Root Cause Analysis: Channel File 291. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf, 2024. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf
- Parametrix. CrowdStrike's Impact on the Fortune 500: 2024 Parametrix Analysis. https://cdn.prod.website-files.com/64b69422439318309c9f1e44/66a24d5478783782964c1f6f\_CrowdStrikes%20Impact%20on%20the%20Fortune%20500\_%202024%20\_Parametrix%20Analysis.pdf, 2024. https://cdn.prod.website-files.com/64b69422439318309c9f1e44/66a24d5478783782964c1f6f_CrowdStrikes%20Impact%20on%20the%20Fortune%20500_%202024%20_Parametrix%20Analysis.pdf
- Connor Toups et al. Ecosystem-level Analysis of Deployed Machine Learning Reveals Homogeneous Outcomes. arXiv:2307.05862, 2023. URL https://arxiv.org/abs/2307.05862. https://arxiv.org/abs/2307.05862
- Armilla AI. Armilla launches affirmative AI liability insurance with Lloyd's underwriter Chaucer. https://www.armilla.ai/resources/armilla-launches-affirmative-ai-liability-insurance-with-lloyds-underwriter-chaucer, 2025. URL https://www.armilla.ai/resources/armilla-launches-affirmative-ai-liability-insurance-with-lloyds-underwriter-chaucer. https://www.armilla.ai/resources/armilla-launches-affirmative-ai-liability-insurance-with-lloyds-underwriter-chaucer
- Alex Leung et al. The Insurability Frontier of AI Risk: Mapping Threats to Affirmative Coverage, Silent Exposures, and Exclusions. arXiv:2605.18784, 2026. URL https://arxiv.org/abs/2605.18784. https://arxiv.org/abs/2605.18784
- Insurance Journal. Arising Out of AI? New AI Exclusions and the Coming Coverage Fights. https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm, 2026a. URL https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm. https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm
- Brian Hedden and Manish Raghavan. Algorithmic Monoculture and its Critics. arXiv:2604.06047, 2026. URL https://arxiv.org/abs/2604.06047. https://arxiv.org/abs/2604.06047
- Yuxiang Wei et al. Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages. arXiv:2612.05742, 2026. URL https://arxiv.org/abs/2612.05742. https://arxiv.org/abs/2612.05742
- Elliot Kim et al. Correlated Errors in Large Language Models. arXiv:2506.07962, 2025. URL https://arxiv.org/abs/2506.07962. https://arxiv.org/abs/2506.07962

</details>

## When many firms fail together, the public pays

*Source of the limit: market.*

Insurance works by pooling losses that do not strike at once.
When many firms rely on the same few models, one failure upstream strikes them all together, and no premium can cover that maximum loss.
What private markets cannot hold has in the past fallen on the state, and through it on taxpayers.
So someone must decide in advance how much correlated AI risk the public will carry.
This entry covers who ends up bearing a loss too large and too correlated for private cover, not the correlation itself or the cover firms can buy.

**Example.** In 2022 the US Government Accountability Office found that private cyber insurance and the federal terrorism backstop were both “limited in their ability to cover potentially catastrophic losses from systemic cyberattacks”.
Insurers were excluding cyber warfare and infrastructure outages, and the GAO asked the Treasury and the national cyber agency to assess whether a federal insurance response was needed ([U.S. Government Accountability Office, 2022](https://www.gao.gov/products/gao-22-104256)).
Under the terrorism programme, once an insurer has paid its deductible, the government reimburses 80% of further losses, up to a cap of \$100 billion ([U.S. Government Accountability Office, 2022](https://www.gao.gov/products/gao-22-104256)).

**Tests: what would show the limit giving way**

- **16.3a** · untested · checked 2026-12 — By 2030 private capital takes on the risk of many firms failing together through one AI provider, without public support: a catastrophe bond or reinsurance pool with a published trigger tied to provider incidents is placed.
- **16.3b** · untested · checked 2026-12 — A correlated AI failure causing losses of at least \$1 billion is borne by insurers and the firms hit, without government guarantees, liquidity facilities or statutory schemes.

**Research so far.** The chain from shared models to public losses has each of its links documented, but not yet for AI as a whole.
The Financial Stability Board warns that shocks to firms using the same models and data “could affect the segment as if it were a single institution” ([Financial Stability Board, 2024](https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/)).
AI systems in finance see risk in the same way and are surprised in the same way, which amplifies booms and busts ([Daníelsson et al., 2021](https://doi.org/10.1016/j.jbankfin.2021.106290)).
Correlated losses break insurability: in 994 cyber losses, interrelated losses were among the main obstacles to a sustainable market, and the state as insurer of last resort was discussed as a remedy for the lack of reinsurance ([Biener et al., 2014](https://doi.org/10.1057/gpp.2014.19)).
For foundation models, loss independence and economic feasibility both fail for structural reasons; a public backstop is the structure that can hold the tail, but it is likely to come last ([Leung et al., 2026](https://arxiv.org/abs/2605.18784)).

Where private markets could not hold such losses, the public did.
The median direct fiscal cost of a systemic banking crisis is 6.7% of GDP in high-income countries, and guarantees are not counted in that figure.
In March 2023 uninsured depositors at two failed US banks were fully protected, backed by a Treasury guarantee ([Laeven and Valencia, 2026](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf)).

How far from the criterion: untested; no AI loss has yet been carried by the public.
The strongest counter is that the first responses are private: insurers cap and exclude aggregate AI risk, which leaves the loss with the firms hit rather than with the state, at least until a failure is large enough to force a rescue.

<details><summary>References (6)</summary>

- U.S. Government Accountability Office. Cyber Insurance: Action Needed to Assess Potential Federal Response to Catastrophic Attacks. GAO-22-104256, 2022. URL https://www.gao.gov/products/gao-22-104256. https://www.gao.gov/products/gao-22-104256
- Financial Stability Board. The Financial Stability Implications of Artificial Intelligence. https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/, 2024. URL https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/. https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/
- Jón Daníelsson, Robert Macrae, and Andreas Uthemann. Artificial intelligence and systemic risk. Journal of Banking & Finance, 2021. doi:10.1016/j.jbankfin.2021.106290. https://doi.org/10.1016/j.jbankfin.2021.106290
- Christian Gottlob Biener, Martin Eling, and Jan Hendrik Wirfs. Insurability of Cyber Risk: An Empirical Analysis. The Geneva Papers on Risk and Insurance - Issues and Practice, 2014. doi:10.1057/gpp.2014.19. https://doi.org/10.1057/gpp.2014.19
- Alex Leung et al. The Insurability Frontier of AI Risk: Mapping Threats to Affirmative Coverage, Silent Exposures, and Exclusions. arXiv:2605.18784, 2026. URL https://arxiv.org/abs/2605.18784. https://arxiv.org/abs/2605.18784
- Luc Laeven and Fabián Valencia. Systemic Banking Crises Database: 1970-2025. IMF Working Paper WP/26/94, 2026. URL https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf. https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf

</details>

## An economy on shared models needs variety from people, or a person to choose

*Source of the limit: structural.*

An economy adapts by selection among firms that do things differently.
If all firms use the same models trained on the same text, they see the same opportunities and drift towards the same strategies, products and prices, and an economy with little variation has little to select from when conditions change.
Different models, own data and deliberate sampling supply some variety; people whose views do not come from the models, such as unusual founders, local tastes and dissenting experts, supply the rest.
Firms herded before AI too; the question is whether shared models make it worse.
This entry is about lost exploration, not errors made at the same time.

Ask a question three times, or ask three AIs.
If the answers are essentially the same, everyone who asks gets the same thing, and the world drifts towards one answer and one style: the pull towards the typical and shared failures.
If the answers differ, something is missing; disagreement in meaning between sampled answers is itself a signal that the model is making things up, at least for one common kind of error ([Farquhar et al., 2024](https://doi.org/10.1038/s41586-024-07421-0)).
Then someone must choose.
Drawing more samples raises the chance that a good one is among them, but without an independent check the picking stalls: majority voting and reward models stop improving after about a hundred samples on maths word problems, well below the share of problems some sample solves ([Brown et al., 2024](https://arxiv.org/abs/2407.21787)).
A person with taste and a stake in the result can do that picking.
A designer of game assets, for instance, could keep the work by having the AI draw three candidates and picking the best.
Among artists using text-to-image AI, those who explored more novel ideas produced work their peers rated higher, and the authors conclude that ideation and filtering become the necessary skills ([Zhou and Lee, 2024](https://doi.org/10.1093/pnasnexus/pgae052)).
The argument needs a chooser who beats chance and is independent of the model: an AI chooser shares its blind spots, although where the majority answer tends to be right, voting among samples already helps ([Wang et al., 2022](https://arxiv.org/abs/2203.11171)).
Choosing also draws on the same pool of attention.
The hypothesis is that either way a person is needed, as a source of variety or as the one who chooses; no study has yet tested it.
This entry covers lost exploration and the need for an independent chooser, not why each model’s output is narrow.

**Example.** Asked to write a metaphor about time, 25 language models from different makers, sampled 50 times each, gave mostly one answer, “time is a river”, with “time is a weaver” a distant second ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954)); a reanalysis finds more distinct metaphors than that, but river still in 80–90% of answers ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)).

A crop shows what a lack of variety costs when conditions change.
The late blight of the 1840s was caused by a single genotype of the pathogen, and the potato varieties then grown in Europe and North America were all fully susceptible to it, so there was no resistant variety to fall back on.
In Ireland, where people depended most on the potato, the famine that followed killed about a million people and forced another million to leave ([Yoshida et al., 2013](https://doi.org/10.7554/elife.00731)).

**Tests: what would show the limit giving way**

- **16.4a** · not met · checked 2026-12 — † Responses to open-ended prompts pooled across models are as diverse as responses pooled across people, at the same quality, against a human baseline and with a demanding null (same prompt, different idea), and outputs from different providers are no more similar to each other than human responses are, so that variety need not come from people. *Evidence:* Against a human baseline, LLM responses on creativity tests are far more alike than people’s ([Wenger and Kenett, 2026](https://doi.org/10.1093/pnasnexus/pgag042)); on 100 open-ended prompts, inter-model homogeneity is pronounced ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954)). Under a demanding null, 20–32% of pairs with different ideas still exceed the similarity threshold, against 28–44% of all pairs, which weakens but does not reverse it ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)).
- **16.4b** · untested · checked 2026-12 — Firms that rely on the same model show no more convergence in product descriptions, prices or strategy than firms that rely on different models or none.
- **16.4c** · untested · checked 2026-12 — † On open tasks without an automatic check, an AI chooser that picks among several AI candidates selects the candidate that experts rate best, in blind ratings, as often as a skilled human chooser does.

**Research so far.** Different models give similar open-ended answers: on 100 open-ended prompts drawn from 26,000 real ones, intra-model repetition and inter-model homogeneity are pronounced ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954)).
A re-analysis finds the evidence weaker than claimed.
Under a more demanding null, 20–32% of pairs with different ideas still exceed the paper’s threshold, against 28–44% of all pairs, and the paper had no human baseline ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)).
A study with a human baseline finds that LLM responses on standard creativity tests are much more similar to each other than human responses are ([Wenger and Kenett, 2026](https://doi.org/10.1093/pnasnexus/pgag042)).
Simple prompting reduces similarity in embedding space, though not significantly the number of distinct ideas ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)).

How far from the criterion: far on the evidence with a human baseline; no firm-level test exists.
The strongest counter is [Schaeffer et al. (2026)](https://arxiv.org/abs/2609.33936): homogeneity is partly a measurement artefact and partly reducible by prompting.

More samples raise the chance that a good one exists.
With 250 samples instead of one, and unit tests to pick among them, the share of software issues solved rose from 15.9% to 56%.
Without such a check, on maths word problems, majority voting and reward models stop improving after about a hundred samples, while the share of problems some sample solves keeps rising above 95% ([Brown et al., 2024](https://arxiv.org/abs/2407.21787)).
Where one answer is correct and the majority tends to find it, voting among samples already helps ([Wang et al., 2022](https://arxiv.org/abs/2203.11171)).
Disagreement in meaning among samples flags one common kind of made-up answer ([Farquhar et al., 2024](https://doi.org/10.1038/s41586-024-07421-0)); it says when to doubt, not which answer is right.
Models are far less varied than people on open questions, though asking them to state a distribution recovers much variety ([Zhang et al., 2025b](https://arxiv.org/abs/2504.05228); [Zhang et al., 2025a](https://arxiv.org/abs/2510.01171)).
On the human side, artists using image AI who explored more novel ideas produced work their peers rated higher, and the authors name ideation and filtering as the necessary skills ([Zhou and Lee, 2024](https://doi.org/10.1093/pnasnexus/pgae052)).
No study found tests the third criterion: a blind comparison of human and AI choosers on the same candidates.
Proxies point against AI choosers: the best off-the-shelf judge agreed with human preferences between stories 73% of the time, below reward models trained on human labels (78%) ([Fein et al., 2025](https://arxiv.org/abs/2507.00769)), and on writing quality most leading LLM judges barely beat random ([Chakrabarty et al., 2025](https://arxiv.org/abs/2504.07532)).

<details><summary>References (12)</summary>

- Sebastian Farquhar et al. Detecting hallucinations in large language models using semantic entropy. Nature, 2024. doi:10.1038/s41586-024-07421-0. https://doi.org/10.1038/s41586-024-07421-0
- Bradley Brown et al. Large Language Monkeys: Scaling Inference Compute with Repeated Sampling. arXiv:2407.21787, 2024. URL https://arxiv.org/abs/2407.21787. https://arxiv.org/abs/2407.21787
- Eric Zhou and Dokyun Lee. Generative artificial intelligence, human creativity, and art. PNAS Nexus, 2024. doi:10.1093/pnasnexus/pgae052. https://doi.org/10.1093/pnasnexus/pgae052
- Xuezhi Wang et al. Self-Consistency Improves Chain of Thought Reasoning in Language Models. arXiv:2203.11171, 2022. URL https://arxiv.org/abs/2203.11171. https://arxiv.org/abs/2203.11171
- Liwei Jiang et al. Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond). arXiv:2510.22954, 2025. URL https://arxiv.org/abs/2510.22954. https://arxiv.org/abs/2510.22954
- Rylan Schaeffer et al. How Strong Is the Evidence for the Artificial Hivemind? Reevaluating Evidence for the Open-Ended Homogeneity of Language Models. arXiv:2609.33936, 2026. URL https://arxiv.org/abs/2609.33936. https://arxiv.org/abs/2609.33936
- Kentaro Yoshida et al. The rise and fall of the Phytophthora infestans lineage that triggered the Irish potato famine. eLife, 2013. doi:10.7554/elife.00731. https://doi.org/10.7554/elife.00731
- Emily Wenger and Yoed Nissan Kenett. Large language models are homogeneously creative. PNAS Nexus, 2026. doi:10.1093/pnasnexus/pgag042. https://doi.org/10.1093/pnasnexus/pgag042
- Yiming Zhang et al. NoveltyBench: Evaluating Language Models for Humanlike Diversity. arXiv:2504.05228, 2025b. URL https://arxiv.org/abs/2504.05228. https://arxiv.org/abs/2504.05228
- Jiayi Zhang et al. Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity. arXiv:2510.01171, 2025a. URL https://arxiv.org/abs/2510.01171. https://arxiv.org/abs/2510.01171
- Daniel Fein et al. LitBench: A Benchmark and Dataset for Reliable Evaluation of Creative Writing. arXiv:2507.00769, 2025. URL https://arxiv.org/abs/2507.00769. https://arxiv.org/abs/2507.00769
- Tuhin Chakrabarty, Philippe Laban, and Chien-Sheng Wu. AI-Slop to AI-Polish? Aligning Language Models through Edit-Based Writing Rewards and Test-time Computation. arXiv:2504.07532, 2025. URL https://arxiv.org/abs/2504.07532. https://arxiv.org/abs/2504.07532

</details>

## Where the chapter stands

Errors are strongly correlated across models and more so as capability rises, and default outputs are less varied than people’s, though sampling recovers part of the variety.
No firm-level test of lost exploration exists, and no blind comparison of human and AI choosers on the same candidates.
No AI loss has yet been carried by the public; the first responses to correlated AI risk are private caps and exclusions.

## Where the ideas come from

On the typical: human text is much less probable under a language model than the text the model produces when it picks the most probable words ([Holtzman et al., 2019](https://arxiv.org/abs/1904.09751)), and alignment by human feedback markedly reduces the diversity of answers to the same input, at least in summarisation, while improving generalisation ([Kirk et al., 2023](https://arxiv.org/abs/2310.06452)).
Models are far less diverse than people on open questions ([Zhang et al., 2025b](https://arxiv.org/abs/2504.05228)), though asking a model to state a distribution of answers recovers much diversity ([Zhang et al., 2025a](https://arxiv.org/abs/2510.01171)).
On quality the evidence has moved.
Stories written by 2023 models passed tests of creativity far less often than those of professional writers ([Chakrabarty et al., 2023](https://arxiv.org/abs/2309.14556)), but in a preregistered 2025 study expert readers preferred prose from a model fine-tuned on an author’s works to that of trained writers ([Chakrabarty et al., 2025](https://arxiv.org/abs/2510.13939)).
Non-expert readers rated AI poems above those of canonical poets and could not tell them apart ([Porter and Édouard Machery, 2024](https://doi.org/10.1038/s41598-024-76900-1)).
A meta-analysis finds no significant difference in creative performance between generative AI and people, and a large loss of diversity of ideas when people work with AI ([Holzner et al., 2025](https://arxiv.org/abs/2505.17241)).
On divergent thinking, models beat the average person ([Hubert et al., 2024](https://doi.org/10.1038/s41598-024-53303-w)) but not the best ([Koivisto and Grassini, 2023](https://doi.org/10.1038/s41598-023-40858-3)).
Research ideas from language models were rated more novel than experts’ ([Si et al., 2024](https://arxiv.org/abs/2409.04109)); once carried out, they lost that edge and scored no higher than the experts’ ideas ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).

The typical is a limit on range, not on quality, and it is partly a design choice.

Algorithmic monoculture makes errors correlated ([Kleinberg and Raghavan, 2021](https://arxiv.org/abs/2101.05853); [Goel et al., 2026](https://arxiv.org/abs/2612.11677)), though the welfare costs are debated ([Hedden and Raghavan, 2026](https://arxiv.org/abs/2604.06047)).
Economic change runs on variation and selection among firms’ routines ([Nelson and Winter, 1982](https://openlibrary.org/isbn/9780674272286)), and in March’s model fast mutual learning destroys the diversity on which long-run learning depends ([March, 1991](https://doi.org/10.1287/orsc.2.1.71)).
Different language models give strikingly similar answers to open questions ([Jiang et al., 2025](https://arxiv.org/abs/2510.22954); [Wenger and Kenett, 2026](https://doi.org/10.1093/pnasnexus/pgag042)), though a re-evaluation questions how strong that evidence is ([Schaeffer et al., 2026](https://arxiv.org/abs/2609.33936)), and asking models for a distribution of answers recovers much diversity ([Zhang et al., 2025a](https://arxiv.org/abs/2510.01171)).
AI assistance reduces the diversity of ideas and writing ([Doshi and Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290); [Agarwal et al., 2024](https://arxiv.org/abs/2409.11360)), and preference optimisation pushes models’ forecasts together ([Begin et al., 2026](https://arxiv.org/abs/2606.26583)).
Management fashion spread practices across firms long before AI ([Abrahamson, 1991](https://doi.org/10.2307/258919)).

That correlated losses defeat private insurance, and that the state then becomes the insurer of last resort, is established for cyber risk ([Biener et al., 2014](https://doi.org/10.1057/gpp.2014.19); [U.S. Government Accountability Office, 2022](https://www.gao.gov/products/gao-22-104256)) and for banking crises ([Laeven and Valencia, 2026](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf)).

<details><summary>References (27)</summary>

- Ari Holtzman et al. The Curious Case of Neural Text Degeneration. arXiv:1904.09751, 2019. URL https://arxiv.org/abs/1904.09751. https://arxiv.org/abs/1904.09751
- Robert Kirk et al. Understanding the Effects of RLHF on LLM Generalisation and Diversity. arXiv:2310.06452, 2023. URL https://arxiv.org/abs/2310.06452. https://arxiv.org/abs/2310.06452
- Yiming Zhang et al. NoveltyBench: Evaluating Language Models for Humanlike Diversity. arXiv:2504.05228, 2025b. URL https://arxiv.org/abs/2504.05228. https://arxiv.org/abs/2504.05228
- Jiayi Zhang et al. Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity. arXiv:2510.01171, 2025a. URL https://arxiv.org/abs/2510.01171. https://arxiv.org/abs/2510.01171
- Tuhin Chakrabarty et al. Art or Artifice? Large Language Models and the False Promise of Creativity. arXiv:2309.14556, 2023. URL https://arxiv.org/abs/2309.14556. https://arxiv.org/abs/2309.14556
- Tuhin Chakrabarty, Jane C. Ginsburg, and Paramveer Dhillon. Readers Prefer Outputs of AI Trained on Copyrighted Books over Expert Human Writers. arXiv:2510.13939, 2025. URL https://arxiv.org/abs/2510.13939. https://arxiv.org/abs/2510.13939
- Brian C. Porter and Édouard Machery. AI-generated poetry is indistinguishable from human-written poetry and is rated more favorably. Scientific Reports, 2024. doi:10.1038/s41598-024-76900-1. https://doi.org/10.1038/s41598-024-76900-1
- Niklas Holzner, Sebastian Maier, and Stefan Feuerriegel. Generative AI and Creativity: A Systematic Literature Review and Meta-Analysis. arXiv:2505.17241, 2025. URL https://arxiv.org/abs/2505.17241. https://arxiv.org/abs/2505.17241
- Kent F. Hubert, Kim N. Awa, and Darya L. Zabelina. The current state of artificial intelligence generative language models is more creative than humans on divergent thinking tasks. Scientific Reports, 2024. doi:10.1038/s41598-024-53303-w. https://doi.org/10.1038/s41598-024-53303-w
- Mika Koivisto and Simone Grassini. Best humans still outperform artificial intelligence in a creative divergent thinking task. Scientific Reports, 2023. doi:10.1038/s41598-023-40858-3. https://doi.org/10.1038/s41598-023-40858-3
- Chenglei Si, Diyi Yang, and Tatsunori Hashimoto. Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers. arXiv:2409.04109, 2024. URL https://arxiv.org/abs/2409.04109. https://arxiv.org/abs/2409.04109
- Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas. arXiv:2506.20803, 2025. URL https://arxiv.org/abs/2506.20803. https://arxiv.org/abs/2506.20803
- Jon Kleinberg and Manish Raghavan. Algorithmic Monoculture and Social Welfare. arXiv:2101.05853, 2021. URL https://arxiv.org/abs/2101.05853. https://arxiv.org/abs/2101.05853
- Surbhi Goel et al. The AI Efficient Market Hypothesis: Ensemble Arbitrage and Model Monoculture. arXiv:2612.11677, 2026. URL https://arxiv.org/abs/2612.11677. https://arxiv.org/abs/2612.11677
- Brian Hedden and Manish Raghavan. Algorithmic Monoculture and its Critics. arXiv:2604.06047, 2026. URL https://arxiv.org/abs/2604.06047. https://arxiv.org/abs/2604.06047
- Richard R. Nelson and Sidney G. Winter. An Evolutionary Theory of Economic Change. Harvard University Press, 1982. URL https://openlibrary.org/isbn/9780674272286. https://openlibrary.org/isbn/9780674272286
- James G. March. Exploration and Exploitation in Organizational Learning. Organization Science, 1991. doi:10.1287/orsc.2.1.71. https://doi.org/10.1287/orsc.2.1.71
- Liwei Jiang et al. Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond). arXiv:2510.22954, 2025. URL https://arxiv.org/abs/2510.22954. https://arxiv.org/abs/2510.22954
- Emily Wenger and Yoed Nissan Kenett. Large language models are homogeneously creative. PNAS Nexus, 2026. doi:10.1093/pnasnexus/pgag042. https://doi.org/10.1093/pnasnexus/pgag042
- Rylan Schaeffer et al. How Strong Is the Evidence for the Artificial Hivemind? Reevaluating Evidence for the Open-Ended Homogeneity of Language Models. arXiv:2609.33936, 2026. URL https://arxiv.org/abs/2609.33936. https://arxiv.org/abs/2609.33936
- Anil Rajnikant Doshi and Oliver P. Hauser. Generative AI enhances individual creativity but reduces the collective diversity of novel content. Science Advances, 2024. doi:10.1126/sciadv.adn5290. https://doi.org/10.1126/sciadv.adn5290
- Dhruv Agarwal, Mor Naaman, and Aditya Vashistha. AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances. arXiv:2409.11360, 2024. URL https://arxiv.org/abs/2409.11360. https://arxiv.org/abs/2409.11360
- James Begin et al. Preference Optimization Drives Monoculture in LLM Prediction Markets. arXiv:2606.26583, 2026. URL https://arxiv.org/abs/2606.26583. https://arxiv.org/abs/2606.26583
- Eric Abrahamson. Managerial Fads and Fashions: The Diffusion and Rejection of Innovations. Academy of Management Review, 1991. doi:10.2307/258919. https://doi.org/10.2307/258919
- Christian Gottlob Biener, Martin Eling, and Jan Hendrik Wirfs. Insurability of Cyber Risk: An Empirical Analysis. The Geneva Papers on Risk and Insurance - Issues and Practice, 2014. doi:10.1057/gpp.2014.19. https://doi.org/10.1057/gpp.2014.19
- U.S. Government Accountability Office. Cyber Insurance: Action Needed to Assess Potential Federal Response to Catastrophic Attacks. GAO-22-104256, 2022. URL https://www.gao.gov/products/gao-22-104256. https://www.gao.gov/products/gao-22-104256
- Luc Laeven and Fabián Valencia. Systemic Banking Crises Database: 1970-2025. IMF Working Paper WP/26/94, 2026. URL https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf. https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf

</details>

---

[← 15. Human work is AI's raw material](15-human-work-is-ai-s-raw.md) · [Contents](../README.md#contents) · [17. Dependence on a few providers needs a fallback →](17-dependence-on-a-few-providers-needs.md)
