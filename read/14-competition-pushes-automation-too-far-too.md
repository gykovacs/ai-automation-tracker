# 14. Competition pushes automation too far, too fast

*Part VIII. What happens when everyone does it?*

> Some limits are invisible to any one firm and appear only when many automate at once.
> This part asks why competition can push automation further and faster than pays for firms as a group, what happens to the human work AI learns from, and what follows when many rely on the same few models and providers.

Each firm decides whether automation pays for itself, and that is where the last limit of this part lies.
Firms compete, and competition can push automation further and faster than is good for firms as a group: some of its costs fall on others, and a firm that holds back loses ground.
Automation can pay the firm and still not pay firms together.
A flood of cheap output does the same in markets for goods: each producer dilutes the market for all the others, and someone must sort what is left (*A flood of cheap output dilutes the market, and someone must sort it*).
One entry pulls the other way: the state, which lives largely on taxing work, prices one of these costs back, and so acts as a brake (*The state is funded by taxing work*).

**Entries**

- [Automating firms pass costs to other firms](#automating-firms-pass-costs-to-other-firms)
- [The state is funded by taxing work](#the-state-is-funded-by-taxing-work)
- [Competition forces the pace](#competition-forces-the-pace)
- [When both sides automate, the contest absorbs the gain](#when-both-sides-automate-the-contest-absorbs-the-gain)
- [A flood of cheap output dilutes the market, and someone must sort it](#a-flood-of-cheap-output-dilutes-the-market-and-someone-must-sort-it)

## Automating firms pass costs to other firms

*Source of the limit: structural.*

A firm that automates keeps the savings but passes some costs to others: lost demand when workers lose income, errors passed downstream, a thinner commons.
So firms may automate more, and keep less oversight, than is good for firms as a group. Automation then goes further than it should, through an externality among competing firms rather than a lack of capability, and it may be reversed later, at a cost, when the failures show or are regulated.
This entry covers the overshoot, not the state’s answer that prices one of these costs back.

**Example.** The curl project, offered bounties, paid by the Internet Bug Bounty project, for security bugs.
When AI-written reports flooded in, the share of reports confirmed as vulnerabilities fell from above 15% to below 5%, the maintainers spent their time debunking them, and in January 2026, for this and other reasons, the project ended its bounty ([Stenberg, 2026](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)).

In US commuting zones in 1990–2007, industrial robots cut local employment, and Acemoglu and Restrepo’s calibrated model attributes about two-thirds of the fall in labour demand to the contraction of local nontradable work, such as construction, retail and personal services, as those who lost work or pay spent less nearby.
That loss fell on other firms, not on the ones that bought the robots ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1086/705716)).

**Tests: what would show the limit giving way**

- **14.1a** · untested · checked 2026-12 — Across industries, firms’ automation rates do not exceed what a joint-profit benchmark predicts. In an empirical calibration of the demand externality, the gap is below 5% of displaced employment.
- **14.1b** · not met · checked 2026-12 — Regions where more firms automate show no extra demand loss beyond what each firm internalises. *Evidence:* On a proxy, an earlier technology: in US commuting zones in 1990–2007, robots cut local employment, about two-thirds of it through local nontradable work the adopters did not bear ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1086/705716)), as theory predicts ([Falk and Tsoukalas, 2026](https://arxiv.org/abs/2603.20617)). For AI before generative models, one standard deviation more exposure lowered local employment-to-population by 0.976 points in 2010–21, mostly in manufacturing and low-skill services ([Huang, 2024](https://doi.org/10.5089/9798400288555.001)), though the aggregate effect may be near zero ([Huang, 2025](https://yh2056.github.io/jmp/AI_Labor_Region.pdf)).

**Research so far.** The mechanism is now formal.
In a task-based model, each firm captures the full cost saving from automation but bears only part of the demand loss it causes.
Rational firms then automate beyond the joint optimum, and more competition and better AI can amplify the excess ([Falk and Tsoukalas, 2026](https://arxiv.org/abs/2603.20617)).
A model of AI as a “centripetal” technology suggests, in an extension it only sketches, that firms can over-adopt relative to joint profits because each ignores the industry-wide loss of differentiation ([Turegeldinova et al., 2025](https://arxiv.org/abs/2510.08337)).

There is no empirical estimate of the gap to the joint-profit benchmark, so the first criterion is untested.
The second is not met for an earlier automation technology, the industrial robots of the example ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1086/705716)).
For AI before generative models, across 722 US commuting zones in 2010–21, one standard deviation more exposure to AI-adopting firms lowered the local employment-to-population ratio by 0.976 points, with the losses mainly in manufacturing and in low-skill services such as retail and food (pp. 14–18) ([Huang, 2024](https://doi.org/10.5089/9798400288555.001)); the study does not split the loss between adopters and other firms.
The same author’s model of the whole economy puts the effect of one more adopter per thousand firms at between *-0.20* and *+0.15* points (p. 35) ([Huang, 2025](https://yh2056.github.io/jmp/AI_Labor_Region.pdf)), so the regional losses may be largely relative.
The strongest counter is that wage adjustment and new tasks have historically reabsorbed displaced workers, though [Falk and Tsoukalas (2026)](https://arxiv.org/abs/2603.20617) show that wage adjustment need not remove the excess; they also note that if reabsorption keeps pace, the externality may be too small to detect.

<details><summary>References (6)</summary>

- Stenberg. The end of the curl bug-bounty. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/, 2026. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Daron Acemoğlu and Pascual Restrepo. Robots and Jobs: Evidence from US Labor Markets. Journal of Political Economy, 2019. doi:10.1086/705716. https://doi.org/10.1086/705716
- Brett Hemenway Falk and Gerry Tsoukalas. The AI Layoff Trap. arXiv:2603.20617, 2026. URL https://arxiv.org/abs/2603.20617. https://arxiv.org/abs/2603.20617
- Yueling Huang. The Labor Market Impact of Artificial Intelligence: Evidence from US Regions. IMF Working Paper, 2024. doi:10.5089/9798400288555.001. https://doi.org/10.5089/9798400288555.001
- Huang. The Labor Market Impact of Artificial Intelligence: Local vs. Aggregate Effect. https://yh2056.github.io/jmp/AI\_Labor\_Region.pdf, 2025. URL https://yh2056.github.io/jmp/AI\_Labor\_Region.pdf. https://yh2056.github.io/jmp/AI_Labor_Region.pdf
- Aliya Turegeldinova et al. AI as a Centripetal Technology: Price Compression, Homogenization, and Entry. arXiv:2510.08337, 2025. URL https://arxiv.org/abs/2510.08337. https://arxiv.org/abs/2510.08337

</details>

## The state is funded by taxing work

*Source of the limit: institutional.*

In OECD countries personal income taxes and social security contributions supply about half of all tax revenue, most personal income tax is levied on wages, and the contributions pay for pensions, health care and unemployment insurance.
A firm that replaces a worker keeps the saving, while the state loses the tax on the wage; capital income, taxed more lightly and more mobile, does not make up the loss.
A state whose wage base shrinks will be pressed to tax capital, compute or automation itself, withdraw the reliefs that favour them, or move social insurance onto other bases, and such changes alter the terms of automation and can slow it.
The limit is small where automation raises output enough that taxes on profits and consumption grow with it, or where social insurance is already paid from broad taxes; then the state’s needs set the price of automation, not its extent.
This entry covers the correction, not the wider set of costs that firms pass on.

**Example.** South Korea had given firms a tax credit for investment in automation equipment since 2002.
From 2018 a new government, aiming at tax fairness between large and small firms, cut it from 5% to 3% of the cost for medium-sized firms and from 3% to 1% for large ones, keeping 7% for small firms; the press called it a robot tax.
Afterwards Korean industries installed 28% fewer robots than their Japanese counterparts, and affected firms invested less.
Their employment did not change significantly overall, though firms with easy access to finance hired more ([Holtmann et al., 2025](https://hdl.handle.net/10419/335022)).

Virginia, where data centres take a quarter of the electricity supply ([International Energy Agency, 2025](https://www.iea.org/reports/energy-and-ai)), levies from July 2026 to June 2028 1.1 cents on every kilowatt-hour a data centre consumes; up to \$600 million a year goes to the general fund and any excess is refunded to the operators ([Assembly, 2026](https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/)).
The governor called it the first statewide energy consumption tax on data centres in America, meant to make the industry pay its fair share ([Office of the Governor of Virginia, 2026](https://www.governor.virginia.gov/newsroom/news-releases/2026/june-releases/name-1119973-en.html)).
Neither measure was justified by lost tax on wages.

France has taken the other route, moving social insurance off wages.
In 2018 it abolished employees’ health contributions, 0.75% of gross pay, and their unemployment contributions, 2.4 points, together about €14 billion, and raised by 1.7 points the CSG, a levy on earnings, pensions and capital income alike; some 40% of pensioners paid more without compensation ([Vanlerenberghe, 2017](https://www.senat.fr/rap/l17-077-1/l17-077-13.html)).
In 2024 the CSG and related levies raised €163 billion, against €89 billion from the income tax proper ([OECD, 2026](https://www.oecd.org/en/publications/revenue-statistics-2026_a8a96038-en.html)).

**Tests: what would show the limit giving way**

- **14.2a** · untested · checked 2026-12 — By 2035 the OECD average share of tax revenue from personal income taxes, social security contributions and payroll taxes falls by five points or more from its 2024 level while tax revenue holds as a share of GDP, without new taxes on capital, compute or automation.
- **14.2b** · not met · checked 2026-12 — From 2024 to 2030, no G20 economy, at national or state level, adopts a tax aimed at automation, AI or compute, or withdraws a tax relief for automation. *Evidence:* Not met: from July 2026 Virginia taxes every kilowatt-hour its data centres consume, at 1.1 cents, expected to raise \$600 million a year ([Assembly, 2026](https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/)). No national government has taxed AI or compute; IMF staff advise against a specific tax on generative AI ([Brollo et al., 2024](https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639)), and South Korea’s cut in its automation credit came in 2018, before the window ([Holtmann et al., 2025](https://hdl.handle.net/10419/335022)).
- **14.2c** · not met · checked 2026-12 — Where a state raises the tax cost of automation, firms’ investment in automation does not fall measurably within three years relative to comparable firms or countries. *Evidence:* Not met in the one case measured: after South Korea cut its tax credit for automation in 2018, its industries installed 28% fewer robots than their Japanese counterparts and affected firms invested less, with no significant change in their employment overall ([Holtmann et al., 2025](https://hdl.handle.net/10419/335022)). One reform, studied in a working paper, so the evidence is thin.

**Research so far.** The base is large and has not yet shrunk.
In 2024 social security contributions supplied 25.7% of tax revenue across the OECD on average and personal income tax 24.0%, against 11.4% from corporate income tax and 20.4% from VAT; since 1965 social contributions have doubled from 4.5% to 9.0% of GDP (pp. 11, 20, 22–23) ([OECD, 2026](https://www.oecd.org/en/publications/revenue-statistics-2026_a8a96038-en.html)).
In the 29 countries that could split their personal income tax by source, wages were the largest source in every one, on average 6.0% of GDP out of 8.6%, while capital income yielded 0.5% (pp. 42, 44) ([OECD, 2025a](https://www.oecd.org/en/publications/revenue-statistics-2025_3a264267-en.html)).
For a single worker on the average wage, taxes and contributions took 34.9% of labour costs in 2024 (p. 15) ([OECD, 2025b](https://www.oecd.org/en/publications/taxing-wages-2025_b3a95829-en.html)).
Capital is taxed more lightly.
In advanced economies the average tax rate on capital income has fallen since the 1980s while that on labour has risen, a gap of almost ten points by 2018, and IMF staff warn that if AI lowers the labour share while capital is taxed less, revenue will fall just as social protection must be upgraded (pp. 15, 21) ([Brollo et al., 2024](https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639)).
In the United States effective taxes on labour are 25.5–33.5%, against 10% on software and equipment in the 2010s and 5% after the 2017 reform (pp. 233–234) ([Acemoğlu et al., 2020](https://doi.org/10.1353/eca.2020.0003)).
The tax code thus still pushes towards automation ([Acemoglu and Restrepo, 2019](https://www.nber.org/papers/w25682); [Acemoğlu and Restrepo, 2019](https://doi.org/10.1257/jep.33.2.3)).

The responses are argued but rarely enacted.
Acemoglu and his co-authors find that with taxes biased against labour, an automation tax of about 10% would raise welfare and employment (p. 234) ([Acemoğlu et al., 2020](https://doi.org/10.1353/eca.2020.0003)); Guerreiro and co-authors find a robot tax optimal only while routine workers who cannot retrain remain at work, 5.1% in the decade from 2018 and falling to zero once they retire (p. 4) ([Guerreiro et al., 2021](https://doi.org/10.1093/restud/rdab019)).
IMF staff advise against a specific tax on generative AI, because its assets are hard to define and easy to move abroad, and favour stronger taxes on capital income and excess profits; for the median country the tax treatment of software and hardware became more generous over 2017–22 (pp. 17, 20–22) ([Brollo et al., 2024](https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639)).
On 16 February 2017 the European Parliament adopted its resolution on robotics by 396 votes to 123, but rejected, by 328 to 286, the part calling for a debate on the sustainability of tax and social systems, including a possible basic income (pp. 15, 17, 19) ([Parliament, 2017](https://www.europarl.europa.eu/doceo/document/PV-8-2017-02-16-VOT_EN.pdf)).
In the United States a bill for an AI sovereign wealth fund, seeded by a one-time tax on large AI firms, and calls for an AI tax were still proposals in July 2026 ([Faivre and Cen, 2026](https://arxiv.org/abs/2607.02144)).

The counter-evidence is strong.
Revenues from work are still rising.
The OECD tax-to-GDP ratio reached a record 34.2% in 2025, with revenues from personal income tax and social contributions rising as a share of GDP in most countries (p. 10) ([OECD, 2026](https://www.oecd.org/en/publications/revenue-statistics-2026_a8a96038-en.html)), and between 2011 and 2023 income tax on wages rose as a share of GDP in 18 of 29 countries, though its share of income tax fell in 19 as capital income’s share rose (p. 46) ([OECD, 2025a](https://www.oecd.org/en/publications/revenue-statistics-2025_3a264267-en.html)).
Corporate income tax rose from 9.0% of revenue in 2010 to 12.0% in 2022 (p. 22) ([OECD, 2026](https://www.oecd.org/en/publications/revenue-statistics-2026_a8a96038-en.html)), and consumption taxes may carry the load.
Korinek and Lockwood argue that if AI displaces labour, consumption taxes can become the main source of revenue, and that taxes on compute or robots would distort investment until autonomous AI systems themselves absorb a growing share of resources (pp. 1, 15, 27–28) ([Korinek and Lockwood, 2026](https://www.nber.org/papers/w34873)).
How far from the criteria: the first is untested, since the base has so far grown; the second is not met, since Virginia taxes data centres’ power, though no national government has taxed AI, and Korea withdrew relief for automation before the window; the third is not met for the one case measured, Korea’s.

The state’s dependence on taxing work is a slow limit: it sets the terms on which automation is taxed rather than whether it happens, and so far the tax code favours automation more than it resists it.

<details><summary>References (16)</summary>

- Svea Holtmann et al. Investment Effects of a Quasi-Robot Tax: Evidence from South Korea. https://hdl.handle.net/10419/335022, 2025. URL https://hdl.handle.net/10419/335022. https://hdl.handle.net/10419/335022
- International Energy Agency. Energy and AI. https://www.iea.org/reports/energy-and-ai, 2025. https://www.iea.org/reports/energy-and-ai
- Virginia General Assembly. HB30 (Chapter 1), Item 3-5.24: Data Center Electricity Consumption Tax. https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/, 2026. URL https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/. https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/
- Office of the Governor of Virginia. Governor Spanberger Statement on Passage of Virginia's Budget. https://www.governor.virginia.gov/newsroom/news-releases/2026/june-releases/name-1119973-en.html, 2026. URL https://www.governor.virginia.gov/newsroom/news-releases/2026/june-releases/name-1119973-en.html. https://www.governor.virginia.gov/newsroom/news-releases/2026/june-releases/name-1119973-en.html
- Jean-Marie Vanlerenberghe. Projet de loi de financement de la sécurité sociale pour 2018: exposé général (Rapport n° 77 (2017-2018), tome I). https://www.senat.fr/rap/l17-077-1/l17-077-13.html, 2017. URL https://www.senat.fr/rap/l17-077-1/l17-077-13.html. https://www.senat.fr/rap/l17-077-1/l17-077-13.html
- OECD. Revenue Statistics 2026. https://www.oecd.org/en/publications/revenue-statistics-2026\_a8a96038-en.html, 2026. URL https://www.oecd.org/en/publications/revenue-statistics-2026\_a8a96038-en.html. https://www.oecd.org/en/publications/revenue-statistics-2026_a8a96038-en.html
- Fernanda Brollo et al. Broadening the Gains from Generative AI: The Role of Fiscal Policies. https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639, 2024. URL https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639. https://www.imf.org/en/Publications/Staff-Discussion-Notes/Issues/2024/06/11/Broadening-the-Gains-from-Generative-AI-The-Role-of-Fiscal-Policies-549639
- OECD. Revenue Statistics 2025. https://www.oecd.org/en/publications/revenue-statistics-2025\_3a264267-en.html, 2025a. URL https://www.oecd.org/en/publications/revenue-statistics-2025\_3a264267-en.html. https://www.oecd.org/en/publications/revenue-statistics-2025_3a264267-en.html
- OECD. Taxing Wages 2025. https://www.oecd.org/en/publications/taxing-wages-2025\_b3a95829-en.html, 2025b. URL https://www.oecd.org/en/publications/taxing-wages-2025\_b3a95829-en.html. https://www.oecd.org/en/publications/taxing-wages-2025_b3a95829-en.html
- Daron Acemoğlu, Andrea Manera, and Pascual Restrepo. Does the US Tax Code Favor Automation? Brookings Papers on Economic Activity, 2020. doi:10.1353/eca.2020.0003. https://doi.org/10.1353/eca.2020.0003
- Acemoglu and Restrepo. The Wrong Kind of AI? Artificial Intelligence and the Future of Labor Demand. Technical Report w25682, National Bureau of Economic Research, 2019. URL https://www.nber.org/papers/w25682. https://www.nber.org/papers/w25682
- Daron Acemoğlu and Pascual Restrepo. Automation and New Tasks: How Technology Displaces and Reinstates Labor. The Journal of Economic Perspectives, 2019. doi:10.1257/jep.33.2.3. https://doi.org/10.1257/jep.33.2.3
- Joao Guerreiro, Sérgio Rebelo, and Pedro Teles. Should Robots Be Taxed? The Review of Economic Studies, 2021. doi:10.1093/restud/rdab019. https://doi.org/10.1093/restud/rdab019
- European Parliament. Minutes of the sitting of 16 February 2017: Results of votes (P8\_PV(2017)02-16(VOT)). https://www.europarl.europa.eu/doceo/document/PV-8-2017-02-16-VOT\_EN.pdf, 2017. URL https://www.europarl.europa.eu/doceo/document/PV-8-2017-02-16-VOT\_EN.pdf. https://www.europarl.europa.eu/doceo/document/PV-8-2017-02-16-VOT_EN.pdf
- Juliette Faivre and Sarah H. Cen. Taxing Artificial Intelligence. arXiv:2607.02144, 2026. URL https://arxiv.org/abs/2607.02144. https://arxiv.org/abs/2607.02144
- Korinek and Lockwood. Public Finance in the Age of AI: A Primer. NBER Working Paper w34873, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34873. https://www.nber.org/papers/w34873

</details>

## Competition forces the pace

*Source of the limit: structural.*

Even without costs falling on others, a firm that holds back can lose ground while rivals automate, so firms may automate before AI does the work well.
When everyone expects AI to take over, waiting also looks costly, and automation follows expectations as well as evidence.
Whether firms actually automate where AI performs worse is not yet measured.
Where they do, the limits do not stop automation; they show up later as errors, rework and quality problems.

**Example.** In February 2024 Klarna announced that its AI assistant did the work of 700 customer-service agents and matched them on customer satisfaction.
In May 2025 its chief executive said that AI chatbots, though cheaper than staff, had given lower-quality service, and that Klarna was hiring people again so that customers could always reach a human ([Klarna, 2024](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/); [Shibu, 2025](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396)).
Both are the company’s statements, not measured outcomes.

In a survey of more than 1,000 executives worldwide, reported by the *Harvard Business Review* in January 2026, 60% of the organisations that had cut staff for reasons tied to AI had done so in anticipation of its future effect, and only 2% had made large cuts tied to AI actually in use ([Noor, 2026](https://doi.org/10.2139/ssrn.6523802)).
The cuts ran ahead of the evidence.

**Tests: what would show the limit giving way**

- **14.3a** · untested · checked 2026-12 — Firms under stronger competitive pressure do not automate tasks where AI performs measurably worse than people. Test: compare automation timing with task-level AI performance, such as GDPval win rates by occupation.
- **14.3b** · untested · checked 2026-12 — Reversals of AI-driven cuts (rehiring for the same roles within two years) stay below 5% of AI-attributed layoffs in administrative data.

**Research so far.** Untested in peer-reviewed work.
Theory predicts a race driven by the demand externality ([Falk and Tsoukalas, 2026](https://arxiv.org/abs/2603.20617)), though not one in which AI performs worse than people, and practices spread beyond the evidence ([Abrahamson, 1991](https://doi.org/10.2307/258919)).
Some layoffs attributed to AI appear, in documented cases, to have other causes ([Noor, 2026](https://doi.org/10.2139/ssrn.6523802)).
No peer-reviewed or administrative measure of rehiring after AI-driven cuts has been found.
GDPval shows the best model matching or beating experts in nearly half the tasks, 47.6% ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)), so on the other tasks of this subset, which are precisely specified and one-shot, the experts’ work was preferred.
OpenAI has since reported higher figures for newer models, the lab’s own ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)).

The gap to the criterion is unknown.
The strongest counter is that firms automate where AI already performs well: GDPval-type parity on nearly half of tasks (47.6% won or tied) gives room for automation without a race.
The example cuts both ways: Klarna’s reversal came about fifteen months after its announcement, and from the firm itself, which suggests that such errors can be corrected quickly; how much they cost is not reported.

<details><summary>References (7)</summary>

- Klarna. Klarna AI assistant handles two-thirds of customer service chats in its first month. https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/, 2024. https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/
- Shibu. Klarna is hiring customer service agents after AI couldn't cut it. https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396, 2025. https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396
- Jaafar Noor. AI Washing: How Firms Use Artificial Intelligence Narratives to Mask Offshoring, Recessionary Cost-Cutting, and Post-Pandemic Restructuring. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.6523802. https://doi.org/10.2139/ssrn.6523802
- Brett Hemenway Falk and Gerry Tsoukalas. The AI Layoff Trap. arXiv:2603.20617, 2026. URL https://arxiv.org/abs/2603.20617. https://arxiv.org/abs/2603.20617
- Eric Abrahamson. Managerial Fads and Fashions: The Diffusion and Rejection of Innovations. Academy of Management Review, 1991. doi:10.2307/258919. https://doi.org/10.2307/258919
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- OpenAI. Introducing GPT-5.2. https://openai.com/index/introducing-gpt-5-2/, 2025. URL https://openai.com/index/introducing-gpt-5-2/. https://openai.com/index/introducing-gpt-5-2/

</details>

## When both sides automate, the contest absorbs the gain

*Source of the limit: structural.*

Where AI serves both sides of a contest, such as applicants and screeners, fraudsters and banks, spammers and filters, or opposing litigants, each side’s gain is met by the other’s.
Volume rises, each item says less, and the final judgement between them falls back to people.
The gain to all of them together is then smaller than either side’s gain at its own task, and it can be negative.
This entry is not about one side’s output losing its signal but about what follows, when the other side answers with tools or screening of its own and both spend more to stand still.
The limit is structural because both sides buy the same capability, so a better model does not end it.
It gives way where defence outruns attack, or where AI on one side makes the other side’s judgement easier rather than harder.

**Example.** In US federal civil courts, self-represented cases had stayed near 11% of non-prisoner filings for two decades; they rose to 16.8% in fiscal 2025.
In a random sample of complaints, the share flagged as containing AI-written text rose from 1.0% in 2023 to 18.0% in early 2026.
The cases resolve no faster, and by mid-2025 docket entries per case in the first 180 days were up 38% for self-represented litigants and 23% for represented ones, which the authors read as the start of an arms race between litigants that absorbs judges’ attention.
Federal judges may not use AI to draft opinions, so the judgement stays with them.
The study is descriptive and does not claim that AI caused the rise ([Shah and Levy, 2026](https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf)).

In malicious email detected by one security firm, at least 51% of spam and 14% of business email compromise attacks were written by language models by April 2025.
Many were reworded variants of a single message, apparently to slip past filters that look for the same email sent in volume; whether they fool more people is not known ([Hao et al., 2025](https://doi.org/10.1145/3730567.3732922)).
In hiring, firms answered AI-written applications with harder screening, and the share of hires that came through online applications fell from 72% to 59% after 2023, as firms went back to referrals and recruiters ([Ramani and Zhang, 2026](https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view)).

**Tests: what would show the limit giving way**

- **14.4a** · not met · checked 2026-12 — By 2028, the share of entry-level hires made through online applications, and the difficulty and length of interviews, return to their 2022 levels while applicants write with AI. *Evidence:* Since 2023 the share of hires from online applications has fallen from 72% to 59%, and in entry-level roles more exposed to AI-written applications, firms screened harder, by 0.28 standard deviations by 2026 ([Ramani and Zhang, 2026](https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view)).
- **14.4b** · partly met · checked 2026-12 — By 2027, payment-fraud losses as a share of transaction value fall below their 2022 level, for scams that trick customers into paying as well as for card fraud, while criminals use AI. *Evidence:* Card fraud fell to 5.7p per £100 of UK card spending in 2025, from 6.0p in 2022, and card fraud rates fell in Europe from 2023 to 2024; but UK losses to scams in which customers authorise the payment rose 19% in 2025, and European fraud rates for credit transfers rose ([Finance, 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf); [Authority, 2025](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf)).
- **14.4c** · not met · checked 2026-12 — In US federal civil courts, docket entries per case in the first 180 days stay within 10% of their pre-2023 level through 2027 as AI-assisted filing spreads. *Evidence:* By mid-2025 docket entries per case were up 38% for self-represented litigants and 23% for represented ones, and judges may not use AI to draft opinions ([Shah and Levy, 2026](https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf)).

**Research so far.** The idea is old.
When rivals spend to win a prize, much of the prize can go on the contest ([Tullock, 1980](https://doi.org/10.1007/978-0-387-09705-4_7)); a signal both types can afford stops separating them ([Spence, 1973](https://doi.org/10.2307/1882010)); and in high-frequency trading, speed bought on all sides raised investment without making the market better ([Budish et al., 2015](https://doi.org/10.1093/qje/qjv027)).
A model of hiring applies this to AI.
When applicants’ AI erodes the signal in applications, a firm cannot simply discount it, as in older models of signal-jamming; it must pay for deeper screening, so it opens fewer vacancies, and if hiring falls, the welfare of both firms and workers falls (pp. 7, 17) ([Ramani and Zhang, 2026](https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view)).
On data from nearly 10,000 firms, the same study finds that nearly 40% of new text on LinkedIn profiles is now written by AI, and that firms rely more on recruiters, referrals, experience and harder interviews (pp. 1–4).
The adjustment is human: the number of human interview rounds did not rise, but interviews grew harder and more candidates came through traditional channels (p. 32).
The first test is not met to date.

In courts, the record is descriptive.
Self-represented filings rose from about 11% to 16.8% of non-prisoner federal civil cases in fiscal 2025, concentrated in case types built on formulaic documents (pp. 1, 3–4); durations are unchanged (p. 21), and the mix of outcomes is about the same, with judicial dismissals around 60% before and 63% after (pp. 25–26) ([Shah and Levy, 2026](https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf)).
The authors see two ways the load may grow: litigants answering each other’s filings with more of their own, and agencies sued with AI-drafted filings that cannot scale their responses; they note that the supply of judges is fixed by Congress and that policy bars judges from using AI to draft (pp. 29, 32–33).
The third test is not met.
Email shows the same pattern of rising volume and variation: at least 51% of spam was LLM-written by April 2025, with the authors’ most precise detector, and much of it reworded to evade volume filters; the study leaves open whether this raised harm (pp. 1–2, 6) ([Hao et al., 2025](https://doi.org/10.1145/3730567.3732922)).
The same applies to the curl bug bounty, which its maintainers ended in January 2026 after AI-written reports flooded in and the share confirmed as vulnerabilities fell from above 15% to below 5% ([Stenberg, 2026](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)).

The counter-evidence is strong where the defence has a hard signal.
In the UK, unauthorised fraud cases rose 11% in 2025 to 3.8 million while their losses fell 5%, and card fraud cases were 44% above 2018 while losses were 11% lower; banks stopped 70p of every £1 of attempted unauthorised fraud, and the card fraud-to-turnover ratio fell from 0.084% in 2016 to 0.057% in 2025 (pp. 14–15, 21–23) ([Finance, 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf)).
In Europe, fraud stayed at about 0.002% of payment value in 2022–24; from 2023 to 2024 fraud rates fell for cards and rose for credit transfers, where manipulating the payer accounts for more than half of fraud by value, and the regulators credit strong customer authentication and chip cards, not AI (pp. 6–7, 10–11) ([Authority, 2025](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf)).
Where the attack works through the person, the defence is losing: UK losses to authorised push-payment scams, in which customers are tricked into paying, rose 19% in 2025, to £576 million.
A vendor’s contribution to the same report says that criminals use AI to personalise and automate such attacks and that their innovation “frequently outpaces” the sector’s, but also that prevented losses are outpacing criminal gains; these are views, not measurements (pp. 11–14) ([Finance, 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf)).
Hence the second test is met only in part.
AI on the screening side can also improve matching.
In a field experiment with 70,884 applications, applicants interviewed by an AI voice agent were 12% more likely to receive an offer and 18% more likely to start the job, with no fall in productivity; human recruiters still made the decision (pp. 1, 3) ([Jabarian and Henkel, 2026](https://arxiv.org/abs/2607.28222)).
In an earlier experiment, writing help on résumés raised hires by 8% with no fall in employer satisfaction, suggesting that clearer applications can help employers rather than mislead them (p. 1) ([van Inwegen et al., 2023](https://arxiv.org/abs/2301.08083)); it predates language models, and only one side used the tool.
And cheaper filing may be a gain in itself, if more people with valid claims reach a court.
So the gains need not cancel: they cancel where the defence has nothing but the attacker’s own output to go on, and hold where it can add a signal the attacker cannot produce.

<details><summary>References (11)</summary>

- Shah and Levy. Access to Justice in the Age of AI: Evidence from U.S. Federal Courts. https://avshah1.github.io/assets/pdf/papers/pro-se/Pro\_Se\_Automation.pdf, 2026. URL https://avshah1.github.io/assets/pdf/papers/pro-se/Pro\_Se\_Automation.pdf. https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf
- Wei Hao et al. Do Spammers Dream of Electric Sheep? Characterizing the Prevalence of LLM-Generated Malicious Emails. ACM Internet Measurement Conference (IMC), 2025. doi:10.1145/3730567.3732922. https://doi.org/10.1145/3730567.3732922
- Ramani and Zhang. Adversarial Hiring. https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view, 2026. URL https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view. https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view
- UK Finance. Annual Fraud Report 2026. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf, 2026. URL https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf
- European Banking Authority. 2025 Report on Payment Fraud (EBA/REP/2025/40). https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf, 2025. URL https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf. https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf
- Tullock. Efficient Rent Seeking. 1980. doi:10.1007/978-0-387-09705-4\_7. https://doi.org/10.1007/978-0-387-09705-4_7
- Michael Spence. Job Market Signaling. The Quarterly Journal of Economics, 1973. doi:10.2307/1882010. https://doi.org/10.2307/1882010
- Eric B. Budish, Peter C. Cramton, and John J. Shim. The High-Frequency Trading Arms Race: Frequent Batch Auctions as a Market Design Response. The Quarterly Journal of Economics, 2015. doi:10.1093/qje/qjv027. https://doi.org/10.1093/qje/qjv027
- Stenberg. The end of the curl bug-bounty. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/, 2026. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Brian Jabarian and Luca Henkel. Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews. arXiv:2607.28222, 2026. URL https://arxiv.org/abs/2607.28222. https://arxiv.org/abs/2607.28222
- Emma van Inwegen, Zanele Munyikwa, and John J. Horton. Algorithmic Writing Assistance on Jobseekers' Resumes Increases Hires. arXiv:2301.08083, 2023. URL https://arxiv.org/abs/2301.08083. https://arxiv.org/abs/2301.08083

</details>

## A flood of cheap output dilutes the market, and someone must sort it

*Source of the limit: market.*

When anyone can make a book, an image, a song or an app, supply grows far faster than demand, and each producer floods the market for all the others.
Buyers often cannot tell what they are buying until they have bought it, and their doubts change little: the market does not sort by quality on its own.
Two things follow.
Human work exposed to the flood earns less attention and less money, whatever its quality; and sorting, by labels, filters, upload limits and curation, becomes work that someone has to do and answer for.
Where buyers can try before they buy, or a trusted seller already filters, the limit is small.
The limit is not that people refuse AI-made goods: the evidence so far is that they buy them.
This entry is about the market as a whole, not about one receiver losing a signal of quality or about the time people have to choose.

**Example.** In a random sample of 14,419 self-published genre-fiction ebooks on Amazon, released between January 2023 and March 2026, the catalogue grew 38.3-fold while quarterly sales grew 7.3-fold (p. 3).
Books in which a detector found substantial AI text made up 20% of the books but earned 12.1% of sales.
Yet their share of sales rose from near zero in early 2023 to about 20% by mid-2026, and among new entrants to the top 25 of their genre it rose from near zero to 31% (p. 3).
Revenue per book with no AI text fell in seven of eight genres (p. 3).
None of the books disclosed AI use (p. 1).
The authors read this as a market reshaped “through scale rather than quality” (p. 1), and they call their comparisons associational (p. 11) ([Chakrabarty et al., 2026](https://arxiv.org/abs/2607.20349)).

Illustration shows the same pressure with a cleaner comparison.
After the NovelAI image generator launched in October 2022, illustrators on Pixiv who did not use AI uploaded about 10% less than comic artists, whose work AI could not yet imitate, and the bookmarks their work drew fell by 28.5% to 32.4% (pp. 16, 20).
Commercial creators, those whose posts link to paid channels, cut uploads most, by 14.3% against 9.4% for the rest (p. 17) ([Kim et al., 2026](https://www.nber.org/papers/w34733)).

**Tests: what would show the limit giving way**

- **14.5a** · not met · checked 2026-12 — After a flood of AI output, attention or revenue per human-made work in the exposed segment falls no more than in comparable unexposed segments. ([Kim et al., 2026](https://www.nber.org/papers/w34733); [Chakrabarty et al., 2026](https://arxiv.org/abs/2607.20349))
- **14.5b** · partly met · checked 2026-12 — † A platform sorts a flood of AI output automatically, without self-reported labels, user reports or limits set by people, and overall engagement does not fall. ([Shi et al., 2026](https://arxiv.org/abs/2604.01690); [Kim et al., 2026](https://www.nber.org/papers/w34733))
- **14.5c** · not met · checked 2026-12 — Buyers sort a flooded market themselves: work they suspect is AI-made loses sales or rank against comparable work, without platform filtering. ([Dibia, 2026](https://arxiv.org/abs/2609.33950))
- **14.5d** · untested · checked 2026-12 — After a flood, the share of sales or attention going to established or verified producers does not rise.

**Research so far.** The evidence shows dilution, not rejection.
AI-made goods sell: the 15 best-selling books with substantial AI text each earned more than \$220,000, the top one \$643,000 (p. 7), and the market’s growth outpaced its sales, so revenue per book fell ([Chakrabarty et al., 2026](https://arxiv.org/abs/2607.20349)).
On Pixiv, AI-made illustrations drew more bookmarks on average than human ones, 50.73 against 29.33 a month (p. 11), while the human illustrators exposed to them lost attention and posted less; the bottom half of creators by output posted 7% more, a result the authors call speculative (pp. 18–19) ([Kim et al., 2026](https://www.nber.org/papers/w34733)).
On Kuaishou, viewers preferred human videos one for one (a valid-view rate lower by 0.076 for AI videos, pp. 4–5), but creators using the AI tool posted more and reached comparable total views, and it was the platform’s recommender, not viewers’ judgement of quality, that held the AI videos back ([Shi et al., 2026](https://arxiv.org/abs/2604.01690)).

Buyers’ own doubts sort little.
Among Amazon bestsellers, suspicion of AI authorship was rare, often a loose word for formulaic writing, and cost the suspected books nothing in rank; the author concludes that a marketplace where such concerns carry no positional consequence “has no mechanism by which those concerns correct anything” (p. 11) ([Dibia, 2026](https://arxiv.org/abs/2609.33950)).
So far, the sorting falls to platforms: labels that rest on self-report and user reports, detectors, upload limits and recommenders tuned by people.

The strongest counter is that this sorting may itself be automated, as Kuaishou’s recommender suggests, and that buyers gain variety and lower prices; the book study calls the net effect on welfare unclear (p. 10) ([Chakrabarty et al., 2026](https://arxiv.org/abs/2607.20349)).
Whether value moves to producers who answer for quality, as models of such markets predict when an outcome warranty is on offer ([Bauer, 2026](https://arxiv.org/abs/2607.26327)), is untested: on Pixiv the best-known creators were hit hardest, not shielded.
The entry’s claim therefore rests on the first two tests: a flood dilutes the returns to human work, and someone must sort it.

<details><summary>References (5)</summary>

- Tuhin Chakrabarty et al. Generative AI floods and dilutes the market for books. arXiv:2607.20349, 2026. URL https://arxiv.org/abs/2607.20349. https://arxiv.org/abs/2607.20349
- Sueyoul Kim, Ginger Zhe Jin, and Eungik Lee. Does Generative AI Crowd Out Human Creators? Evidence from Pixiv. NBER Working Paper w34733, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34733. https://www.nber.org/papers/w34733
- Tianhao Shi et al. Scale over Preference: The Impact of AI-Generated Content on Online Content Ecology. arXiv:2604.01690, 2026. URL https://arxiv.org/abs/2604.01690. https://arxiv.org/abs/2604.01690
- Victor Dibia. "Is This Book AI-Generated?" How Authorship Suspicion Manifests in Marketplace Reviews. arXiv:2609.33950, 2026. URL https://arxiv.org/abs/2609.33950. https://arxiv.org/abs/2609.33950
- Andreas Bauer. The Last Costly Signal: How Generative AI Collapses Competence Signaling and Why Liability Sustains Markets for Expert Services. arXiv:2607.26327, 2026. URL https://arxiv.org/abs/2607.26327. https://arxiv.org/abs/2607.26327

</details>

## Where the chapter stands

Of the fourteen tests, five are untested, seven are not met and two are met in part.
The regional test is not met for industrial robots, whose local demand losses spilled over to nontradable work ([Acemoğlu and Restrepo, 2019](https://doi.org/10.1086/705716)).
Competition can force automation faster than its costs are known, while some of those costs fall on others, among them the state, which lives largely on taxing work.
The state answers back: Virginia began taxing data centres’ power in 2026 ([Assembly, 2026](https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/)), and South Korea’s cut in its automation credit slowed robot investment ([Holtmann et al., 2025](https://hdl.handle.net/10419/335022)), so those two tests are not met.
Where AI serves both sides of a contest, the gains can cancel: in hiring and in federal courts the extra volume has so far been met by more human screening and more docket activity, not by AI, so those two tests are not met ([Ramani and Zhang, 2026](https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view); [Shah and Levy, 2026](https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf)).
Payment fraud is the counter-case, met in part: card fraud rates fell while cases rose, where banks hold signals the attacker cannot fake, but losses to scams that work through the customer rose ([Finance, 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf)).
A flood of cheap output is the same externality in markets for goods: books with AI text took a growing share of Amazon’s sales while revenue per book fell ([Chakrabarty et al., 2026](https://arxiv.org/abs/2607.20349)), and human illustrators exposed to AI images lost attention and posted less ([Kim et al., 2026](https://www.nber.org/papers/w34733)), so that test is not met; buyers’ own suspicion moved no rank ([Dibia, 2026](https://arxiv.org/abs/2609.33950)), and the sorting falls so far to platforms, partly automated ([Shi et al., 2026](https://arxiv.org/abs/2604.01690)).
The strongest counter is that firms automate first where AI already performs well, and that so far the tax code favours automation more than it resists it.

<details><summary>References (10)</summary>

- Daron Acemoğlu and Pascual Restrepo. Robots and Jobs: Evidence from US Labor Markets. Journal of Political Economy, 2019. doi:10.1086/705716. https://doi.org/10.1086/705716
- Virginia General Assembly. HB30 (Chapter 1), Item 3-5.24: Data Center Electricity Consumption Tax. https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/, 2026. URL https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/. https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/
- Svea Holtmann et al. Investment Effects of a Quasi-Robot Tax: Evidence from South Korea. https://hdl.handle.net/10419/335022, 2025. URL https://hdl.handle.net/10419/335022. https://hdl.handle.net/10419/335022
- Ramani and Zhang. Adversarial Hiring. https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view, 2026. URL https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view. https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view
- Shah and Levy. Access to Justice in the Age of AI: Evidence from U.S. Federal Courts. https://avshah1.github.io/assets/pdf/papers/pro-se/Pro\_Se\_Automation.pdf, 2026. URL https://avshah1.github.io/assets/pdf/papers/pro-se/Pro\_Se\_Automation.pdf. https://avshah1.github.io/assets/pdf/papers/pro-se/Pro_Se_Automation.pdf
- UK Finance. Annual Fraud Report 2026. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf, 2026. URL https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf
- Tuhin Chakrabarty et al. Generative AI floods and dilutes the market for books. arXiv:2607.20349, 2026. URL https://arxiv.org/abs/2607.20349. https://arxiv.org/abs/2607.20349
- Sueyoul Kim, Ginger Zhe Jin, and Eungik Lee. Does Generative AI Crowd Out Human Creators? Evidence from Pixiv. NBER Working Paper w34733, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34733. https://www.nber.org/papers/w34733
- Victor Dibia. "Is This Book AI-Generated?" How Authorship Suspicion Manifests in Marketplace Reviews. arXiv:2609.33950, 2026. URL https://arxiv.org/abs/2609.33950. https://arxiv.org/abs/2609.33950
- Tianhao Shi et al. Scale over Preference: The Impact of AI-Generated Content on Online Content Ecology. arXiv:2604.01690, 2026. URL https://arxiv.org/abs/2604.01690. https://arxiv.org/abs/2604.01690

</details>

## Where the ideas come from

Over-automation through a demand externality is modelled by [Falk and Tsoukalas (2026)](https://arxiv.org/abs/2603.20617).
That AI is being steered towards the wrong kind of automation, replacing people instead of creating new tasks for them, is argued by [Acemoglu and Restrepo (2019)](https://www.nber.org/papers/w25682).
Races to adopt a new technology are a classic of industrial organisation ([Fudenberg and Tirole, 1985](https://doi.org/10.2307/2297660)).
Automation just good enough to be adopted but not much more productive than the people it replaces is their “so-so automation”; they add that tax codes that subsidise capital and tax labour push firms towards automation ([Acemoglu and Restrepo, 2019](https://www.nber.org/papers/w25682)).
A race to automate driven by competition, when AI performs *worse* than people, appears to be open.
Red Queen competition, in which gains are competed away, is documented in organisational evolution ([Barnett and Hansen, 1996](https://doi.org/10.1002/smj.4250171010); [Derfus et al., 2008](https://doi.org/10.5465/amj.2008.30708624)); in the resource-based view, a technology every firm can buy is no source of lasting advantage ([Mata et al., 1995](https://doi.org/10.2307/249630)), and competition for scarce AI talent raises its price ([Akcigit et al., 2026](https://www.nber.org/papers/w34964)) (Chapter [21](21-what-being-needed-is-worth.md)).
That cheap artefacts pool good and bad sellers, and that only a costly guarantee such as an outcome warranty separates them again, is modelled by [Bauer (2026)](https://arxiv.org/abs/2607.26327).

<details><summary>References (8)</summary>

- Drew Fudenberg and Jean Tirole. Preemption and Rent Equalization in the Adoption of New Technology. The Review of Economic Studies, 1985. doi:10.2307/2297660. https://doi.org/10.2307/2297660
- Acemoglu and Restrepo. The Wrong Kind of AI? Artificial Intelligence and the Future of Labor Demand. Technical Report w25682, National Bureau of Economic Research, 2019. URL https://www.nber.org/papers/w25682. https://www.nber.org/papers/w25682
- William P. Barnett and Morten T. Hansen. The red queen in organizational evolution. Strategic Management Journal, 1996. doi:10.1002/smj.4250171010. https://doi.org/10.1002/smj.4250171010
- Pamela J. Derfus et al. The Red Queen Effect: Competitive Actions And Firm Performance. Academy of Management Journal, 2008. doi:10.5465/amj.2008.30708624. https://doi.org/10.5465/amj.2008.30708624
- Francisco J. Mata, William L. Fuerst, and Jay Bryan Barney. Information Technology and Sustained Competitive Advantage: A Resource-Based Analysis. MIS Quarterly, 1995. doi:10.2307/249630. https://doi.org/10.2307/249630
- Akcigit et al. Attention (And Money) Is All You Need: Why Universities Are Struggling to Keep AI Talent. Technical Report w34964, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34964. https://www.nber.org/papers/w34964
- Brett Hemenway Falk and Gerry Tsoukalas. The AI Layoff Trap. arXiv:2603.20617, 2026. URL https://arxiv.org/abs/2603.20617. https://arxiv.org/abs/2603.20617
- Andreas Bauer. The Last Costly Signal: How Generative AI Collapses Competence Signaling and Why Liability Sustains Markets for Expert Services. arXiv:2607.26327, 2026. URL https://arxiv.org/abs/2607.26327. https://arxiv.org/abs/2607.26327

</details>

---

[← 13. Demand is finite](13-demand-is-finite.md) · [Contents](../README.md#contents) · [15. Human work is AI's raw material →](15-human-work-is-ai-s-raw.md)
