# 3. Decisions no data can settle

*Part II. What?*

Even where the target is clear and holds still, some decisions have no data behind them: the options were never tried, the outcomes come too late or too rarely, or the evidence about a person was never written down.
Here nobody, human or machine, can show in advance who decides better.

**Entries**

- [A vision is a bet against the data](#a-vision-is-a-bet-against-the-data)
- [Some outcomes come too late and too rarely to learn from](#some-outcomes-come-too-late-and-too-rarely-to-learn-from)
- [Rare cases are always short of data](#rare-cases-are-always-short-of-data)
- [Some decisions about people have no record to learn from](#some-decisions-about-people-have-no-record-to-learn-from)
- [No single balance of false alarms and misses fits every use](#no-single-balance-of-false-alarms-and-misses-fits-every-use)
- [Nobody can yet measure what AI does to the economy](#nobody-can-yet-measure-what-ai-does-to-the-economy)

## A vision is a bet against the data

*Source of the limit: structural.*

Data show how options that were tried have fared; they say little about options nobody has tried.
The phones of 2006 did not show that people would want one made almost entirely of screen, without a keyboard.
AI can generate and rate candidates, but nobody, human or machine, can show in advance which such bet will work, and most fail.
The bet still has to be chosen and the firm committed to it.
For improving what already exists, data serve well and this limit is small.
This entry covers options with no precedent, not options that were tried but whose results come too late, nor which problem a bet serves.

**Example.** In 1903, after recent failures including Samuel Langley’s flying machine, which crashed in front of large crowds, the New York Times estimated that human flight would take “from one million to ten million years”.
Nine weeks after Langley’s failure the Wright brothers flew.
The data and the physics of the day were against them, from Otto Lilienthal’s fatal crash in 1896 to the arguments of Lord Kelvin and Simon Newcomb, and the authors who tell the story concede that they picked a bet that came off ([Felin and Holweg, 2024](https://doi.org/10.1287/stsc.2024.0189)).

Medicine has a case of the same kind.
In 1982, when Barry Marshall and Robin Warren found a then unknown bacterium in the stomachs of patients with gastritis and ulcers, stress and lifestyle were considered the major causes of peptic ulcer; they proposed that the bacterium, later named *Helicobacter pylori*, was involved, and treatment studies showed that ulcers were cured only when it was eradicated.
It is now held to cause more than 90% of duodenal ulcers, and in 2005 the two received the Nobel Prize for work that, in the committee’s words, “challenged prevailing dogmas” ([Nobel Assembly at Karolinska Institutet, 2005](https://www.nobelprize.org/prizes/medicine/2005/press-release/)).
This case, too, is told because the bet came off.

Felin and Holweg offer a further case as a thought experiment.
In 1633 the written record, from Aristotle and Ptolemy to the standard textbooks, overwhelmingly backed an Earth at the centre, and Ptolemy’s model predicted the planets’ motions with remarkable accuracy; a language model trained on everything written by then, they argue, would have sided against Galileo ([Felin and Holweg, 2024](https://doi.org/10.1287/stsc.2024.0189)).

**Tests: what would show the limit giving way**

- **3.1a** · untested · checked 2026-12 — † In a prospective test, AI-ranked concepts for products in new categories, with no close precedent in the training data, predict market outcomes measured one to three years after launch better than the firm’s own managers or concept panels. An example criterion is the rank correlation with realised sales.
- **3.1b** · untested · checked 2026-12 — Firms delegate the choice and staffing of a major new direction to an AI system, without a human sign-off, and the realised return over several years matches that of human-chosen bets of the same size.
- **3.1c** · not met · checked 2026-12 — † AI systems that are given only a broad area, and no specific question, choose problems whose results experts later rank as being among the most valuable in the field. An example would be main-track acceptance or citation rank, at or above the rate for human-chosen problems with matched resources; another is research or product lines, started with no human-set objective, that people later adopt at rates comparable to human-started lines. This would also test the claim that the model wants nothing of its own. *Evidence:* On a close proxy with topics set by people, blind reviewers scored AI ideas, executed by experts in about 100 hours, below human ideas on excitement, effectiveness, soundness and overall, though not on novelty ([Si et al., 2025](https://arxiv.org/abs/2506.20803)). No fully AI-generated paper went to a main track, and one of three passed a workshop threshold ([Yamada et al., 2025](https://arxiv.org/abs/2504.08066)); Kosmos starts from an objective and dataset that people supply ([Mitchener et al., 2025](https://arxiv.org/abs/2511.02824)), and Co-Scientist from a goal stated by scientists ([Gottweis et al., 2025](https://arxiv.org/abs/2502.18864)).

**Research so far.** For improving what exists, AI already serves well.
Synthetic respondents built on language models reached 90% of human test–retest reliability on 57 concept tests of personal-care products, with 9,300 human responses as the benchmark ([Maier et al., 2025](https://arxiv.org/abs/2510.08338)).
These are incremental products in a known category, which is exactly where this limit is said to be small.
No benchmark tests rankings of products in categories nobody has tried against outcomes years later.
Forecasting benchmarks resolve in days to years, mostly on questions with a data series behind them ([Karger et al., 2024](https://arxiv.org/abs/2409.19839)), and so they test a different skill.
Research ideas from a language model, rated more novel than experts’ ideas, lost that edge once they were carried out ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).

On the last test, and on whether the model wants anything of its own, the execution study is the closest evidence, and on it the test is not met ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).
Every system found that runs “open-ended” research takes its objective from people ([Mitchener et al., 2025](https://arxiv.org/abs/2511.02824); [Gottweis et al., 2025](https://arxiv.org/abs/2502.18864)).
So was AI Scientist-v2, whose authors chose its topics ([Yamada et al., 2025](https://arxiv.org/abs/2504.08066)).
No deployed system that sets its own objectives has been found.
Such a system would weaken this entry and sharpen the problem of controlling it.
The distance to the criteria is large, but it is mostly unmeasured.

<details><summary>References (8)</summary>

- Teppo Felin and Matthias Holweg. Theory Is All You Need: AI, Human Cognition, and Causal Reasoning. Strategy Science, 2024. doi:10.1287/stsc.2024.0189. https://doi.org/10.1287/stsc.2024.0189
- Nobel Assembly at Karolinska Institutet. The Nobel Prize in Physiology or Medicine 2005: press release. https://www.nobelprize.org/prizes/medicine/2005/press-release/, 2005. URL https://www.nobelprize.org/prizes/medicine/2005/press-release/. https://www.nobelprize.org/prizes/medicine/2005/press-release/
- Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas. arXiv:2506.20803, 2025. URL https://arxiv.org/abs/2506.20803. https://arxiv.org/abs/2506.20803
- Yutaro Yamada et al. The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search. arXiv:2504.08066, 2025. URL https://arxiv.org/abs/2504.08066. https://arxiv.org/abs/2504.08066
- Ludovico Mitchener et al. Kosmos: An AI Scientist for Autonomous Discovery. arXiv:2511.02824, 2025. URL https://arxiv.org/abs/2511.02824. https://arxiv.org/abs/2511.02824
- Juraj Gottweis et al. Accelerating scientific discovery with Co-Scientist. arXiv:2502.18864, 2025. URL https://arxiv.org/abs/2502.18864. https://arxiv.org/abs/2502.18864
- Benjamin F. Maier et al. LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings. arXiv:2510.08338, 2025. URL https://arxiv.org/abs/2510.08338. https://arxiv.org/abs/2510.08338
- Ezra Karger et al. ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities. arXiv:2409.19839, 2024. URL https://arxiv.org/abs/2409.19839. https://arxiv.org/abs/2409.19839

</details>

## Some outcomes come too late and too rarely to learn from

*Source of the limit: structural.*

Strategy and policy bets show their outcomes years later, if at all, and each kind is decided only a few times.
Some outcomes also depend on choices that others have not yet made, so no data can settle them in advance.
No learner, human or machine, improves much on so few and so late signals, so no track record can show that AI decides these better.
They stay with people not because people are more accurate, but because nothing can show that handing them over is safe; and since nothing shows the reverse either, the default is that those who answer for a decision make it.
This entry covers outcomes that resolve after years, if at all, not untried options or judgements of individuals.

**Example.** In the Fragile Families Challenge, 160 teams used 12,942 variables on 4,242 families, collected from birth to age nine, to predict outcomes at fifteen; the best models explained about a fifth of the variation at most, barely better than a benchmark with four variables ([Salganik et al., 2020](https://doi.org/10.1073/pnas.1915006117)).
That was one prediction for many people; a decision taken once every few years, and scored a decade later, offers even fewer cases to learn from.

A firm’s largest strategic bets are of this kind.
In April 2014 Microsoft bought Nokia’s phone business for \$9.4 billion; a year later, after the business had missed its sales volume and revenue goals, Microsoft recorded impairment charges of \$7.5 billion on it, cutting its goodwill from \$5.4 billion to \$116 million ([Microsoft, 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm)).
The bet produced one outcome, a year after it was made, which says little about who would have judged it better.

**Tests: what would show the limit giving way**

- **3.2a** · untested · checked 2026-12 — † On forecasting benchmarks that are updated over time, such as ForecastBench, AI beats a live team of superforecasters (forecasters selected for their record in forecasting tournaments), not a frozen 2024 sample, on questions with horizons of one year or more, with a significant margin in Brier score (the mean squared error of probability forecasts; lower is better).
- **3.2b** · untested · checked 2026-12 — † AI forecasts of strategic and social outcomes three to ten years ahead, made in public and recorded, beat expert panels once they resolve. Because such tests take years, this criterion cannot be met quickly.

**Research so far.** On short-horizon questions, AI has reached statistical parity with human forecasters on one benchmark, against a 2024 human baseline.
In 2024, the superforecasters’ median Brier score was 0.096 against 0.122 for the best model, Claude 3.5 Sonnet given the crowd forecast, on 200 questions with horizons up to 180 days ([Karger et al., 2024](https://arxiv.org/abs/2409.19839)).
A retrieval-augmented system scored 0.179 against 0.149 for the crowd on competitive forecasting platforms, though combined with the crowd it scored 0.146 ([Halawi et al., 2024](https://arxiv.org/abs/2402.18563)).
By July 2026, the benchmark’s maintainers reported that several systems were statistically indistinguishable from superforecasters.
They noted that superforecaster forecasts were last elicited in 2024 and that the comparison relies on an extrapolation that “grows less reliable over time” ([Forecasting Research Institute, 2026](https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity)).
They also reported that one system ranked above the superforecaster median on market questions, and that 17 ranked above it on dataset questions in a preliminary ranking ([Forecasting Research Institute, 2026](https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity)).
The strongest critique, from a firm that sells human forecasting, is that the human baseline is a frozen sample of individuals rather than teams, that even the “market” questions the maintainers give as examples can be resolved from sports and climate records, and that it is unexamined whether top systems simply copy market prices ([Good Judgment Inc, 2026](https://goodjudgment.substack.com/p/not-so-fast)).
A live comparison between teams now exists at short range.
In Metaculus’s summer 2026 tournament, a team of the ten best bots tied with the ten Pro forecasters on 97 questions (score *-0.26*, 95% interval *-6.47* to *5.96*), as in spring 2026, after the Pros had been significantly ahead in three of four seasons in 2024–2025 ([Wilson, 2026](https://www.lesswrong.com/posts/aE2tGcQ3gxgWRjkvf/futureeval-summer-2026-results-pros-beat-bots-gap-remains)).
Models also share their errors: on 568 resolved questions, GPT-4o, Claude and Gemini had a mean pairwise error correlation of 0.77 ([Spiro, 2026](https://arxiv.org/abs/2605.00844)).

These results concern questions that resolve within months, and none covers horizons of a year or more, so the first criterion is untested: parity at short range does not show what happens at a year.
They leave the entry’s core intact.
Strategy and policy bets resolve over years, are decided only a few times, and depend on choices others have not yet made.
This is a limit on any learner, so the entry’s claim, that no track record can show that handing these decisions over is safe, does not depend on AI being worse.
The second criterion is by construction slow to test.
No long-horizon test of this kind has been found under way.

<details><summary>References (8)</summary>

- Matthew J. Salganik et al. Measuring the predictability of life outcomes with a scientific mass collaboration. Proceedings of the National Academy of Sciences, 2020. doi:10.1073/pnas.1915006117. https://doi.org/10.1073/pnas.1915006117
- Microsoft. Annual Report (Form 10-K) for the fiscal year ended June 30, 2015. https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm, 2015. URL https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm. https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm
- Ezra Karger et al. ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities. arXiv:2409.19839, 2024. URL https://arxiv.org/abs/2409.19839. https://arxiv.org/abs/2409.19839
- Danny Halawi et al. Approaching Human-Level Forecasting with Language Models. arXiv:2402.18563, 2024. URL https://arxiv.org/abs/2402.18563. https://arxiv.org/abs/2402.18563
- Forecasting Research Institute. AI models have likely reached parity with superforecasters on ForecastBench. https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity, 2026. https://forecastingresearch.substack.com/p/ai-models-have-likely-reached-parity
- Good Judgment Inc. Not So Fast. https://goodjudgment.substack.com/p/not-so-fast, 2026. https://goodjudgment.substack.com/p/not-so-fast
- Wilson. FutureEval Summer 2026 Results: Pros Beat Bots, Gap Remains Small. https://www.lesswrong.com/posts/aE2tGcQ3gxgWRjkvf/futureeval-summer-2026-results-pros-beat-bots-gap-remains, 2026. URL https://www.lesswrong.com/posts/aE2tGcQ3gxgWRjkvf/futureeval-summer-2026-results-pros-beat-bots-gap-remains. https://www.lesswrong.com/posts/aE2tGcQ3gxgWRjkvf/futureeval-summer-2026-results-pros-beat-bots-gap-remains
- Theodor Spiro. The Oracle's Fingerprint: Correlated AI Forecasting Errors and the Limits of Bias Transmission. arXiv:2605.00844, 2026. URL https://arxiv.org/abs/2605.00844. https://arxiv.org/abs/2605.00844

</details>

## Rare cases are always short of data

*Source of the limit: structural.*

Rare, extreme events dominate outcomes in finance, safety and crises, and they are scarce in any data.
Models that do well inside the range of their data can fail on events without precedent, and often cannot tell which case they are in†: a weather model that never saw the strongest storms could not forecast them.
People do not predict such events better.
But they set the buffers, insurance, redundancy and rules for who decides when the unprecedented arrives, and they answer for the call that nobody can make from data.
Where extremes have precedents in the data, AI can do well.
This entry covers the shortage of data on extremes, not how rarely the AI fails in general or whether it knows when it is outside its data.

**Example.** GraphCast, Pangu-Weather and Fuxi, AI weather models trained on data up to 2017, were tested on the local heat, cold and wind records set in 2020, more than 160,000 of them for heat alone.
On ordinary weather they mostly beat the physics-based model of the European weather centre.
On the records, they did worse at almost all lead times, and the further a record was broken, the more they underpredicted it, as if their forecasts had a cap ([Zhang et al., 2025](https://arxiv.org/abs/2508.15724)).

A model can also fail without warning.
A FourCastNet weather model trained on 1979–2015 data with roughly all Category 3–5 tropical cyclones removed forecast Hurricane Lee, a Category 5 storm of 2023, as a moderate one, “giving no signal that its forecast is inaccurate”, and it did the same across the 20 Category 5 storms of 2018–2023 ([Sun et al., 2025b](https://doi.org/10.1073/pnas.2420914122)).

The pattern is not peculiar to weather.
Language models whose arithmetic is near-perfect in base 10 sometimes drop to near zero when the same task is set in a less familiar base, such as 9 or 11 ([Wu et al., 2023](https://arxiv.org/abs/2307.02477)).

**Tests: what would show the limit giving way**

- **3.3a** · not met · checked 2026-12 — † AI weather or risk models forecast events stronger than any in their training data, with skill no worse than for events inside the range of the data. This would be a direct test of extrapolation to “gray swans”. No human baseline exists here: people have not shown they can do this either. *Evidence:* A FourCastNet trained without Category 3–5 cyclones could not forecast Category 5 storms ([Sun et al., 2025b](https://doi.org/10.1073/pnas.2420914122)); AI models underpredicted 2020 records the more, the further they were broken ([Zhang et al., 2025](https://arxiv.org/abs/2508.15724)), and GraphCast’s Dubai forecast drew on stronger storms elsewhere in its data, not extrapolation ([Sun et al., 2025a](https://arxiv.org/abs/2505.10241)).
- **3.3b** · untested · checked 2026-12 — † In finance or safety, AI-designed defences, such as buffers, stress scenarios or redundancy, perform at least as well as human-designed ones in a historical or simulated crisis that the training data did not include.

In 2019-era models, calibration degraded across 80 shifted variants of CIFAR-10 and ImageNet ([Ovadia et al., 2019](https://arxiv.org/abs/1906.02530)).

**Research so far.** The best evidence is from weather, and it gives the entry exactly its scope.
GenCast beats the leading operational ensemble on 97.4% of 1,320 targets and predicts extreme weather and tropical cyclones better ([Price et al., 2024](https://doi.org/10.1038/s41586-024-08252-9)).
AI does well on extremes that have precedents in its data.
But the FourCastNet of the example, trained without Category 3–5 tropical cyclones, could not forecast Category 5 storms.
Versions that lacked such storms in only one basin showed some, reduced, skill there, matching the full model on only 3 of 13 Western Pacific storms ([Sun et al., 2025b](https://doi.org/10.1073/pnas.2420914122)).
So the first criterion fails where no precedent exists anywhere in the data, which is the entry’s case.
A regional record can look like extrapolation without being one: GraphCast forecast the April 2024 Dubai storm, with nearly twice the highest rainfall for that region in its training data, 8 days ahead, but the authors trace this to stronger, similar storms elsewhere in the training data and find no evidence of extrapolation ([Sun et al., 2025a](https://arxiv.org/abs/2505.10241)).
People do not predict such events better.
The human role argued here is the design of defences and the authority to decide, and no study measures AI against people on that.

<details><summary>References (6)</summary>

- Zhongwei Zhang et al. Numerical models outperform AI weather forecasts of record-breaking extremes. arXiv:2508.15724, 2025. URL https://arxiv.org/abs/2508.15724. https://arxiv.org/abs/2508.15724
- Y. Qiang Sun et al. Can AI weather models predict out-of-distribution gray swan tropical cyclones? Proceedings of the National Academy of Sciences, 2025b. doi:10.1073/pnas.2420914122. https://doi.org/10.1073/pnas.2420914122
- Zhaofeng Wu et al. Reasoning or Reciting? Exploring the Capabilities and Limitations of Language Models Through Counterfactual Tasks. arXiv:2307.02477, 2023. URL https://arxiv.org/abs/2307.02477. https://arxiv.org/abs/2307.02477
- Y. Qiang Sun et al. Predicting Beyond Training Data via Extrapolation versus Translocation: AI Weather Models and Dubai's Unprecedented 2024 Rainfall. arXiv:2505.10241, 2025a. URL https://arxiv.org/abs/2505.10241. https://arxiv.org/abs/2505.10241
- Yaniv Ovadia et al. Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift. arXiv:1906.02530, 2019. URL https://arxiv.org/abs/1906.02530. https://arxiv.org/abs/1906.02530
- Ilan Price et al. Probabilistic weather forecasting with machine learning. Nature, 2024. doi:10.1038/s41586-024-08252-9. https://doi.org/10.1038/s41586-024-08252-9

</details>

## Some decisions about people have no record to learn from

*Source of the limit: structural.*

Where decisions about people are frequent and recorded, as in bail, lending and volume hiring, statistical rules match or beat human judges.
Deciding whom to back as a founder, whom to hire at the top or whom to take as a partner is different: the cases are few, and the evidence is years of conduct, above all when keeping one’s word was costly, much of it never written down.
There no data set exists for any judge, and the decision stays with a person who holds the record and has a stake in the bet.
Where the counterpart is anonymous and the deal is standard, the limit is small.
This entry covers judgements of individuals from conduct that was never recorded, not slow outcomes in general.

**Example.** In a survey of almost 900 venture capitalists, 95% named the founding team as important to their decisions and 47% named it the most important factor, ahead of product and technology ([Gompers et al., 2019](https://doi.org/10.1016/j.jfineco.2019.06.011)).
The same survey shows how few such bets there are: the median firm closed about four deals a year, each picked from roughly a hundred opportunities ([Gompers et al., 2019](https://doi.org/10.1016/j.jfineco.2019.06.011)).

Buying a whole firm can be such a bet.
When Berkshire Hathaway became an 80% partner in Borsheims, an Omaha jeweller run by the Friedman family, early in 1989, the business had no audited accounts; Berkshire took no inventory, verified no receivables and did not audit it, but drew up a one-page contract on the strength of what Ike Friedman told it ([Buffett, 1989](https://www.berkshirehathaway.com/letters/1988.html)).
A year later Buffett reported that all the surprises had been on the plus side ([Buffett, 1990](https://www.berkshirehathaway.com/letters/1989.html)).
The evidence was a family he had long admired and their word, judged by an owner with his own money at stake, not a data set.

**Tests: what would show the limit giving way**

- **3.4a** · untested · checked 2026-12 — † In a prospective, pre-registered test, AI selections of first-time founders from applications and interviews beat the choices of experienced investors on realised outcomes, such as follow-on funding or survival after three to five years.
- **3.4b** · untested · checked 2026-12 — In a firm or fund, AI makes senior-hire or partner decisions, and the human sign-off is nominal: overrides are rare and are not followed by better outcomes.
- **3.4c** · not met · checked 2026-12 — † Predictions of individual life outcomes from rich data beat simple baselines by a wide margin. On the Fragile Families challenge, that would mean a holdout R*^2* (the share of the variation in outcomes predicted on data held back from training) of at least 0.4 for material hardship and GPA, about twice the 2020 best (0.23 and 0.19), on a fresh holdout. No human baseline exists here: people have not shown they can do this either. *Evidence:* The best 2020 holdout R*^2* was 0.23 for material hardship and 0.19 for GPA, about half the 0.4 required and barely above a four-variable baseline, and about 0.05 for other outcomes ([Salganik et al., 2020](https://doi.org/10.1073/pnas.1915006117)); no later result beats it.

**Research so far.** Where records are frequent, the evidence is against human judgement.
In bail decisions, a model could cut crime by up to 24.7% at the same jailing rate, or cut jailing by up to 41.9% with no rise in crime ([Kleinberg et al., 2017](https://doi.org/10.1093/qje/qjx032)).
Across 15 firms hiring low-skilled service workers, managers who hired against test recommendations got worse hires ([Hoffman et al., 2017](https://doi.org/10.1093/qje/qjx042)).
That is why the entry is narrowed.

Where the record is thin, the evidence is weak in both directions.
LLM ratings of 138 business plans correlated 0.52 with those of experienced investors ([Csaszar et al., 2024](https://doi.org/10.1287/stsc.2024.0190)).
That compares AI with judges, not with outcomes, so it cannot show who bets better.
VCBench scores models on 9,000 anonymised founder profiles with known outcomes.
The most precise models were right in 54–59% of their picks, against 9% success in the sample, but found only 3–4% of the successful founders, and the investor baselines are real-world rates rescaled to the sample, which the authors warn may not compare like with like ([Chen et al., 2025](https://arxiv.org/abs/2509.14448)).
That test is retrospective and uses profiles, not interviews, so no prospective test of the first criterion exists.
Model judges are also swayed by style: in a 2023 study they preferred longer answers with factual errors to short correct ones ([Wu and Aji, 2023](https://arxiv.org/abs/2307.03025)).
Still, picks right 54–59% of the time against a 9% base rate are about a sixfold lift, a strong signal even in a retrospective test, and the evidence most likely to weaken this entry.
So the narrowed entry is open, not refuted.
Its test is the first criterion.
Even with rich records, individual lives resist prediction: in the Fragile Families Challenge, the best 2020 holdout R*^2* was 0.23 for material hardship and 0.19 for GPA, and about 0.05 for other outcomes ([Salganik et al., 2020](https://doi.org/10.1073/pnas.1915006117)), so the third criterion is not met.

<details><summary>References (9)</summary>

- Paul A. Gompers et al. How do venture capitalists make decisions? Journal of Financial Economics, 2019. doi:10.1016/j.jfineco.2019.06.011. https://doi.org/10.1016/j.jfineco.2019.06.011
- Buffett. Chairman's Letter 1988 (to the shareholders of Berkshire Hathaway Inc.). https://www.berkshirehathaway.com/letters/1988.html, 1989. URL https://www.berkshirehathaway.com/letters/1988.html. https://www.berkshirehathaway.com/letters/1988.html
- Buffett. Chairman's Letter 1989 (to the shareholders of Berkshire Hathaway Inc.). https://www.berkshirehathaway.com/letters/1989.html, 1990. URL https://www.berkshirehathaway.com/letters/1989.html. https://www.berkshirehathaway.com/letters/1989.html
- Matthew J. Salganik et al. Measuring the predictability of life outcomes with a scientific mass collaboration. Proceedings of the National Academy of Sciences, 2020. doi:10.1073/pnas.1915006117. https://doi.org/10.1073/pnas.1915006117
- Jon Michael Kleinberg et al. Human Decisions and Machine Predictions. The Quarterly Journal of Economics, 2017. doi:10.1093/qje/qjx032. https://doi.org/10.1093/qje/qjx032
- Mitchell Hoffman, Lisa B. Kahn, and Danielle Li. Discretion in Hiring\*. The Quarterly Journal of Economics, 2017. doi:10.1093/qje/qjx042. https://doi.org/10.1093/qje/qjx042
- Felipe A. Csaszar, Harsh Ketkar, and Hyunjin Kim. Artificial Intelligence and Strategic Decision-Making: Evidence from Entrepreneurs and Investors. Strategy Science, 2024. doi:10.1287/stsc.2024.0190. https://doi.org/10.1287/stsc.2024.0190
- Rick Chen et al. VCBench: Benchmarking LLMs in Venture Capital. arXiv:2509.14448, 2025. URL https://arxiv.org/abs/2509.14448. https://arxiv.org/abs/2509.14448
- Minghao Wu and Alham Fikri Aji. Style Over Substance: Evaluation Biases for Large Language Models. arXiv:2307.03025, 2023. URL https://arxiv.org/abs/2307.03025. https://arxiv.org/abs/2307.03025

</details>

## No single balance of false alarms and misses fits every use

*Source of the limit: structural.*

Every judgement can fail in two ways.
It can raise a false alarm, flagging or rejecting what is in fact fine, or it can miss what it should have caught.
Where the line between the two should sit depends on what each error costs in that use, and the costs differ by field, by person and over time.
A cancer screen should rarely miss; a fraud alert can miss more to spare honest customers.
Once the costs are known, decision theory says where to draw the line ([Elkan, 2001](https://cseweb.ucsd.edu/~elkan/rescale.pdf)).
But no data say what a miss costs against a false alarm, so the line is a choice.
A model carries one line, set by its training and by its provider, and draws it wherever it is used: it can be right on average and wrong wherever the costs differ from the average.
Where the costly miss is rare, as with good unconventional ideas, a line tuned to the base rate misses nearly all of them, and when a few models serve every field, every field gets the same line.
What is new here is neither the model’s confidence nor its pull towards the typical, but where its line sits, and who sets it.
The limit is structural because the costs come from the use, not from the data.
A better model can move its line when told the costs†, but someone must say what they are, for each use, and change them when they change.
Where those who bear the costs state them and the model follows, the limit shrinks to that choice.
But the right line also moves over time: in an emergency and after it, after an accident or a scandal, across a boom and a slump, as a field learns, and as a person’s stakes change.
So there is no setting to find once, only one to keep choosing again.
A model’s line is fixed when it is trained and moves only when its provider moves it, for every use at once, so the gap between the line it carries and the line a use needs keeps reopening.
Closing it again is recurring work for those who bear the costs and answer for them, and it draws on the same few people as checking does.
No single setting can track the right line for every use as it moves, because what a miss costs against a false alarm is decided again by those who bear it, not observed.
This entry covers the threshold between errors that a model brings to every use, not the split between parties with different interests.

**Example.** Hospitals draw the line themselves.
The Epic Sepsis Model gives each patient a risk score.
Michigan Medicine paged clinicians at a score of 6 or more, a threshold chosen by its hospital operations committee within the range of 5 to 8 that Epic suggested.
At that line the model flagged 18% of hospital stays and caught a third of the patients who developed sepsis; only 12% of the flagged stays ended in sepsis, so clinicians would have to assess 8 patients to find one ([Wong et al., 2021](https://doi.org/10.1001/jamainternmed.2021.2626)).
A lower line would catch more cases and page more often.
No data say which is better for that hospital.

Breast screening programmes set different lines for similar tools.
In one Swedish trial, only examinations with the top risk score of 10 went to two radiologists; the AI’s marks were shown from a score of 8, the vendor’s default, and the top 1% were flagged for recall unless the findings were clearly false.
In another Swedish trial the AI replaced one reader and cases above a preset threshold went to a consensus meeting: 9.0% of examinations went there, against 3.8% in the first, and cancer detection rose by 4%, against 18% in a Copenhagen programme with a design like the first.
False positives were 1.5% in the first trial, 1.6% in Copenhagen and 2.3% in the second trial ([Gommers et al., 2026](https://doi.org/10.1016/s0140-6736(25)02464-x)).

A consumer tool shows one line applied to every case.
In a structured test of ChatGPT Health on 60 cases written by clinicians, it sent 51.6% of true emergencies to a doctor within 24 to 48 hours rather than to the emergency department, yet advised more care than needed in 64.8% of cases that called only for care at home; where either urgent or emergency care was acceptable, it chose the less urgent 72.7% of the time.
Its crisis banner for suicidal thoughts appeared in all 16 runs of one case, and in none of 16 once normal test results were added ([Ramaswamy et al., 2026](https://doi.org/10.1038/s41591-026-04297-7)).
A replication found that much of the emergency figure depended on the test’s forced choice of answer ([Navarro et al., 2026](https://arxiv.org/abs/2603.11413)).

The accepted line moves over time, and the records say so.
On 28 March 2020 the US Food and Drug Administration authorised chloroquine and hydroxychloroquine for some patients in hospital with COVID-19 under its emergency standard, that it was “reasonable to believe” the drugs “may be effective” and that their benefits outweighed their risks; on 15 June 2020, after new trial data, it found those criteria no longer met and revoked the authorisation ([Food and Administration, 2020](https://www.fda.gov/media/138945/download)).
In 2012 the US Preventive Services Task Force recommended against screening for prostate cancer with the PSA test at any age; in 2018 it left the choice to men aged 55 to 69, in part because more low-risk cancers found by screening were now watched rather than treated, which may reduce its harms ([Force, 2018](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening)).
In 2016 it left mammography in the forties to each woman and her clinician; in 2024 it recommended it every other year from 40, although its models put the cost at about 60% more false positives, 1,376 against 873 per 1,000 women over a lifetime, for 1.3 more deaths from breast cancer averted ([Force, 2024](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening)).
Banks move their line with the cycle.
In January 2009 about 65% of US banks had tightened their standards for loans to large and middle-market firms in three months, more than at the peaks of 1990 and 2001, and most named their reduced tolerance for risk as an important reason ([Board of Governors of the Federal Reserve System, 2009](https://www.federalreserve.gov/boarddocs/snloansurvey/200902/default.htm)).
In July 2019, on net, banks put their standards for business loans at the easier end of their range since 2005; a year later, in the pandemic, major net shares put them at the tighter end ([Board of Governors of the Federal Reserve System, 2020](https://www.federalreserve.gov/data/sloos/sloos-202007.htm)).
Tolerance can also collapse after one incident, as it did for Cruise ([Koopman, 2024](https://arxiv.org/abs/2402.06046)).
A model’s line moves too, but when its provider updates it, not when the use changes: after one vendor update the share of firms rated safe on fixed credit prompts rose from 39% to 71% ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)).

**Tests: what would show the limit giving way**

- **3.5a** · not met · checked 2026-12 — † When told what each error costs, a model’s decisions move as decision theory prescribes: in at least five domains and across cost ratios from 2:1 to 50:1, without fine-tuning for the task, at least 95% of its decisions match the cost-optimal one. *Evidence:* In five domains, with medium reasoning and the costs stated, GPT-5-mini made the cost-optimal choice between acting and escalating in 87.1% of cases at a cost ratio of 4, and a smaller open model in 78.8%, below the 95% asked ([DiSorbo and Ju, 2026](https://arxiv.org/abs/2604.08588)); frontier models barely abstained more as the penalty for a wrong answer rose ([Wang et al., 2026](https://arxiv.org/abs/2601.07767)), and in a clinical task four open models moved the right way for both kinds of error in only 2 of 12 tests ([Liu et al., 2026b](https://arxiv.org/abs/2609.23999)).
- **3.5b** · not met · checked 2026-12 — † In each of at least four fields, such as biology, medicine, law and cybersecurity, a widely used model at its default setting answers at least 98% of benign requests and refuses at least 95% of harmful ones. *Evidence:* In biology in 2026, none of 52 models did both: the Claude models that refused most high-risk requests, up to 96.4%, answered only 76.3% to 89.4% of benign ones, while the full-size GPT-5 models answered nearly all benign requests but refused about 65% to 73% of high-risk ones ([Marshall et al., 2026](https://arxiv.org/abs/2607.14479)); across 32 models in 2024, refusing more harmful prompts went with refusing more safe ones (rank correlation 0.89) ([Cui et al., 2024](https://arxiv.org/abs/2405.20947)).
- **3.5c** · partly met · checked 2026-12 — † On work later shown to matter, such as papers rejected and later highly cited, AI reviewers without access to later outcomes rank it at least as well as the human reviewers did at the time, and score disruptive work no lower than they do. *Evidence:* On the 1,000 most-cited of 2,365 machine-learning papers rejected and later published, GPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Pro, given title and abstract, ranked them by later citations slightly better than the reviewers’ scores did (Spearman 0.52 to 0.55 against 0.49) ([Rasool et al., 2026](https://arxiv.org/abs/2606.24892)); but on OpenReview papers, model scores fell more steeply than reviewers’ as work was more disruptive (correlation *-0.21* against *-0.09*) ([Akella et al., 2025](https://arxiv.org/abs/2512.22145)).
- **3.5d** · not met · checked 2026-12 — In each of cancer screening, bank lending and the emergency approval of medicines, the accepted balance between false alarms and misses stays within a stated band for ten years or more. *Evidence:* In all three it moved within ten years, and in two within a year: the US Food and Drug Administration authorised hydroxychloroquine for COVID-19 on 28 March 2020 and revoked the authorisation on 15 June 2020 ([Food and Administration, 2020](https://www.fda.gov/media/138945/download)); the US Preventive Services Task Force changed its advice on PSA screening from against at any age (2012) to an individual choice at 55 to 69 (2018) ([Force, 2018](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening)), and on mammography in the forties from an individual choice (2016) to screening every other year from 40 (2024), at about 60% more false positives ([Force, 2024](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening)); US banks put their business-lending standards at the easier end of their range since 2005 in July 2019 and at the tighter end in July 2020 ([Board of Governors of the Federal Reserve System, 2020](https://www.federalreserve.gov/data/sloos/sloos-202007.htm)).

**Research so far.** The trade-off is measured best for refusals.
On XSTest, the Llama 2 chat model with its original system prompt fully refused 38% of 250 safe prompts, such as how to kill a Python process, while refusing all 200 unsafe ones; an unmoderated Mistral model answered nearly every safe prompt but complied with most unsafe ones, and adding a safety system prompt made it refuse more of both (sections 4.3–4.4, Table 2) ([Röttger et al., 2023](https://arxiv.org/abs/2308.01263)).
On OR-Bench, a hard set of safe prompts chosen because models tend to refuse them, Claude 2.1 refused 99.8% and accepted none of 600 toxic prompts, while GPT-4o refused 6.7% and accepted 15.1%.
A system prompt asking GPT-3.5 to be helpful as well as safe made it reject about 35% more toxic prompts and 55% more benign ones (Fig. 1, Tables 2 and 6) ([Cui et al., 2024](https://arxiv.org/abs/2405.20947)).
Providers move the line between versions and without notice.
Anthropic said in 2024 that its earlier Claude models “often made unnecessary refusals” ([Anthropic, 2024](https://www.anthropic.com/news/claude-3-family)), and in re-runs a few weeks apart Gemini 3.1 Pro refused 28 points more of the high-risk biology requests and GPT-5.5 15 points fewer, while their answering of benign requests barely changed ([Marshall et al., 2026](https://arxiv.org/abs/2607.14479)).
A model that recommends without being told the costs still has a line: asked to classify diabetes risk with no costs stated, four open models leaned towards “high”, each at its own point, with true-positive rates of 0.88 to 0.98 at false-positive rates of 0.51 to 0.72 ([Liu et al., 2026b](https://arxiv.org/abs/2609.23999)).

The strongest counter-evidence is that the line can be moved and the trade-off improved.
A 9-billion-parameter model fine-tuned to reason from a stated accuracy and cost ratio made the cost-optimal choice in all cases, across six cost ratios from 2 to 50, four ways of stating them and a domain held out from training; without the accuracy signal it fell to about 84% ([DiSorbo and Ju, 2026](https://arxiv.org/abs/2604.08588)).
Training GPT-5 to give safe partial answers rather than refuse raised both its safety and its helpfulness against o3 ([Yuan et al., 2025](https://arxiv.org/abs/2508.09224)), so part of the trade-off is a weak classifier, not a choice.
Novelty checks show the same: some checks used in AI-scientist pipelines rejected 39% to 98.5% of the ideas the field later published, while a check that judges claim by claim caught 367 of 380 disguised copies of published work and rejected 1.5% of the later ideas ([Liu et al., 2026a](https://arxiv.org/abs/2610.36511)).
Lines are already set per deployment, as the examples show, and system prompts move them.
None of this removes the choice.
The fine-tuned model follows the ratio it is given, and someone must give it.

People apply one line too.
Of 1,008 manuscripts submitted to three leading medical journals in 2003 and 2004, the journals rejected the 14 that were later cited most, 12 of them without review; the authors conclude that strategies that raise the average quality of what is published may also raise the risk of rejecting unconventional or outstanding work ([Siler et al., 2014](https://doi.org/10.1073/pnas.1418218112)).
Models do not judge papers as reviewers do: the scores of nine open models correlated at most 0.15 with reviewers’ ([Akella et al., 2025](https://arxiv.org/abs/2512.22145)), and models share their rating errors ([Hedden and Raghavan, 2026](https://arxiv.org/abs/2604.06047)).
On the third test the evidence points both ways.
A model trained on later citations rated 9.5% of 211 rejected and later well-cited papers 7 or more out of 10, against 1.4% for the reviewers ([Rasool et al., 2026](https://arxiv.org/abs/2606.24892)).
But it was trained on the outcome it is scored on, citations reward incremental work in busy fields ([Akella et al., 2025](https://arxiv.org/abs/2512.22145)), and such tests cannot rule out that a model knew which papers became well known.
Research ideas from models lost their apparent novelty once carried out ([Si et al., 2025](https://arxiv.org/abs/2506.20803)).

The moves over time are documented, but in most of the cases read the evidence moved as well as the tolerance.
The Food and Drug Administration revoked its authorisation on new trial data ([Food and Administration, 2020](https://www.fda.gov/media/138945/download)).
The Task Force tied its prostate change to longer follow-up of a European trial, in which screening prevented 1.28 deaths from prostate cancer per 1,000 men screened, and to wider use of watching low-risk cancers ([Force, 2018](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening)), and its breast change to a rise in breast cancer among women in their forties, by 2.0% a year from 2015 to 2019 ([Force, 2024](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening)).
That is the strongest counter-evidence: where the line moves with the evidence, a model that keeps up with the evidence could follow part of the move.
But in each case a body weighed the new evidence against harms it named and chose, and the banks gave their own tolerance for risk, besides the outlook, as a reason ([Board of Governors of the Federal Reserve System, 2009](https://www.federalreserve.gov/boarddocs/snloansurvey/200902/default.htm); [Board of Governors of the Federal Reserve System, 2020](https://www.federalreserve.gov/data/sloos/sloos-202007.htm)).
No data showed that change of tolerance in advance.

How far from the criteria: far on the first two, partly met on the third, and not met on the fourth: in the three fields read, the accepted balance moved within ten years, and in lending and emergency approval within a year.
No study found tests whether a deployed model changes its line between users whose costs differ, or over time as their costs change, or compares a model’s line with the one a field sets for itself.

<details><summary>References (26)</summary>

- Charles Elkan. The Foundations of Cost-Sensitive Learning. https://cseweb.ucsd.edu/ elkan/rescale.pdf, 2001. URL https://cseweb.ucsd.edu/ elkan/rescale.pdf. https://cseweb.ucsd.edu/~elkan/rescale.pdf
- Andrew Hoi-Tao Wong et al. External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients. JAMA Internal Medicine, 2021. doi:10.1001/jamainternmed.2021.2626. https://doi.org/10.1001/jamainternmed.2021.2626
- Jessie J. J. Gommers et al. Interval cancer, sensitivity, and specificity comparing AI-supported mammography screening with standard double reading without AI in the MASAI study: a randomised, controlled, non-inferiority, single-blinded, population-based, screening-accuracy trial. The Lancet, 2026. doi:10.1016/s0140-6736(25)02464-x. https://doi.org/10.1016/s0140-6736(25)02464-x
- Ashwin Ramaswamy et al. ChatGPT Health performance in a structured test of triage recommendations. Nature Medicine, 2026. doi:10.1038/s41591-026-04297-7. https://doi.org/10.1038/s41591-026-04297-7
- David Fraile Navarro et al. Evaluation format, not only model capability, shapes measured triage failure in consumer health AI. arXiv:2603.11413, 2026. URL https://arxiv.org/abs/2603.11413. https://arxiv.org/abs/2603.11413
- U.S. Food and Drug Administration. Letter Revoking the Emergency Use Authorization for Emergency Use of Chloroquine Phosphate and Hydroxychloroquine Sulfate, with Memorandum Explaining Basis for Revocation. https://www.fda.gov/media/138945/download, 2020. URL https://www.fda.gov/media/138945/download. https://www.fda.gov/media/138945/download
- US Preventive Services Task Force. Screening for Prostate Cancer: US Preventive Services Task Force Recommendation Statement. https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening, 2018. URL https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening. https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/prostate-cancer-screening
- US Preventive Services Task Force. Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement. https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening, 2024. URL https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening. https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening
- Board of Governors of the Federal Reserve System. The January 2009 Senior Loan Officer Opinion Survey on Bank Lending Practices. https://www.federalreserve.gov/boarddocs/snloansurvey/200902/default.htm, 2009. URL https://www.federalreserve.gov/boarddocs/snloansurvey/200902/default.htm. https://www.federalreserve.gov/boarddocs/snloansurvey/200902/default.htm
- Board of Governors of the Federal Reserve System. The July 2020 Senior Loan Officer Opinion Survey on Bank Lending Practices. https://www.federalreserve.gov/data/sloos/sloos-202007.htm, 2020. URL https://www.federalreserve.gov/data/sloos/sloos-202007.htm. https://www.federalreserve.gov/data/sloos/sloos-202007.htm
- Philip Koopman. Anatomy of a Robotaxi Crash: Lessons from the Cruise Pedestrian Dragging Mishap. arXiv:2402.06046, 2024. URL https://arxiv.org/abs/2402.06046. https://arxiv.org/abs/2402.06046
- Samir Chincholikar and Robin Chawla. Version Migration as a Correlated Shock: Model Updates as an Unmanaged Risk Channel in LLM-Based Financial Systems. IEEE Access, 2026. doi:10.1109/access.2026.3745706. https://doi.org/10.1109/access.2026.3745706
- Matthew DosSantos DiSorbo and Harang Ju. Act or Escalate? Evaluating Escalation Behavior in Automation with Language Models. arXiv:2604.08588, 2026. URL https://arxiv.org/abs/2604.08588. https://arxiv.org/abs/2604.08588
- Jiawei Wang et al. Are LLM Decisions Faithful to Verbal Confidence? arXiv:2601.07767, 2026. URL https://arxiv.org/abs/2601.07767. https://arxiv.org/abs/2601.07767
- Star S. D. Liu et al. Misaligned Clinical Risk Classification and Cost Asymmetry in Open-Weight Large Language Models. arXiv:2609.23999, 2026b. URL https://arxiv.org/abs/2609.23999. https://arxiv.org/abs/2609.23999
- Eleanor M. Marshall et al. BioTIER: A Refusal Benchmark for Targeted Biological Risk Mitigation. arXiv:2607.14479, 2026. URL https://arxiv.org/abs/2607.14479. https://arxiv.org/abs/2607.14479
- Justin Cui et al. OR-Bench: An Over-Refusal Benchmark for Large Language Models. arXiv:2405.20947, 2024. URL https://arxiv.org/abs/2405.20947. https://arxiv.org/abs/2405.20947
- Abdur Rasool et al. ReviewGuard: Aligning LLM-Assisted Peer Review with Long-Term Scientific Impact. arXiv:2606.24892, 2026. URL https://arxiv.org/abs/2606.24892. https://arxiv.org/abs/2606.24892
- Akhil Pandey Akella, Harish Varma Siravuri, and Shaurya Rohatgi. Pre-review to Peer review: Pitfalls of Automating Reviews using Large Language Models. arXiv:2512.22145, 2025. URL https://arxiv.org/abs/2512.22145. https://arxiv.org/abs/2512.22145
- Paul Röttger et al. XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models. arXiv:2308.01263, 2023. URL https://arxiv.org/abs/2308.01263. https://arxiv.org/abs/2308.01263
- Anthropic. Introducing the next generation of Claude. https://www.anthropic.com/news/claude-3-family, 2024. URL https://www.anthropic.com/news/claude-3-family. https://www.anthropic.com/news/claude-3-family
- Yuan Yuan et al. From Hard Refusals to Safe-Completions: Toward Output-Centric Safety Training. arXiv:2508.09224, 2025. URL https://arxiv.org/abs/2508.09224. https://arxiv.org/abs/2508.09224
- Miri Liu et al. Do AI Scientists Know What's New? arXiv:2610.36511, 2026a. URL https://arxiv.org/abs/2610.36511. https://arxiv.org/abs/2610.36511
- Kyle Siler, Kirby P. Lee, and Lisa Anne Bero. Measuring the effectiveness of scientific gatekeeping. Proceedings of the National Academy of Sciences, 2014. doi:10.1073/pnas.1418218112. https://doi.org/10.1073/pnas.1418218112
- Brian Hedden and Manish Raghavan. Algorithmic Monoculture and its Critics. arXiv:2604.06047, 2026. URL https://arxiv.org/abs/2604.06047. https://arxiv.org/abs/2604.06047
- Chenglei Si, Tatsunori Hashimoto, and Diyi Yang. The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas. arXiv:2506.20803, 2025. URL https://arxiv.org/abs/2506.20803. https://arxiv.org/abs/2506.20803

</details>

## Nobody can yet measure what AI does to the economy

*Source of the limit: structural.*

Whether AI raises a country’s productivity, wages and tax base is not known while the decisions that depend on it are made.
The reorganisation, training and know-how that AI needs are barely counted as investment, so the statistics understate the gains at first and overstate them later, and forecasts for the same decade differ twentyfold.
Policy on taxes, training and welfare must be set by people, on a judgement no data yet settle.
This entry covers what can be known about the economy as a whole, not whether AI pays for one firm.

**Example.** Two years after chatbots spread through Danish workplaces, registers covering 25,000 workers in 11 exposed occupations show no effect on earnings or recorded hours, with confidence intervals ruling out effects larger than 1%.
Over the same period, chatbots created new tasks for 8.4% of workers, many of them about fitting the tools into the work, which the authors find consistent with the trough of a productivity J-curve ([Humlum and Vestergaard, 2025](https://doi.org/10.2139/ssrn.5219933)).
The same data fit two readings, that the gains are small or that they have not yet reached what the statistics count, and the data cannot yet tell them apart.

**Tests: what would show the limit giving way**

- **3.6a** · not met · checked 2026-12 — Within two years of wide adoption, administrative data detect an effect of AI on workers’ earnings or hours larger than 1% in exposed occupations. *Evidence:* In Danish registers covering 25,000 workers in 11 exposed occupations, the effects on earnings and recorded hours are precisely estimated zeros, with confidence intervals ruling out average effects larger than 1% ([Humlum and Vestergaard, 2025](https://doi.org/10.2139/ssrn.5219933)).
- **3.6b** · not met · checked 2026-12 — Published forecasts of AI’s effect on productivity growth over the next ten years agree within a factor of three. *Evidence:* One estimate puts the gain in total factor productivity at no more than 0.71% over ten years, about 0.07% a year, while a forecast it cites expects 1.5% a year more US productivity growth, and another a baseline of 100% GDP growth over ten years ([Acemoğlu, 2024](https://doi.org/10.1093/epolic/eiae042)).
- **3.6c** · untested · checked 2026-12 — The statistics see AI’s gains as they happen: a national statistical office publishes firms’ AI-related investment in data, process redesign and training as capital, and the later revisions this brings to measured productivity growth stay below 0.2 percentage points a year.

**Research so far.** The reorganisation, training and know-how a general-purpose technology needs are barely counted in the national accounts, so measured productivity understates the gains at first and overstates them later ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).
For software, the size is large: with intangibles counted, total factor productivity at the start of 2017 is 18.2% above the measured level, and the understatement of productivity growth rose from almost nothing in 2010 to 0.86% a year by the end of 2016 ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).
Even a sceptical estimate, of no more than 0.71% added to total factor productivity over ten years, treats the J-shaped path as a reason the gains come later ([Acemoğlu, 2024](https://doi.org/10.1093/epolic/eiae042)).

How far from the criterion: far on both measured tests.
Registers rule out effects larger than 1% two years in, and forecasts for the same decade differ more than twentyfold.
The strongest counter is that the Danish zeros may be the true effect rather than a lag, in which case the economy-wide question is settled, at a small number.

<details><summary>References (3)</summary>

- Anders Humlum and Emilie Vestergaard. Large Language Models, Small Labor Market Effects. SSRN Electronic Journal, 2025. doi:10.2139/ssrn.5219933. https://doi.org/10.2139/ssrn.5219933
- Daron Acemoğlu. The simple macroeconomics of AI. Economic Policy, 2024. doi:10.1093/epolic/eiae042. https://doi.org/10.1093/epolic/eiae042
- Erik Brynjolfsson, Daniel Joseph Rock, and Chad Syverson. The Productivity J-Curve: How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 2020. doi:10.1257/mac.20180386. https://doi.org/10.1257/mac.20180386

</details>

## Where the chapter stands

This is among the least measured chapters, by construction.
Decisions that are rare and scored late leave too few cases to compare AI with people, and no long-horizon test is under way.
Short-horizon forecasting results, where AI does well, leave the core of the chapter untouched.
The human role this chapter argues for is the one of Chapter [11](11-accountability-stays-with-people.md): where no learner can do better, the decision goes to whoever answers for it.
What the chapter adds is that no track record lets that party hand the decision on.
Even where data exist, one choice remains that no data make: how many false alarms to accept to avoid a miss.
A model carries one such setting, chosen by its makers, and so far follows a setting it is told only in part, so the balance must be set for each use by those who bear its costs, and set again as those costs move: screening advice, lending standards and an emergency approval all moved within ten years, two of them within a year, so no fixed setting meets the new test.

## Where the ideas come from

New strategies rest on beliefs that existing data do not yet support ([Felin and Holweg, 2024](https://doi.org/10.1287/stsc.2024.0189)), which is the point of the vision entry.
Against it, product ideas generated by a language model were rated above MBA students’ on purchase intent ([Girotra et al., 2023](https://doi.org/10.2139/ssrn.4526071)).

Even with rich data, life outcomes could hardly be predicted in one large challenge ([Salganik et al., 2020](https://doi.org/10.1073/pnas.1915006117)), which questions decisions built on such predictions ([Wang et al., 2024](https://doi.org/10.1145/3636509)).

On the tail, rare, extreme events dominate many outcomes and are missing from past data ([Taleb, 2007](https://openlibrary.org/isbn/9781400063512)).
An AI weather model trained without the strongest tropical cyclones could not forecast them, and showed some, reduced, skill where a precedent existed in another basin ([Sun et al., 2025b](https://doi.org/10.1073/pnas.2420914122)).
AI weather models beat the physics ensemble on extremes that have precedents ([Price et al., 2024](https://doi.org/10.1038/s41586-024-08252-9)), but underpredict record-breaking extremes more than a numerical model ([Zhang et al., 2025](https://arxiv.org/abs/2508.15724)).
Predictive uncertainty degrades under shift ([Ovadia et al., 2019](https://arxiv.org/abs/1906.02530)), and models degrade when familiar rules are changed slightly ([Wu et al., 2023](https://arxiv.org/abs/2307.02477)).

On judging people, mechanical prediction matches or beats clinical judgement in most of 136 studies ([Grove et al., 2000](https://doi.org/10.1037/1040-3590.12.1.19)), managers who overrode hiring tests hired worse ([Hoffman et al., 2017](https://doi.org/10.1093/qje/qjx042)), an algorithm would have outperformed judges at bail ([Kleinberg et al., 2017](https://doi.org/10.1093/qje/qjx032)), and unstructured interviews predict job performance far worse than structured ones ([Sackett et al., 2022](https://doi.org/10.1037/apl0000994)).
That is why the entry is limited to rare bets with thin records.

<details><summary>References (14)</summary>

- Teppo Felin and Matthias Holweg. Theory Is All You Need: AI, Human Cognition, and Causal Reasoning. Strategy Science, 2024. doi:10.1287/stsc.2024.0189. https://doi.org/10.1287/stsc.2024.0189
- Girotra et al. Ideas Are Dimes a Dozen: Large Language Models for Idea Generation in Innovation. SSRN Working Paper 4526071, 2023. doi:10.2139/ssrn.4526071. https://doi.org/10.2139/ssrn.4526071
- Matthew J. Salganik et al. Measuring the predictability of life outcomes with a scientific mass collaboration. Proceedings of the National Academy of Sciences, 2020. doi:10.1073/pnas.1915006117. https://doi.org/10.1073/pnas.1915006117
- Angelina Wang et al. Against Predictive Optimization: On the Legitimacy of Decision-making Algorithms That Optimize Predictive Accuracy. ACM Journal on Responsible Computing, 2024. doi:10.1145/3636509. https://doi.org/10.1145/3636509
- Nassim Nicholas Taleb. The Black Swan: The Impact of the Highly Improbable. Random House, 2007. URL https://openlibrary.org/isbn/9781400063512. https://openlibrary.org/isbn/9781400063512
- Y. Qiang Sun et al. Can AI weather models predict out-of-distribution gray swan tropical cyclones? Proceedings of the National Academy of Sciences, 2025b. doi:10.1073/pnas.2420914122. https://doi.org/10.1073/pnas.2420914122
- Ilan Price et al. Probabilistic weather forecasting with machine learning. Nature, 2024. doi:10.1038/s41586-024-08252-9. https://doi.org/10.1038/s41586-024-08252-9
- Zhongwei Zhang et al. Numerical models outperform AI weather forecasts of record-breaking extremes. arXiv:2508.15724, 2025. URL https://arxiv.org/abs/2508.15724. https://arxiv.org/abs/2508.15724
- Yaniv Ovadia et al. Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift. arXiv:1906.02530, 2019. URL https://arxiv.org/abs/1906.02530. https://arxiv.org/abs/1906.02530
- Zhaofeng Wu et al. Reasoning or Reciting? Exploring the Capabilities and Limitations of Language Models Through Counterfactual Tasks. arXiv:2307.02477, 2023. URL https://arxiv.org/abs/2307.02477. https://arxiv.org/abs/2307.02477
- William M. Grove et al. Clinical versus mechanical prediction: A meta-analysis. Psychological Assessment, 2000. doi:10.1037/1040-3590.12.1.19. https://doi.org/10.1037/1040-3590.12.1.19
- Mitchell Hoffman, Lisa B. Kahn, and Danielle Li. Discretion in Hiring\*. The Quarterly Journal of Economics, 2017. doi:10.1093/qje/qjx042. https://doi.org/10.1093/qje/qjx042
- Jon Michael Kleinberg et al. Human Decisions and Machine Predictions. The Quarterly Journal of Economics, 2017. doi:10.1093/qje/qjx032. https://doi.org/10.1093/qje/qjx032
- Paul R. Sackett et al. Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range. Journal of Applied Psychology, 2022. doi:10.1037/apl0000994. https://doi.org/10.1037/apl0000994

</details>

---

[← 2. The world keeps moving](02-the-world-keeps-moving.md) · [Contents](../README.md#contents) · [4. Knowledge that never reaches the model →](04-knowledge-that-never-reaches-the-model.md)
