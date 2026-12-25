# 18. Dependence on a few providers needs a fallback

*Part VI. Worth it?*

Correlated failure is one risk of relying on a few models; relying on a few firms is another.
Firms that build on AI depend on a few providers, whose prices, terms and survival they do not control, and whose own business may not last.
So a firm whose work runs on AI needs a fallback: another model first, and in the end people who still know the work well enough to judge what they buy and to do it themselves.

**Entries**

- [Dependence on AI needs a fallback](#dependence-on-ai-needs-a-fallback)
- [A firm must know more than it buys](#a-firm-must-know-more-than-it-buys)

## Dependence on AI needs a fallback

*Source of the limit: structural.*

A firm that cannot run without its AI is exposed to everything that can stop it: an outage, a provider that changes prices or terms or withdraws a model, a provider whose debt-financed build-out fails when expectations fall, an export rule that bars the model in one country.
The first fallback is another model, and in 2026 open-weight models trailed the frontier by only a few months.
Where no permitted model is good enough, or the work must go on when all of them stop, the fallback is people who can still do the work and keep it in practice.
Regulators already require such fallbacks in finance and aviation.

**Example.** In June 2025 Anthropic cut nearly all of the coding-tool firm Windsurf’s first-party capacity for its Claude 3.x models with less than five days’ notice, after reports that a rival was buying Windsurf.
Windsurf had to find other inference providers for those models at short notice, and for the newer Claude 4 models it could offer only a costlier option in which users brought their own Anthropic keys ([TechCrunch, 2025](https://techcrunch.com/2025/06/03/windsurf-says-anthropic-is-limiting-its-direct-access-to-claude-ai-models)).

**Tests: what would show the limit giving way**

- **18.1a** · not met · checked 2026-12 — † An open-weight model is within 3 months of the frontier on agentic benchmarks, and firms switch providers within a week with less than 5% loss in task acceptance. *Evidence:* Open-weight models trail the frontier by about four months on Epoch’s capability index ([Edwards and Emberson, 2026](https://epoch.ai/data-insights/open-closed-eci-gap)) and by four to seven months on agentic cyber ranges ([UK AI Security Institute, 2026](https://aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber)), above the three-month threshold. In early 2025 they caught up on one benchmark within about three months, yet closed models still took about 80% of tokens on one platform ([Nagle and Yue, 2025](https://doi.org/10.2139/ssrn.5767103)); switching within a week with under 5% loss has not been measured.
- **18.1b** · untested · checked 2026-12 — A firm runs its AI-dependent critical services through a full outage of its primary provider (24 hours or more) on a second model, with no manual fallback.

**Research so far.** Outages: on 19–20 October 2025, a race condition in DynamoDB DNS automation disrupted services in AWS’s N. Virginia (us-east-1) region for about 14.5 hours, with DynamoDB itself failing for about three hours ([Amazon Web Services, 2025](https://aws.amazon.com/message/101925/)).
On 3 September 2026 ChatGPT, Claude and Grok failed at the same time, possibly through a shared dependency on one cloud region, and users who switched to the services still running added to their load ([Computing, 2026](https://www.computing.co.uk/news/2026/azure-failure-likely-brought-down-chatgpt-claude-and-grok)).
So a second model is not always an independent fallback.
In the market fall of late 2026, news summaries of Bloomberg and Reuters data reported record costs of insuring the debt of Oracle, Alphabet and CoreWeave ([Bloomberg News, 2026](https://aiweekly.co/alerts/coreweave-five-year-cds-blows-out-to-1233bp-as-ai-credit-trade-cracks-oracle); [Reuters, 2026](https://stockanalysis.com/news/ai-debt-insurance-costs-hit-records/)); spreads of the model labs themselves cannot yet be observed.

Providers and lock-in: since January 2026, the best open-weight models trail closed frontier models by about four months on Epoch’s capability index ([Edwards and Emberson, 2026](https://epoch.ai/data-insights/open-closed-eci-gap)).
On cyber tasks, the UK AISI finds a lag of 4 to 7 months, down from 6 to 10 months in 2025 ([UK AI Security Institute, 2026](https://aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber)).
UK financial regulators are bringing AI into existing operational-resilience rules rather than writing new ones, and a proposed framework adds substitutability tiers and an explicit fallback doctrine ([Shelby, 2026](https://arxiv.org/abs/2607.07359)).

Borders: in January 2026, the US moved licences for H200-class chips to China from a presumption of denial to case-by-case review, under supply certifications and a cap under which shipments of a product to China and Macau may not exceed 50% of its shipments to US customers ([Bureau of Industry and Security, 2026](https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm)).
Export controls are argued to spur self-reliance rather than stop development ([Liu and Lee, 2026](https://arxiv.org/abs/2605.23475)).

How far from the criterion: the first part is close but not met.
The lag is about four months on a general capability index and four to seven months on agentic cyber ranges, against a threshold of three.
Yet users keep choosing closed models even when open ones are cheaper and better, about 80% of tokens on one platform in 2025, perhaps because of switching costs, brand loyalty or lack of information ([Nagle and Yue, 2025](https://doi.org/10.2139/ssrn.5767103)).
So the natural fallback for a model is another model, and people are the fallback only where no permitted model is good enough, or where all fail together.
The strongest counter is the shrinking open-weight lag.

<details><summary>References (11)</summary>

- TechCrunch. Windsurf says Anthropic is limiting its direct access to Claude AI models. https://techcrunch.com/2025/06/03/windsurf-says-anthropic-is-limiting-its-direct-access-to-claude-ai-models, 2025. https://techcrunch.com/2025/06/03/windsurf-says-anthropic-is-limiting-its-direct-access-to-claude-ai-models
- Edwards and Emberson. Open models lag state-of-the-art closed models by 4 months. https://epoch.ai/data-insights/open-closed-eci-gap, 2026. https://epoch.ai/data-insights/open-closed-eci-gap
- UK AI Security Institute. How Far Behind the Frontier are Leading Open Weight Models on Cyber? https://aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber, 2026. https://aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber
- Frank Nagle and Daniel Yue. The Latent Role of Open Models in the AI Economy. SSRN Electronic Journal, 2025. doi:10.2139/ssrn.5767103. https://doi.org/10.2139/ssrn.5767103
- Amazon Web Services. Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region. https://aws.amazon.com/message/101925/, 2025. https://aws.amazon.com/message/101925/
- Computing. Azure failure likely brought down ChatGPT, Claude and Grok. https://www.computing.co.uk/news/2026/azure-failure-likely-brought-down-chatgpt-claude-and-grok, 2026. URL https://www.computing.co.uk/news/2026/azure-failure-likely-brought-down-chatgpt-claude-and-grok. https://www.computing.co.uk/news/2026/azure-failure-likely-brought-down-chatgpt-claude-and-grok
- Bloomberg News. CoreWeave Five-Year CDS Blows Out to 1,233bp as AI Credit Trade Cracks (after Bloomberg, 20 Nov 2026). https://aiweekly.co/alerts/coreweave-five-year-cds-blows-out-to-1233bp-as-ai-credit-trade-cracks-oracle, 2026. URL https://aiweekly.co/alerts/coreweave-five-year-cds-blows-out-to-1233bp-as-ai-credit-trade-cracks-oracle. https://aiweekly.co/alerts/coreweave-five-year-cds-blows-out-to-1233bp-as-ai-credit-trade-cracks-oracle
- Reuters. Cost to insure Oracle, Alphabet, SpaceX and CoreWeave debt hits records as AI credit fears grow (Reuters). https://stockanalysis.com/news/ai-debt-insurance-costs-hit-records/, 2026. URL https://stockanalysis.com/news/ai-debt-insurance-costs-hit-records/. https://stockanalysis.com/news/ai-debt-insurance-costs-hit-records/
- Jonathan Shelby. The AI Resilience Gap: Bringing Artificial Intelligence Inside the Operational Resilience Perimeter. arXiv:2607.07359, 2026. URL https://arxiv.org/abs/2607.07359. https://arxiv.org/abs/2607.07359
- Bureau of Industry and Security. Revision to License Review Policy for Advanced Computing Commodities (Final rule, 91 FR 1684, FR Doc. 2026-00789). https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm, 2026. https://www.govinfo.gov/content/pkg/FR-2026-01-15/html/2026-00789.htm
- Jingwen Liu and Jyh-An Lee. Strategic Stalemates: The Paradox of Export Controls in the U.S.-China AI Race. arXiv:2605.23475, 2026. URL https://arxiv.org/abs/2605.23475. https://arxiv.org/abs/2605.23475

</details>

## A firm must know more than it buys

*Source of the limit: structural.*

To judge, adapt and combine work bought from outside, a firm needs people who understand that work; firms that outsource production keep engineers for this reason.
A firm that hands a whole function to AI loses, over time, the knowledge it needs to tell good output from bad, to switch vendors and to change course.
This is the firm-level side of skills that erode with automation.

**Example.** For the 787 Dreamliner, Boeing bought about 65% of the airframe from suppliers and left them much of the design work.
By January 2011 the programme was nearly three years behind schedule; in 2009 Boeing had paid \$580 million for the South Carolina operations of Vought, a supplier that worked on the rear fuselage, and in 2011 its commercial chief said that the outsourcing strategy had backfired ([Peterson and Hepher, 2011](https://www.nbcnews.com/id/wbna41175764); [Assembly Magazine, 2011](https://assemblymag.com/articles/88615-boeing-chief-outsourcing-strategy-was-a-mistake)).

**Tests: what would show the limit giving way**

- **18.2a** · untested · checked 2026-12 — Firms that outsource a whole function to AI for three or more years detect vendor errors and switch vendors as well as firms that kept in-house staff, measured by error-detection rates on audited samples.

**Research so far.** The classic evidence is from manufacturing: firms keep knowledge beyond what they make to integrate what they buy ([Brusoni et al., 2001](https://doi.org/10.2307/3094825); [Cohen and Levinthal, 1990](https://doi.org/10.2307/2393553)).
For AI, deskilling trials show the mechanism within a person: developers who used AI while learning a new programming library scored about 15% lower on a later quiz, most of all on debugging ([Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245)).
No firm-level test has been found.
The strongest counter is that AI can itself judge vendor output, but correlated errors limit that.

<details><summary>References (5)</summary>

- Peterson and Hepher. A wing and a prayer: outsourcing at Boeing. https://www.nbcnews.com/id/wbna41175764, 2011. https://www.nbcnews.com/id/wbna41175764
- Assembly Magazine. Boeing chief: outsourcing strategy was a mistake. https://assemblymag.com/articles/88615-boeing-chief-outsourcing-strategy-was-a-mistake, 2011. https://assemblymag.com/articles/88615-boeing-chief-outsourcing-strategy-was-a-mistake
- Stefano Brusoni, Andrea Prencipe, and Keith Pavitt. Knowledge Specialization, Organizational Coupling, and the Boundaries of the Firm: Why Do Firms Know More than They Make? Administrative Science Quarterly, 2001. doi:10.2307/3094825. https://doi.org/10.2307/3094825
- Wesley M. Cohen and Daniel A. Levinthal. Absorptive Capacity: A New Perspective on Learning and Innovation. Administrative Science Quarterly, 1990. doi:10.2307/2393553. https://doi.org/10.2307/2393553
- Judy Hanwen Shen and Alex Tamkin. How AI Impacts Skill Formation. arXiv:2601.20245, 2026. URL https://arxiv.org/abs/2601.20245. https://arxiv.org/abs/2601.20245

</details>

## Where the chapter stands

Serving models pays, but in 2026 staying at the frontier still cost more than half of revenue at the one lab that files its accounts (the 2026 figures are unaudited); compute is committed for years while revenue can stop within months; and much of the money comes from suppliers and debt.
Whether that business lasts is counted among the bets on capability (Chapter [22](22-will-capability-or-its-funding-stall.md)).
For a firm that builds on AI, the practical answer is a fallback: another model first, which open-weight models now nearly provide, and people where no permitted model is good enough or all fail together.
Whether firms that hand a function to AI keep the knowledge to judge it has not been tested.

## Where the ideas come from

The market for foundation models tends towards concentration ([Korinek and Vipra, 2024](https://doi.org/10.1093/epolic/eiae057)).
Financial regulators have flagged concentration and correlation risk from AI ([Financial Stability Board, 2024](https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/); [Bank of England Financial Policy Committee, 2025](https://www.bankofengland.co.uk/financial-stability-in-focus/2025/april-2025)).
European rules require operational resilience and replaceable third-party providers in finance ([European Parliament and Council of the European Union, 2022](https://eur-lex.europa.eu/eli/reg/2022/2554/oj)), and aviation guidance on AI expects that human operators can take over ([European Union Aviation Safety Agency, 2024](https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2)).
Insurers are moving to exclude AI risks from cover ([Insurance Journal, 2026b](https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm)).
Open-weight models trailed the frontier by about a year in 2024 ([Cottier et al., 2024](https://epoch.ai/blog/open-models-report)).
By early 2025 they caught up on one benchmark within about three months ([Nagle and Yue, 2025](https://doi.org/10.2139/ssrn.5767103)), and in 2026 they trailed by about four months on one capability index ([Edwards and Emberson, 2026](https://epoch.ai/data-insights/open-closed-eci-gap)).
This limits lock-in.
Compute is unevenly distributed across countries ([Lehdonvirta et al., 2024](https://doi.org/10.1609/aies.v7i1.31683)): in a November 2024 census of leading cloud providers, only 33 countries hosted any public cloud AI compute, and 95.5% of accelerator-equipped regions ran US-designed chips ([Hawkins et al., 2026](https://doi.org/10.2139/ssrn.5312977)), and export rules on AI chips have changed repeatedly ([US Department of Commerce, Bureau of Industry and Security, 2025](https://www.bis.gov/press-release/department-commerce-rescinds-biden-era-artificial-intelligence-diffusion-rule-strengthens-chip-related)).
To judge and integrate what it buys, a firm needs related knowledge of its own ([Cohen and Levinthal, 1990](https://doi.org/10.2307/2393553)), which is why firms know more than they make ([Brusoni et al., 2001](https://doi.org/10.2307/3094825)).

The financing of AI is documented mostly in reports from 2026.
Capital spending by the largest United States cloud providers is expected to reach about 2.5% of United States GDP in 2026 ([Drehmann and Eren, 2026](https://www.bis.org/publications/bulletin-140-building-ai-credit-structures-and-spillovers.pdf)), and it is increasingly funded with debt, including vehicles off the balance sheet and circular deals among AI firms ([Aldasoro et al., 2026](https://www.bis.org/publ/bisbull120.htm); [Frost et al., 2026](https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms); [Lewrick et al., 2026](https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf); [Van Nieuwerburgh, 2026](https://www.nber.org/papers/w35865)).
The IMF and central banks list a correction in AI-related investment and valuations among the main near-term risks ([International Monetary Fund, 2026](https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf); [Board of Governors of the Federal Reserve System, 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf); [Bank of England Financial Policy Committee, 2026](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026)).
Treating this investment as revealed expectation, one analysis infers that firms expect AI-sector productivity to rise about 3.3-fold, which alone would raise the level of GDP by about 5.6%; if the boom fails, “the current buildout will be the largest misallocation of capital in history” ([Wachter and Wachter, 2026](https://www.nber.org/papers/w35290)), and competition can push investment above the efficient level ([Rungcharoenkitkul, 2026](https://www.bis.org/publ/work1367.htm)): in a calibrated model of the financial network behind AI compute, the equilibrium build-out is 32% above the social optimum because each firm ignores how its capacity lowers others’ revenues, debt funds nearly 60% of it, and if AI productivity disappoints, losses reach about \$16 trillion ([Nieuwerburgh and Su, 2026](https://www.nber.org/papers/w36032)).
Serving open models costs close to the rented hardware: in one 2024 check, a provider serving two Llama 3 models charged less than twice the estimated GPU rental cost ([Erdil, 2025](https://arxiv.org/abs/2506.04645)).
Whether markets price in transformative AI is contested ([Andrews and Farboodi, 2025](https://www.nber.org/papers/w34243); [Chow et al., 2026](https://www.basilhalperin.com/papers/agi_emh.pdf); [Maresca, 2026](https://doi.org/10.2139/ssrn.6514781)).
After past technology booms the capacity survived while investors lost heavily.
In the British railway mania of the 1840s, hardly any lines went bankrupt, but shareholders lost much of what they had put in ([Odlyzko, 2010](https://doi.org/10.2139/ssrn.1537338)); in other booms the firms and their terms did not survive either ([Pérez, 2002](https://doi.org/10.4337/9781781005323); [Janeway, 2018](https://doi.org/10.1017/9781108558440)).
A model of the AI boom gives the same split: optimism can build capacity that lasts after a correction, while investors bear the loss ([Caballero, 2026](https://www.nber.org/papers/w34722)).
Some layoffs attributed to AI appear, in documented cases, to have other causes ([Noor, 2026](https://doi.org/10.2139/ssrn.6523802)).
Because providers’ returns depend on very large use of AI, their forecasts of it are not neutral evidence.

The economics of the frontier providers became observable only in late 2026, when Anthropic filed audited annual and unaudited 2026 accounts ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)); OpenAI’s figures are still press reports of investor documents, plus what Microsoft discloses about its revenue from commercial arrangements with OpenAI, including revenue-sharing payments: \$10.0 billion in the September 2026 quarter ([Microsoft, 2026](https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm)).
Proponents point to the serving margin, positive operating cash flow, and costs per capability level that fall by an order of magnitude a year ([Cottier et al., 2025](https://epoch.ai/blog/llm-inference-price-trends); [Emberson and Roodman, 2026](https://epoch.ai/publications/the-plunging-price-of-thought)); an outside analysis judges profitability “very possible” ([Sevilla et al., 2026](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)).
Sceptics point to the cost of staying at the frontier, the speed with which a model loses its value ([Zhang et al., 2026](https://arxiv.org/abs/2601.12339)), the gap between multi-year commitments and revenue paid by the token, and the size of the revenue the industry would need ([Cahn, 2024](https://sequoiacap.com/article/ais-600b-question/); [Bain & Company, 2025](https://www.bain.com/about/media-center/press-releases/20252/$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend---bain--companys-6th-annual-global-technology-report/); [Bain & Company, 2026](https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/)).
The sceptical case on financing is made mostly by central banks: lenders price AI loans like ordinary loans while equity prices imply outsized returns, so one of the two markets is wrong ([Aldasoro et al., 2026](https://www.bis.org/publ/bisbull120.htm)), and the European Central Bank lists AI valuations among the main risks to financial stability ([European Central Bank, 2026](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr261118~83c5c60158.en.html)).
The other side notes that the investment is about 1% of United States GDP, similar to the shale boom ([Aldasoro et al., 2026](https://www.bis.org/publ/bisbull120.htm)), that the S&P 500’s forward price-earnings ratio was near its ten-year average in November 2026, and that losses in a crash calibrated to the dot-com bust would be small for insurers ([Bank of England Financial Policy Committee, 2026](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026); [Lewrick et al., 2026](https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf)).
Hyperscalers write servers off over five to six years, and one shortened the life of a subset of its servers from six years to five from 2025 ([Amazon, 2025](https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm)), while the leases for buildings and power run ten to twenty years.
Open are whether revenue keeps pace with contracted capacity once the early adoption wave ends, whether margins survive when leads shrink, how much reported revenue is passed back to the cloud firms that also finance the providers ([Frost et al., 2026](https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms)), and what a correction would do to the prices, terms and continuity of the models firms depend on.
Nobody has measured that last link.

<details><summary>References (45)</summary>

- Anton Korinek and Jai Vipra. Concentrating intelligence: scaling and market structure in artificial intelligence. Economic Policy, 2024. doi:10.1093/epolic/eiae057. https://doi.org/10.1093/epolic/eiae057
- Financial Stability Board. The Financial Stability Implications of Artificial Intelligence. https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/, 2024. URL https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/. https://www.fsb.org/2024/11/the-financial-stability-implications-of-artificial-intelligence/
- Bank of England Financial Policy Committee. Financial Stability in Focus: Artificial Intelligence in the Financial System. https://www.bankofengland.co.uk/financial-stability-in-focus/2025/april-2025, 2025. URL https://www.bankofengland.co.uk/financial-stability-in-focus/2025/april-2025. https://www.bankofengland.co.uk/financial-stability-in-focus/2025/april-2025
- European Parliament and Council of the European Union. Regulation (EU) 2022/2554 on digital operational resilience for the financial sector (DORA). https://eur-lex.europa.eu/eli/reg/2022/2554/oj, 2022. URL https://eur-lex.europa.eu/eli/reg/2022/2554/oj. https://eur-lex.europa.eu/eli/reg/2022/2554/oj
- European Union Aviation Safety Agency. EASA Artificial Intelligence Concept Paper Issue 2: Guidance for Level 1 & 2 Machine Learning Applications. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2, 2024. URL https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2
- Insurance Journal. Insurer Interest in AI Coverage Exclusions Growing as Risk Becomes Omnipresent. https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm, 2026b. https://www.insurancejournal.com/magazines/mag-features/2026/08/17/881424.htm
- Cottier et al. Open vs. closed AI: How behind are open models? https://epoch.ai/blog/open-models-report, 2024. https://epoch.ai/blog/open-models-report
- Frank Nagle and Daniel Yue. The Latent Role of Open Models in the AI Economy. SSRN Electronic Journal, 2025. doi:10.2139/ssrn.5767103. https://doi.org/10.2139/ssrn.5767103
- Edwards and Emberson. Open models lag state-of-the-art closed models by 4 months. https://epoch.ai/data-insights/open-closed-eci-gap, 2026. https://epoch.ai/data-insights/open-closed-eci-gap
- Vili Lehdonvirta, Bóxī Wú, and Zoe A. Hawkins. Compute North vs. Compute South: The Uneven Possibilities of Compute-based AI Governance Around the Globe. Proceedings of the AAAI/ACM Conference on AI Ethics and Society, 2024. doi:10.1609/aies.v7i1.31683. https://doi.org/10.1609/aies.v7i1.31683
- Zoe A. Hawkins, Vili Lehdonvirta, and Boxi Wú. AI Compute Sovereignty: Infrastructure Control Across Territories, Cloud Providers, and Accelerators. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.5312977. https://doi.org/10.2139/ssrn.5312977
- US Department of Commerce, Bureau of Industry and Security. Department of Commerce Rescinds Biden-Era Artificial Intelligence Diffusion Rule, Strengthens Chip-Related Export Controls. https://www.bis.gov/press-release/department-commerce-rescinds-biden-era-artificial-intelligence-diffusion-rule-strengthens-chip-related, 2025. https://www.bis.gov/press-release/department-commerce-rescinds-biden-era-artificial-intelligence-diffusion-rule-strengthens-chip-related
- Wesley M. Cohen and Daniel A. Levinthal. Absorptive Capacity: A New Perspective on Learning and Innovation. Administrative Science Quarterly, 1990. doi:10.2307/2393553. https://doi.org/10.2307/2393553
- Stefano Brusoni, Andrea Prencipe, and Keith Pavitt. Knowledge Specialization, Organizational Coupling, and the Boundaries of the Firm: Why Do Firms Know More than They Make? Administrative Science Quarterly, 2001. doi:10.2307/3094825. https://doi.org/10.2307/3094825
- Mathias Drehmann and Egemen Eren. Building AI on credit: structures and spillovers (BIS Bulletin 140). https://www.bis.org/publications/bulletin-140-building-ai-credit-structures-and-spillovers.pdf, 2026. https://www.bis.org/publications/bulletin-140-building-ai-credit-structures-and-spillovers.pdf
- Iñaki Aldasoro, Sebastian Doerr, and Daniel Rees. Financing the AI boom: from cash flows to debt (BIS Bulletin 120). https://www.bis.org/publ/bisbull120.htm, 2026. https://www.bis.org/publ/bisbull120.htm
- Jon Frost et al. Circular relationships among AI firms (BIS Bulletin 137). https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms, 2026. https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms
- Ulf Lewrick, Christian Schmieder, and Tomas Stastny. Who is funding the AI build-out and who bears the risk? (BIS Bulletin 143). https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf, 2026. https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf
- Stijn Van Nieuwerburgh. Financing the AI Buildout. NBER Working Paper w35865, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35865. https://www.nber.org/papers/w35865
- International Monetary Fund. Global Financial Stability Report, October 2026 (Executive Summary). https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf, 2026. https://www.imf.org/-/media/files/publications/gfsr/2026/october/english/execsum.pdf
- Board of Governors of the Federal Reserve System. Financial Stability Report, November 2026. https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf, 2026. https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf
- Bank of England Financial Policy Committee. Financial Stability Report, November 2026. https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026, 2026. https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026
- Jessica A. Wachter and Jonathan D. Wachter. What Investment Data Implies about the AI Transition. NBER Working Paper w35290, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35290. https://www.nber.org/papers/w35290
- Phurichai Rungcharoenkitkul. The AI investment race (BIS Working Paper 1367). https://www.bis.org/publ/work1367.htm, 2026. https://www.bis.org/publ/work1367.htm
- Stijn Van Nieuwerburgh and Zijin Su. Clouds of Credit: Mapping the Financial Web Behind AI Compute. NBER Working Paper w36032, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w36032. https://www.nber.org/papers/w36032
- Ege Erdil. Inference economics of language models. arXiv:2506.04645, 2025. URL https://arxiv.org/abs/2506.04645. https://arxiv.org/abs/2506.04645
- Isaiah Andrews and Maryam Farboodi. Do Markets Believe in Transformative AI? NBER Working Paper w34243, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w34243. https://www.nber.org/papers/w34243
- Trevor Chow, Basil Halperin, and J. Zachary Mazlish. Transformative AI, existential risk, and real interest rates. https://www.basilhalperin.com/papers/agi\_emh.pdf, 2026. https://www.basilhalperin.com/papers/agi_emh.pdf
- Caleb Maresca. AGI Could Lower Interest Rates. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.6514781. https://doi.org/10.2139/ssrn.6514781
- Andrew M. Odlyzko. Collective Hallucinations and Inefficient Markets: The British Railway Mania of the 1840s. SSRN Electronic Journal, 2010. doi:10.2139/ssrn.1537338. https://doi.org/10.2139/ssrn.1537338
- Carlota Pérez. Technological Revolutions and Financial Capital: The Dynamics of Bubbles and Golden Ages. Edward Elgar Publishing eBooks, 2002. doi:10.4337/9781781005323. https://doi.org/10.4337/9781781005323
- William H. Janeway. Doing Capitalism in the Innovation Economy: Reconfiguring the Three-Player Game between Markets, Speculators and the State. Cambridge University Press eBooks, 2018. doi:10.1017/9781108558440. https://doi.org/10.1017/9781108558440
- Ricardo J. Caballero. Speculative Growth and the AI "Bubble". NBER Working Paper w34722, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34722. https://www.nber.org/papers/w34722
- Jaafar Noor. AI Washing: How Firms Use Artificial Intelligence Narratives to Mask Offshoring, Recessionary Cost-Cutting, and Post-Pandemic Restructuring. SSRN Electronic Journal, 2026. doi:10.2139/ssrn.6523802. https://doi.org/10.2139/ssrn.6523802
- Anthropic. Anthropic, PBC: Prospectus (Form 424B4). https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm, 2026. https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- Microsoft. Microsoft Corporation: Form 10-Q for the quarter ended September 30, 2026. https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm, 2026. https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm
- Ben Cottier et al. LLM inference prices have fallen rapidly but unequally across tasks. https://epoch.ai/blog/llm-inference-price-trends, 2025. https://epoch.ai/blog/llm-inference-price-trends
- Luke Emberson and David Roodman. The plunging price of thought. https://epoch.ai/publications/the-plunging-price-of-thought, 2026. https://epoch.ai/publications/the-plunging-price-of-thought
- Sevilla, Petrovic, and Ho. Can AI companies become profitable? https://epoch.ai/gradient-updates/can-ai-companies-become-profitable, 2026. https://epoch.ai/gradient-updates/can-ai-companies-become-profitable
- Yukun Zhang, Tianyang Zhang, and Qiqi Xu. The Economic Depreciation of Artificial Intelligence Capital. arXiv:2601.12339, 2026. URL https://arxiv.org/abs/2601.12339. https://arxiv.org/abs/2601.12339
- Cahn. AI's \$600B Question. https://sequoiacap.com/article/ais-600b-question/, 2024. https://sequoiacap.com/article/ais-600b-question/
- Bain & Company. \$2 trillion in new revenue needed to fund AI's scaling trend (Global Technology Report 2025). https://www.bain.com/about/media-center/press-releases/20252/\$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend—bain–companys-6th-annual-global-technology-report/, 2025. https://www.bain.com/about/media-center/press-releases/20252/$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend---bain--companys-6th-annual-global-technology-report/
- Bain & Company. New Innovation Is Required to Fund AI's \$6 Trillion Buildout (Technology Report 2026). https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/, 2026. https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/
- European Central Bank. Risks from AI valuations, fiscal imbalances and geoeconomic tensions weigh on financial stability outlook (Financial Stability Review, November 2026). https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr261118 83c5c60158.en.html, 2026. https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr261118~83c5c60158.en.html
- Amazon. Amazon.com, Inc.: Form 10-K for fiscal year 2024. https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm, 2025. https://www.sec.gov/Archives/edgar/data/1018724/000101872425000004/amzn-20241231.htm

</details>

---

[← 17. Shared models make everyone alike](17-shared-models-make-everyone-alike.md) · [Contents](../README.md#contents) · [19. How the limits act together →](19-how-the-limits-act-together.md)
