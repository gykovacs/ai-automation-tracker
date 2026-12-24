# 14. AI is not free

*Part VI. Worth it?*

> *Is it worth it, and for whom?* Work that can be automated must still be worth automating, and some costs are invisible to any one firm.
> This part asks what AI itself costs, how far cheaper output raises demand, why competition can push automation further and faster than pays for firms as a group, and what follows when many rely on the same few models and providers.

Even where the process runs fast, AI must cost less than the person it replaces.
AI costs money, energy and reorganisation, and on some work it costs more than a person.

**Entries**

- [AI itself is costly†](#ai-itself-is-costly)
- [Scarce compute goes where it earns most](#scarce-compute-goes-where-it-earns-most)
- [The grid and the climate have other claims](#the-grid-and-the-climate-have-other-claims)
- [Adoption costs come first, the gains later](#adoption-costs-come-first-the-gains-later)

## AI itself is costly†

*Source of the limit: market.*

Frontier compute and energy are expensive.
The price of a fixed capability falls fast, but users move to the newest models and give them longer tasks, so the average price paid per unit of use falls much less, and total spending keeps rising.
Once review is counted, AI is already cheaper than an expert on the average benchmark task, so what remains of this limit there is mostly the cost of human review.
On long tasks where agents retry, check and fail, a run can cost more than a person doing the work, and there the person stays.

**Example.** In December 2024 OpenAI’s o3 model reached its score on the ARC-AGI puzzles only in a setting that cost thousands of dollars per puzzle; the prize organisers noted that a person can be paid to solve such a puzzle for about \$5 ([Chollet, 2024](https://arcprize.org/blog/oai-o3-pub-breakthrough)).
Two years later the same puzzles were solved for a small fraction of that ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)): the cost of a fixed capability falls fast, and the cost that stays is at the frontier and in long agent runs.

On OpenAI’s GDPval tasks, GPT-5’s inference cost 474 times less than the expert’s pay.
Once an expert’s review of each output and the redoing of failed work were counted, the saving shrank to 1.63 times, and for the older GPT-4o it turned into a loss: at 0.53 times, the model cost more than the expert ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).

On one large routing platform, between January and November 2026, the average price per token fell 84%, but paid tokens grew 52-fold as agent use soared, so spending grew about eightfold; an agent’s request carried many times the tokens of a person’s ([OpenRouter, 2026](https://openrouter.ai/state-of-ai/2026)).

**Tests: what would show the limit giving way**

- **14.1a** · partly met · checked 2026-12 — † The average price paid per unit of completed agent work, including review and redo, falls below 0.5 times the loaded labour cost for the median GDPval-type knowledge task. The comparison uses expert review time as in GDPval’s “try n times, then fix” scenario. *Evidence:* With review and redo GPT-5 is already about 1.18 to 1.63 times cheaper than experts, past break-even, but its best cost ratio of about 0.61 is above the 0.5 bar ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)). GPT-5.2 Thinking wins or ties 70.9% of comparisons against 38.8% for GPT-5, not recomputed for cost ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)), and firms’ AI spending rose 3–30 cents per dollar of freelance spending cut ([Stevens, 2026](https://arxiv.org/abs/2602.00139)).
- **14.1b** · not met · checked 2026-12 — † On long agentic tasks (more than 8 human hours), the cost of agent runs including failed attempts is below the human cost at matched acceptance rates. *Evidence:* Acceptance is not matched: on real freelance projects the best agent completed 2.5% at commissioned quality, 15.8% in 2026 and 41.25% on the December 2026 leaderboard ([Mazeika et al., 2025](https://arxiv.org/abs/2510.26787); [Center for AI Safety, 2026](https://safe.ai/blog/significant-increase-in-digital-labor-automation); [Scale AI, 2026](https://labs.scale.com/leaderboard/rli)), though a run cost \$2.34 on average against a \$632.6 mean project price.
- **14.1c** · not met · checked 2026-12 — Total inference spending per unit of output stops rising, so the price paid per token at the frontier falls in step with the price of fixed capability. *Evidence:* The running price of frontier capability rises 3–18 times a year while a fixed capability gets 5–10 times cheaper ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455)); flagship token prices show no exponential decline (*R^2 = 0.031*) while economy-tier prices halve every 1.10 years ([Du, 2026](https://arxiv.org/abs/2603.28576)); and 2023 frontier models fell about a thousandfold in price while the average price paid per token stayed roughly constant ([Demirer et al., 2025](https://www.nber.org/papers/w34608)).

**Research so far.** The price of a fixed capability falls fast: 5 to 10 times a year for frontier models on knowledge, maths and coding benchmarks.
But the price of running frontier models rises 3 to 18 times a year, because models are larger and reason longer ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455)).
Across 318 models on one routing platform and Epoch’s records, token prices of economy-tier models halved every 1.10 years, while flagship prices showed no exponential decline (*R^2 = 0.031*), held up by a reasoning premium of about 31.5 times ([Du, 2026](https://arxiv.org/abs/2603.28576)).

The GDPval figures of the example assume “try n times, then fix it yourself”, and they omit the cost of catastrophic errors ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).
On a benchmark of consequential office tasks, the best agent finished 30.3% of tasks, at about \$4 per task attempted, or about \$14 per task finished ([Xu et al., 2024](https://arxiv.org/abs/2412.14161)).
On real freelance projects, some costing over \$10,000 and taking over 100 hours of human work, the best agent completed 2.5% at commissioned quality ([Mazeika et al., 2025](https://arxiv.org/abs/2510.26787)); a 2026 update, with stronger agent scaffolding, reports 15.8% ([Center for AI Safety, 2026](https://safe.ai/blog/significant-increase-in-digital-labor-automation)), and the leaderboard, graded by trained experts, listed 41.25% for the best model in December 2026 ([Scale AI, 2026](https://labs.scale.com/leaderboard/rli)).
Running cost is not the obstacle: in the original study an agent’s deliverable cost \$2.34 on average and never more than \$30, against a mean project price of \$632.6 ([Mazeika et al., 2025](https://arxiv.org/abs/2510.26787)).

How far from the criterion: for GPT-5-class models, review and redo already make AI about 1.18 to 1.63 times cheaper than unaided experts, averaged over the GDPval gold tasks (the lower figure if a failed output is tried once, the higher if it is retried until accepted; the authors note that this over-penalises the model and does not count review of human work).
So AI is past break-even, which is the entry’s own premise, but not yet at the 0.5 threshold, and the test is met in part; what remains of the limit is review time.
The strongest counter is that this margin will grow as win rates rise: OpenAI reports far higher GDPval win rates for GPT-5.2 Thinking than for GPT-5, though the cost with review and redo has not been recomputed ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)).
Firm spending points the same way: among the firms most exposed, each dollar less spent on online freelancers went with three cents more spent on AI providers, and 30 cents in the next quartile ([Stevens, 2026](https://arxiv.org/abs/2602.00139)).
The strongest support is that review time, not inference, dominates the cost, and review is human.

Other estimates also put the fall in the price of a fixed level of capability at an order of magnitude or more a year ([Cottier et al., 2025](https://epoch.ai/blog/llm-inference-price-trends); [Emberson and Roodman, 2026](https://epoch.ai/publications/the-plunging-price-of-thought)).
Agents widen the gap between the price per token and the spending per task, as on the routing platform of the example ([OpenRouter, 2026](https://openrouter.ai/state-of-ai/2026)).
Flat-rate subscriptions are exposed to this, and providers have answered with usage caps ([Zeff, 2025](https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/)).

<details><summary>References (16)</summary>

- François Chollet. OpenAI o3 Breakthrough High Score on ARC-AGI-Pub. ARC Prize blog, 20 December 2024, 2024. URL https://arcprize.org/blog/oai-o3-pub-breakthrough. https://arcprize.org/blog/oai-o3-pub-breakthrough
- ARC Prize Foundation. ARC Prize - Leaderboard. https://arcprize.org/leaderboard, 2026. https://arcprize.org/leaderboard
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- OpenRouter. State of AI 2026. https://openrouter.ai/state-of-ai/2026, 2026. https://openrouter.ai/state-of-ai/2026
- OpenAI. Introducing GPT-5.2. https://openai.com/index/introducing-gpt-5-2/, 2025. URL https://openai.com/index/introducing-gpt-5-2/. https://openai.com/index/introducing-gpt-5-2/
- Ryan Stevens. Payrolls to Prompts: Firm-Level Evidence on the Substitution of Labor for AI. arXiv:2602.00139, 2026. URL https://arxiv.org/abs/2602.00139. https://arxiv.org/abs/2602.00139
- Mantas Mazeika et al. Remote Labor Index: Measuring AI Automation of Remote Work. arXiv:2510.26787, 2025. URL https://arxiv.org/abs/2510.26787. https://arxiv.org/abs/2510.26787
- Center for AI Safety. A Significant Increase in Digital Labor Automation (Remote Labor Index update). https://safe.ai/blog/significant-increase-in-digital-labor-automation, 2026. https://safe.ai/blog/significant-increase-in-digital-labor-automation
- Scale AI. Remote Labor Index leaderboard. https://labs.scale.com/leaderboard/rli, 2026. URL https://labs.scale.com/leaderboard/rli. https://labs.scale.com/leaderboard/rli
- Hans Gundlach et al. The Price of Progress: Price Performance and the Future of AI. arXiv:2511.23455, 2025. URL https://arxiv.org/abs/2511.23455. https://arxiv.org/abs/2511.23455
- Mingdeng Du. Tiered Super-Moore's Law: Price Evolution, Production Frontiers, and Market Competition in Large Language Model Inference Services. arXiv:2603.28576, 2026. URL https://arxiv.org/abs/2603.28576. https://arxiv.org/abs/2603.28576
- Mert Demirer et al. The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs. NBER Working Paper w34608, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34608. https://www.nber.org/papers/w34608
- Frank F. Xu et al. TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks. arXiv:2412.14161, 2024. URL https://arxiv.org/abs/2412.14161. https://arxiv.org/abs/2412.14161
- Ben Cottier et al. LLM inference prices have fallen rapidly but unequally across tasks. https://epoch.ai/blog/llm-inference-price-trends, 2025. https://epoch.ai/blog/llm-inference-price-trends
- Luke Emberson and David Roodman. The plunging price of thought. https://epoch.ai/publications/the-plunging-price-of-thought, 2026. https://epoch.ai/publications/the-plunging-price-of-thought
- Zeff. Anthropic unveils new rate limits to curb Claude Code power users. https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/, 2025. https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/

</details>

## Scarce compute goes where it earns most

*Source of the limit: market.*

Even an AI that beats people at every task cannot do every task at once, because compute and energy are finite at any moment.
Compute spent on one task is not spent on another, so it goes where AI’s lead is largest, and people keep the work where their disadvantage is smallest, as Ricardo’s principle of comparative advantage predicts.
This keeps people at work, not their pay, which is then set by the compute a person saves.
Where compute is plentiful relative to demand, the limit is small.

**Example.** In February 2025 OpenAI released a new model to its highest-paying tier first, and its chief executive said the company would “add tens of thousands of GPUs next week” to extend it ([Reuters, 2025](https://www.thestar.com.my/tech/tech-news/2025/02/28/openai-rolls-out-gpt-45-for-some-paying-users-to-expand-access-next-week)).
From August 2025 Anthropic capped weekly use, because some subscribers ran its coding agent “continuously in the background, 24/7” ([Zeff, 2025](https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/)).
Compute was rationed by price and priority, which is the premise of the mechanism; neither case shows a task kept by people because of it.

In a July 2026 survey of 534 senior US executives, 82% of those investing in AI said their organisation was concerned about token use; token costs had led 15% to consider reducing the scope of their rollout and 15% to slow it, against 37% expanding and 29% speeding up ([EY, 2026](https://www.ey.com/en_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny)).
The cost of compute shaped what firms gave to AI, though the survey does not ask whether the work left out is work AI would do better.

**Tests: what would show the limit giving way**

- **14.2a** · not met · checked 2026-12 — Providers stop rationing frontier models by tier, quota or waiting list for a sustained period, and the price of inference at the frontier falls rather than rises. *Evidence:* Frontier models are still rationed: OpenAI released a model to its top tier first and Anthropic has capped weekly use since August 2025 ([Reuters, 2025](https://www.thestar.com.my/tech/tech-news/2025/02/28/openai-rolls-out-gpt-45-for-some-paying-users-to-expand-access-next-week); [Zeff, 2025](https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/)); a fixed capability gets five- to tenfold cheaper a year, but the cost of running the best model rises ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455)).
- **14.2b** · untested · checked 2026-12 — In firm surveys, the share of firms that leave tasks AI does better to people because compute is rationed or too costly falls close to zero.
- **14.2c** · untested · checked 2026-12 — Wages in AI-exposed occupations fall towards the estimated compute cost of replicating the work, which would show that the comparative-advantage floor exists but is low.

**Research so far.** Compute is still rationed (see the example).
The price of a fixed capability falls about five- to tenfold a year at the frontier, but the cost of running the best model rises ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455)).
In German worker data, an index of comparative advantage, which weighs AI’s productivity against its user cost and the worker’s productivity against pay, accounts for 60% of the variation in AI adoption across occupations, against 14% for exposure alone, though the user costs are themselves inferred from adoption ([Lindenlaub et al., 2026](https://business.columbia.edu/sites/default/files-efs/imce-uploads/ai/images/Veldkamp_Paper.pdf)).
In the leading models, work remains, at a wage set by compute ([Restrepo, 2025](https://www.nber.org/papers/w34423); [Korinek and Suh, 2024](https://arxiv.org/abs/2403.12107)).
The executive survey of the example is the nearest to the firm-survey test, and it does not ask the test’s question ([EY, 2026](https://www.ey.com/en_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny)).
Tiers and quotas are also ordinary price discrimination, found for products that are not scarce at all.
The first criterion stays not met because the cases above were answers to capacity, extra GPUs to extend a release and caps on agents run around the clock, not only price tiers, and because its second leg, the price at the frontier, is rising.
The first criterion is not met and the other two are untested, but this limit protects employment more than pay, and it weakens as compute grows.

<details><summary>References (7)</summary>

- Reuters. OpenAI rolls out GPT-4.5 for some paying users, to expand access next week. https://www.thestar.com.my/tech/tech-news/2025/02/28/openai-rolls-out-gpt-45-for-some-paying-users-to-expand-access-next-week, 2025. https://www.thestar.com.my/tech/tech-news/2025/02/28/openai-rolls-out-gpt-45-for-some-paying-users-to-expand-access-next-week
- Zeff. Anthropic unveils new rate limits to curb Claude Code power users. https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/, 2025. https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/
- EY. EY US AI Pulse Survey, wave 5. https://www.ey.com/en\_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny, 2026. URL https://www.ey.com/en\_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny. https://www.ey.com/en_us/newsroom/2026/07/ey-survey-c-suites-pivot-from-ai-adoption-to-unlocking-value-as-escalating-token-costs-trigger-fiscal-scrutiny
- Hans Gundlach et al. The Price of Progress: Price Performance and the Future of AI. arXiv:2511.23455, 2025. URL https://arxiv.org/abs/2511.23455. https://arxiv.org/abs/2511.23455
- Lindenlaub et al. Beyond Exposure: Predicting AI Adoption Based on Comparative Advantage. https://business.columbia.edu/sites/default/files-efs/imce-uploads/ai/images/Veldkamp\_Paper.pdf, 2026. https://business.columbia.edu/sites/default/files-efs/imce-uploads/ai/images/Veldkamp_Paper.pdf
- Pascual Restrepo. We Won't Be Missed: Work and Growth in the AGI World. Technical Report w34423, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34423. https://www.nber.org/papers/w34423
- Anton Korinek and Donghyun Suh. Scenarios for the Transition to AGI. arXiv:2403.12107, 2024. URL https://arxiv.org/abs/2403.12107. https://arxiv.org/abs/2403.12107

</details>

## The grid and the climate have other claims

*Source of the limit: institutional.*

Running AI for much of the world’s work takes electricity, water and land on a scale that competes with households, industry and decarbonisation for clean power.
Where grids are tight, regulators and voters decide who is connected, on what terms and who pays, so energy and climate politics can cap how far automation goes, whatever AI can do.
Against this, AI may help to decarbonise, and on some tasks it uses less energy than the people it replaces; where that holds and grids have room, the limit shrinks to a question of where and how fast data centres are built.

**Example.** In 2025 data centres used 23% of Ireland’s metered electricity, up from 5% in 2015, against 28% for all homes ([Central Statistics Office, 2026](https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/)).
In December 2025 the energy regulator, which had judged a moratorium disproportionate, ruled that every new data centre of 10 MVA or more must bring dispatchable generation or storage matching its grid capacity, may not ramp up to full load before that is delivered, and must meet at least 80% of its yearly demand from additional Irish renewables ([Commission for Regulation of Utilities, 2025](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf)).
Some respondents said that keeping constrained areas such as Dublin off limits amounts to keeping the moratorium in effect.

Singapore paused new data centres in 2019 over the supply of electricity and land ([Commission for Regulation of Utilities, 2025](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf)), and now allocates capacity by competition.
In August 2026 it gave 200 MW to four operators, out of more than 20 proposals, each to draw at least half its power from green energy and to build on Jurong Island ([Singapore Economic Development Board, 2026](https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf)).

**Tests: what would show the limit giving way**

- **14.3a** · not met · checked 2026-12 — In the main AI markets, new data-centre load from 2024 to 2027 is connected without waiting years for the grid, and more than half of it is met by new low-carbon generation. *Evidence:* Not met on either leg: waits for a grid connection can reach five to ten years in many jurisdictions, and about a fifth of the data-centre capacity planned to 2030 is at risk of grid delay ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai); [International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)). Renewables meet nearly half of the added demand to 2030 and gas and coal over 40%; in the United States gas adds more (130 TWh) than renewables (110 TWh) ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)).
- **14.3b** · not met · checked 2026-12 — No major data-centre market caps, pauses or attaches conditions to new data-centre grid connections for reasons of energy supply or climate. *Evidence:* Ireland, where data centres used 23% of metered electricity in 2025, requires each new data centre of 10 MVA or more to bring dispatchable generation matching its grid capacity and 80% additional renewables ([Central Statistics Office, 2026](https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/); [Commission for Regulation of Utilities, 2025](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf)); the Netherlands has restricted hyperscale sites since 2019 ([Commission for Regulation of Utilities, 2025](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf)); Singapore allocates capacity in rounds, 200 MW in 2026, with at least half from green energy ([Singapore Economic Development Board, 2026](https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf)).
- **14.3c** · untested · checked 2026-12 — Counting training, inference and overheads, a life-cycle study that counts the human’s footprint fairly finds that AI uses less energy, or emits less, per unit of a given kind of work than the people it replaces.

**Research so far.** Data centres used about 415 TWh in 2024, 1.5% of the world’s electricity, and the International Energy Agency expects about 950 TWh in 2030, around 3% of the total; the use of AI-focused data centres grew 50% in 2025 and more than triples to 2030 ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai); [International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
The load is concentrated.
Data centres take 25% of Virginia’s electricity supply, and in advanced economies they account for more than 20% of demand growth to 2030 ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)); in the United States they rose to 4.4% of electricity in 2023, projected at 6.7–12% in 2028 ([Shehabi et al., 2024](https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report)).
Waits for a grid connection can reach five to ten years in many jurisdictions ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
The supply is mixed: technology firms sign about 40% of the world’s corporate renewable power contracts, but over 100 GW of gas capacity is planned as dedicated supply for data centres, mostly in the United States, and gas generation for data centres is set to more than double to about 340 TWh by 2030; the largest data centre running mainly on its own generation, in Tennessee, began with more than 400 MW of gas turbines ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
Globally, renewables meet nearly half of the added demand to 2030 and gas and coal over 40%; in the United States gas adds more (130 TWh) than renewables (110 TWh) ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)).
The firms’ own accounts show the strain.
Google’s emissions in 2025 were 81% above its 2019 base year, against an aim of halving them from that base and reaching net zero by 2030, after a year in which its electricity demand rose 37% and its water consumption 34% ([Google, 2026](https://sustainability.google/reports/google-2026-environmental-report/)).
Microsoft’s emissions in fiscal 2025, 20.3 million tonnes, were 25% above the year before and about 58% above fiscal 2020, partly because it stopped buying unbundled renewable certificates ([Microsoft, 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf)).
Data centres consume about 560 billion litres of water a year, two-thirds of it in supplying their energy, and about 1,200 billion by 2030 ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)); one estimate puts AI’s water withdrawal in 2027 at 4.2–6.6 billion cubic metres ([Li et al., 2023](https://arxiv.org/abs/2304.03271)).
Politics has followed.
In the second quarter of 2025, 20 US projects worth \$98 billion were blocked or delayed amid local concern about the environment and power prices, as the IEA reports; Virginia has approved a rate class for loads over 25 MW from 2027, and Hydro-Québec has proposed a data-centre rate about double that of other large users ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).

The counter-evidence is strong.
Data centres stay near 1% of energy-related emissions, and the IEA estimates that existing AI applications, if adopted widely, could cut 1.4 billion tonnes of CO*\_2* in 2035, about five times the data centres’ own emissions, though it finds no momentum towards such adoption and leaves rebound effects open ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)).
AI already helps run grids: AI-based fault detection can cut outage times by 30–50%, and in Chile a forecasting model up to 15% more accurate reduced the curtailment of wind ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai); [International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
If data centres were flexible for 0.1–1% of the hours in a year, current systems could absorb all the capacity expected to 2035, and from 2019 to 2024 retail power prices showed no systematic link with demand growth ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
A median Gemini text prompt used 33 times less energy in 2025 than a year before ([Elsworth et al., 2025](https://arxiv.org/abs/2508.15734)), though agentic and reasoning tasks can use hundreds or thousands of times more per query than a simple prompt ([International Energy Agency, 2026](https://www.iea.org/reports/key-questions-on-energy-and-ai)).
Per page of text, AI emits 130 to 1,500 times less CO*\_2* than a human writer, and per image 310 to 2,900 times less ([Tomlinson et al., 2024](https://doi.org/10.1038/s41598-024-54271-x)); a later estimate puts Llama-3-70B 40 to 150 times below a US writer and 3.4 to 16 times below an Indian one ([Ren et al., 2024](https://doi.org/10.1038/s41598-024-76682-6)).
Both charge the writer an hour’s share of a per-capita footprint, a choice the authors defend as the cost of renting a person’s time ([Ren et al., 2024](https://doi.org/10.1038/s41598-024-76682-6)); but that footprint does not vanish when the work is automated, and rebound effects are left out ([Tomlinson et al., 2024](https://doi.org/10.1038/s41598-024-54271-x); [Luccioni et al., 2025](https://arxiv.org/abs/2501.16548)).
How far from the criteria: the first two are not met, since connections wait and gas fills much of the gap, and two major markets set conditions on data centres for energy and climate reasons; the third is untested: the two studies that claim it charge the writer a per-capita footprint that does not vanish when the work is automated, so neither counts the human’s footprint fairly.
Singapore’s case also shows the limit bending: a pause became an allocation ([Singapore Economic Development Board, 2026](https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf)).

Energy and climate politics already set the terms on which AI is housed where grids are tight, but so far they ration, price and relocate data centres rather than stop them, so the limit binds locally and for years, not on how far automation can go in the end.

<details><summary>References (13)</summary>

- Central Statistics Office. Data Centres Metered Electricity Consumption 2025. https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/, 2026. URL https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/. https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/
- Commission for Regulation of Utilities. Large Energy Users Connection Policy: Decision Paper (CRU/2025236). https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236\_Large\_Energy\_User\_connection\_policy\_decision\_paper.pdf, 2025. URL https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236\_Large\_Energy\_User\_connection\_policy\_decision\_paper.pdf. https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf
- Singapore Economic Development Board. Four Data Centre Proposals Selected as Part of Second Data Centre - Call for Application (Fact Sheet). https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf, 2026. URL https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf. https://www.edb.gov.sg/content/dam/edb-en/about-edb/media-releases/news/four-data-centre-proposals-selected-as-part-of-second-data-centre/Fact%20Sheet%20-Four%20data%20centre%20proposals%20selected%20as%20part%20of%20second%20data%20centre.pdf
- International Energy Agency. Key Questions on Energy and AI. https://www.iea.org/reports/key-questions-on-energy-and-ai, 2026. URL https://www.iea.org/reports/key-questions-on-energy-and-ai. https://www.iea.org/reports/key-questions-on-energy-and-ai
- International Energy Agency. Energy and AI. https://www.iea.org/reports/energy-and-ai, 2025. https://www.iea.org/reports/energy-and-ai
- Arman Shehabi et al. 2024 United States Data Center Energy Usage Report (LBNL-2001637). https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report, 2024. https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report
- Google. Google 2026 Environmental Report. https://sustainability.google/reports/google-2026-environmental-report/, 2026. URL https://sustainability.google/reports/google-2026-environmental-report/. https://sustainability.google/reports/google-2026-environmental-report/
- Microsoft. 2026 Environmental Sustainability Report. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf, 2026. URL https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf. https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/2026-Microsoft-Environmental-Sustainability-Report-PDF.pdf
- Pengfei Li et al. Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models. arXiv:2304.03271, 2023. URL https://arxiv.org/abs/2304.03271. https://arxiv.org/abs/2304.03271
- Cooper Elsworth et al. Measuring the environmental impact of delivering AI at Google Scale. arXiv:2508.15734, 2025. URL https://arxiv.org/abs/2508.15734. https://arxiv.org/abs/2508.15734
- Bill Tomlinson et al. The carbon emissions of writing and illustrating are lower for AI than for humans. Scientific Reports, 2024. doi:10.1038/s41598-024-54271-x. https://doi.org/10.1038/s41598-024-54271-x
- Shaolei Ren et al. Reconciling the contrasting narratives on the environmental impact of large language models. Scientific Reports, 2024. doi:10.1038/s41598-024-76682-6. https://doi.org/10.1038/s41598-024-76682-6
- Alexandra Sasha Luccioni, Emma Strubell, and Kate Crawford. From Efficiency Gains to Rebound Effects: The Problem of Jevons' Paradox in AI's Polarized Environmental Debate. arXiv:2501.16548, 2025. URL https://arxiv.org/abs/2501.16548. https://arxiv.org/abs/2501.16548

</details>

## Adoption costs come first, the gains later

*Source of the limit: structural.*

Using AI well means reorganising work, training people and investing in data, systems and processes around it.
These costs come first and the gains later, so automation arrives slowly and in parts, even where it is possible.
This limit delays automation; on its own it does not stop it.

**Example.** Electric motors spread through United States factories from the mid-1890s, but at first they were added to the old system of shafts and belts, each motor turning a section of shafting for a group of machines.
Factory productivity rose only in the 1920s, when plants were rebuilt around a motor for each machine, four decades after the first central power station opened ([David, 1990](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html)).

In about 300 large US firms in 1987–1994, those high at once on computing, on decentralised work organisation and on worker skill had a predicted productivity about 7% above a firm at the mean on all three.
Firms high on some of the three and low on others did worse than the mean in almost all cases, and worse than many firms low on all three ([Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)).
Computers paid where the organisation and the skills had been changed around them.

**Tests: what would show the limit giving way**

- **14.4a** · not met · checked 2026-12 — Adoption becomes deep, not wide. The share of firms with significant AI use in at least half of their business functions exceeds 50% in representative surveys (US Census BTOS, ECB SAFE). *Evidence:* Far below the 50% bar: 18% of US firms used AI in late 2025 and early 2026, most in three or fewer functions ([Bonney et al., 2026](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html)); only 7% of euro-area firms report significant use ([Ferrando et al., 2026](https://doi.org/10.2866/6856108)); and where about 70% of firms use AI, executives use it only 1.5 hours a week ([Yotzov et al., 2026](https://doi.org/10.29338/wp2026-03)).
- **14.4b** · not met · checked 2026-12 — Firm surveys report measurable productivity gains of more than 5% from AI within three years of adoption, without a visible J-curve dip, an initial fall before the gain, in measured total factor productivity. *Evidence:* Over 80% of firms report no productivity effect over three years, with realised gains of about 0.24–0.29% and an expected 1.4% ([Yotzov et al., 2026](https://doi.org/10.29338/wp2026-03)); the best causal estimate, from more than 12,000 firms, is a 4% rise in labour productivity, not TFP, close to the 5% bar but below it ([Aldasoro et al., 2026](https://www.bis.org/publ/work1325.htm)); in the euro area there is no clear gain outside technology sectors ([Ferrando et al., 2026](https://doi.org/10.2866/6856108)).
- **14.4c** · untested · checked 2026-12 — The statistics see AI’s gains as they happen: a national statistical office publishes firms’ AI-related investment in data, process redesign and training as capital, and the later revisions this brings to measured productivity growth stay below 0.2 percentage points a year.

**Research so far.** In a representative survey of almost 6,000 executives in the US, UK, Germany and Australia, about 70% of firms use AI.
But executives use it only 1.5 hours a week on average, and more than 80% of firms report no effect on employment or productivity over three years ([Yotzov et al., 2026](https://doi.org/10.29338/wp2026-03)).
Firms expect a productivity gain of 1.4%, 0.8% more output and 0.7% fewer jobs over the next three years ([Yotzov et al., 2026](https://doi.org/10.29338/wp2026-03)).
Instrumenting European firms’ adoption with that of comparable US firms, a study of more than 12,000 firms finds that AI adoption raises the level of labour productivity by 4%, through capital deepening ([Aldasoro et al., 2026](https://www.bis.org/publ/work1325.htm)).
That firms adopt widely but use AI shallowly, and expect small gains, fits the classic pattern of a general-purpose technology that needs complementary investment first ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).

The statistics lag as well.
The reorganisation, training and know-how a general-purpose technology needs are barely counted in the national accounts, so measured productivity understates the gains at first and overstates them later ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).
Two years after chatbots spread faster than any earlier technology, Danish registers covering 25,000 workers in exposed occupations show no effect on earnings or recorded hours, with confidence intervals ruling out effects larger than 1%.
Meanwhile chatbots created new tasks for 8.4% of workers, many of them about fitting the tools into the work, which the authors read as the trough of a J-curve ([Humlum and Vestergaard, 2025](https://doi.org/10.2139/ssrn.5219933)).
Even a sceptical estimate, of no more than 0.71% added to total factor productivity over ten years, treats the J-shaped path as a reason the gains come later ([Acemoğlu, 2024](https://doi.org/10.1093/epolic/eiae042)).
Until the statistics catch up, firms and governments must judge whether AI pays without them.

How far from the criterion: far in the surveys; the best causal estimate, 4% in labour productivity rather than total factor productivity, is close to the bar but below it.
The strongest counter is the speed of individual adoption, faster than the personal computer or the internet ([Bick et al., 2024](https://www.nber.org/papers/w32966)), which may compress the lag.

<details><summary>References (10)</summary>

- Paul A. David. The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox. American Economic Review, 80 (2): 355–361, 1990. URL https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html. https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html
- Timothy F. Bresnahan, Erik Brynjolfsson, and Lorin M. Hitt. Information Technology, Workplace Organization, and the Demand for Skilled Labor: Firm-Level Evidence. The Quarterly Journal of Economics, 2002. doi:10.1162/003355302753399526. https://doi.org/10.1162/003355302753399526
- Bonney et al. The Microstructure of AI Diffusion: Evidence from Firms, Business Functions, and Worker Tasks. https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html, 2026. https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html
- Annalisa Ferrando et al. Adoption and investment in AI across the euro area. Insights from harmonised firm-level data. SSRN Electronic Journal, 2026. doi:10.2866/6856108. https://doi.org/10.2866/6856108
- Yotzov et al. Firm Data on AI. Working Paper 2026-3, Federal Reserve Bank of Atlanta, 2026. URL https://doi.org/10.29338/wp2026-03. https://doi.org/10.29338/wp2026-03
- Aldasoro et al. AI adoption, productivity and employment: evidence from European firms. https://www.bis.org/publ/work1325.htm, 2026. URL https://www.bis.org/publ/work1325.htm. https://www.bis.org/publ/work1325.htm
- Erik Brynjolfsson, Daniel Joseph Rock, and Chad Syverson. The Productivity J-Curve: How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 2020. doi:10.1257/mac.20180386. https://doi.org/10.1257/mac.20180386
- Anders Humlum and Emilie Vestergaard. Large Language Models, Small Labor Market Effects. SSRN Electronic Journal, 2025. doi:10.2139/ssrn.5219933. https://doi.org/10.2139/ssrn.5219933
- Daron Acemoğlu. The simple macroeconomics of AI. Economic Policy, 2024. doi:10.1093/epolic/eiae042. https://doi.org/10.1093/epolic/eiae042
- Bick, Blandin, and Deming. The Rapid Adoption of Generative AI. NBER Working Paper w32966, National Bureau of Economic Research, 2024. URL https://www.nber.org/papers/w32966. https://www.nber.org/papers/w32966

</details>

## Where the chapter stands

The price of a fixed capability falls fast, but the cost of using the best model and of running agents rises, and adoption costs take years.
The statistics lag too: two years into chatbot use, Danish registers show no effect on earnings or hours.
With review counted, AI is already cheaper than an expert on the average benchmark task, so what remains of its cost there is mostly review time.
Compute is still rationed, which keeps work with people where their disadvantage is smallest, though at a wage set by compute.
These limits weaken as compute grows; they do not vanish while the frontier keeps moving.
Power is the exception: its limit does not weaken with compute.
Where grids are tight, regulators already set the terms on which data centres connect, as Ireland and Singapore do, though so far they ration, price and relocate data centres rather than stop them.

## Where the ideas come from

The energy cost of inference is substantial ([Luccioni et al., 2023](https://arxiv.org/abs/2311.16863); [de Vries, 2023](https://doi.org/10.1016/j.joule.2023.09.004)), although the price of a fixed capability falls fast ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455); [Cottier et al., 2025](https://epoch.ai/blog/llm-inference-price-trends)), so the cost argument holds mainly at the frontier.
An analysis of API market data finds that the 2023 frontier models fell about a thousandfold in price while the average price paid per token stayed roughly constant, as users moved to newer models; it estimates short-run price elasticities just above one for a given model across providers and argues that Jevons’ paradox is unlikely in the short run, though not over longer horizons ([Demirer et al., 2025](https://www.nber.org/papers/w34608)).
Efficiency gains in AI need not lower its total use of resources, and more use may well outweigh them ([Luccioni et al., 2025](https://arxiv.org/abs/2501.16548); [Wiesner et al., 2025](https://arxiv.org/abs/2511.15259)).
Data-centre electricity demand is rising fast ([Shehabi et al., 2024](https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report)), though scaling looks feasible to the end of the decade ([Sevilla et al., 2024](https://epoch.ai/blog/can-ai-scaling-continue-through-2030)).
That general-purpose technologies need long complementary investment is classic ([David, 1990](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html); [Bresnahan and Trajtenberg, 1995](https://doi.org/10.1016/0304-4076(94)01598-t); [Bresnahan et al., 2002](https://doi.org/10.1162/003355302753399526)), and it produces a productivity J-curve ([Brynjolfsson et al., 2020](https://doi.org/10.1257/mac.20180386)).
Adoption across countries lags invention by decades ([Comín and Hobijn, 2010](https://doi.org/10.1257/aer.100.5.2031)), and the breadth of the skill base that adapts a general technology decides who gains from it ([Ding, 2024](https://press.princeton.edu/books/paperback/9780691260341/technology-and-the-rise-of-great-powers)).
Current adoption is shallow.
Between November 2025 and January 2026, 18% of United States firms used AI, most of them in three or fewer business functions, and only 2% of the firms using AI reported AI-related job cuts ([Bonney et al., 2026](https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html)).
Where most firms use AI, they use it only lightly ([Ferrando et al., 2026](https://doi.org/10.2866/6856108); [Yotzov et al., 2026](https://doi.org/10.29338/wp2026-03)); in the euro area the survey shows no sign of labour shedding so far, and outside technology sectors no clear productivity gain ([Ferrando et al., 2026](https://doi.org/10.2866/6856108)).

That people keep work where their comparative disadvantage is smallest, even when AI is better at everything, is conceded by the strongest takeover model: people still hold jobs because their labour saves scarce compute, but wages converge to the value of the compute needed to replicate them, and the labour share goes to zero ([Restrepo, 2025](https://www.nber.org/papers/w34423)).
While compute is short, newly automatable tasks stay with people at the old wage; as it accumulates, wages first fall until people leave those tasks, then rise again as people move to the tasks that remain, and the excess return on compute is competed away; fixed factors such as land and minerals make labour lose its scarcity sooner, while jobs society keeps for people can keep it scarce ([Korinek and Suh, 2024](https://arxiv.org/abs/2403.12107)).
Others assume the opposite, that compute is abundant and human time binds ([Ide and Talamàs, 2025](https://doi.org/10.1086/737233)).
Against the entry, the price of a fixed capability falls fast ([Gundlach et al., 2025](https://arxiv.org/abs/2511.23455); [Cottier et al., 2025](https://epoch.ai/blog/llm-inference-price-trends)), and the classic counter-example is the horse, which comparative advantage did not keep at work once engines became cheap. *Status:* known in theory and conceded by the takeover models; how long compute stays scarce is open.

<details><summary>References (21)</summary>

- Alexandra Sasha Luccioni, Yacine Jernite, and Emma Strubell. Power Hungry Processing: Watts Driving the Cost of AI Deployment? arXiv:2311.16863, 2023. URL https://arxiv.org/abs/2311.16863. https://arxiv.org/abs/2311.16863
- Alex de Vries. The growing energy footprint of artificial intelligence. Joule, 2023. doi:10.1016/j.joule.2023.09.004. https://doi.org/10.1016/j.joule.2023.09.004
- Hans Gundlach et al. The Price of Progress: Price Performance and the Future of AI. arXiv:2511.23455, 2025. URL https://arxiv.org/abs/2511.23455. https://arxiv.org/abs/2511.23455
- Ben Cottier et al. LLM inference prices have fallen rapidly but unequally across tasks. https://epoch.ai/blog/llm-inference-price-trends, 2025. https://epoch.ai/blog/llm-inference-price-trends
- Mert Demirer et al. The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs. NBER Working Paper w34608, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34608. https://www.nber.org/papers/w34608
- Alexandra Sasha Luccioni, Emma Strubell, and Kate Crawford. From Efficiency Gains to Rebound Effects: The Problem of Jevons' Paradox in AI's Polarized Environmental Debate. arXiv:2501.16548, 2025. URL https://arxiv.org/abs/2501.16548. https://arxiv.org/abs/2501.16548
- Philipp Wiesner et al. Efficiency Will Not Lead to Sustainable Reasoning AI. arXiv:2511.15259, 2025. URL https://arxiv.org/abs/2511.15259. https://arxiv.org/abs/2511.15259
- Arman Shehabi et al. 2024 United States Data Center Energy Usage Report (LBNL-2001637). https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report, 2024. https://eta-publications.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report
- Jaime Sevilla et al. Can AI Scaling Continue Through 2030? https://epoch.ai/blog/can-ai-scaling-continue-through-2030, 2024. https://epoch.ai/blog/can-ai-scaling-continue-through-2030
- Paul A. David. The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox. American Economic Review, 80 (2): 355–361, 1990. URL https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html. https://ideas.repec.org/a/aea/aecrev/v80y1990i2p355-61.html
- Timothy F. Bresnahan and Manuel Trajtenberg. General purpose technologies ‘Engines of growth’? Journal of Econometrics, 1995. doi:10.1016/0304-4076(94)01598-t. https://doi.org/10.1016/0304-4076(94)01598-t
- Timothy F. Bresnahan, Erik Brynjolfsson, and Lorin M. Hitt. Information Technology, Workplace Organization, and the Demand for Skilled Labor: Firm-Level Evidence. The Quarterly Journal of Economics, 2002. doi:10.1162/003355302753399526. https://doi.org/10.1162/003355302753399526
- Erik Brynjolfsson, Daniel Joseph Rock, and Chad Syverson. The Productivity J-Curve: How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 2020. doi:10.1257/mac.20180386. https://doi.org/10.1257/mac.20180386
- Diego Comín and Bart Hobijn. An Exploration of Technology Diffusion. American Economic Review, 2010. doi:10.1257/aer.100.5.2031. https://doi.org/10.1257/aer.100.5.2031
- Ding. Technology and the Rise of Great Powers: How Diffusion Shapes Economic Competition. https://press.princeton.edu/books/paperback/9780691260341/technology-and-the-rise-of-great-powers, 2024. https://press.princeton.edu/books/paperback/9780691260341/technology-and-the-rise-of-great-powers
- Bonney et al. The Microstructure of AI Diffusion: Evidence from Firms, Business Functions, and Worker Tasks. https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html, 2026. https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html
- Annalisa Ferrando et al. Adoption and investment in AI across the euro area. Insights from harmonised firm-level data. SSRN Electronic Journal, 2026. doi:10.2866/6856108. https://doi.org/10.2866/6856108
- Yotzov et al. Firm Data on AI. Working Paper 2026-3, Federal Reserve Bank of Atlanta, 2026. URL https://doi.org/10.29338/wp2026-03. https://doi.org/10.29338/wp2026-03
- Pascual Restrepo. We Won't Be Missed: Work and Growth in the AGI World. Technical Report w34423, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34423. https://www.nber.org/papers/w34423
- Anton Korinek and Donghyun Suh. Scenarios for the Transition to AGI. arXiv:2403.12107, 2024. URL https://arxiv.org/abs/2403.12107. https://arxiv.org/abs/2403.12107
- Enrique Ide and Eduard Talamàs. Artificial Intelligence in the Knowledge Economy. Journal of Political Economy, 2025. doi:10.1086/737233. https://doi.org/10.1086/737233

</details>

---

[← 13. People prefer people](13-people-prefer-people.md) · [Contents](../README.md#contents) · [15. Demand is finite →](15-demand-is-finite.md)
