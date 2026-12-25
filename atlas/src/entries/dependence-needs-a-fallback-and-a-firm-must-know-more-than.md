---
id: dependence-needs-a-fallback-and-a-firm-must-know-more-than
title: Dependence on AI needs a fallback
source: structural
---
A firm that cannot run without its AI is exposed to everything that can stop it: an outage, a provider that changes prices or terms or withdraws a model, a provider whose debt-financed build-out fails when expectations fall, an export rule that bars the model in one country. The first fallback is another model, and in 2026 open-weight models trailed the frontier by only a few months. Where no permitted model is good enough, or the work must go on when all of them stop, the fallback is people who can still do the work and keep it in practice. Regulators already require such fallbacks in finance and aviation.

## Example

In June 2025 Anthropic cut nearly all of the coding-tool firm Windsurf's first-party capacity for its Claude 3.x models with less than five days' notice, after reports that a rival was buying Windsurf. Windsurf had to find other inference providers for those models at short notice, and for the newer Claude 4 models it could offer only a costlier option in which users brought their own Anthropic keys [@techcrunch2025windsurf].

## Tests

1. **not met** † An open-weight model is within 3 months of the frontier on agentic benchmarks, and firms switch providers within a week with less than 5% loss in task acceptance.
   - Evidence: Open-weight models trail the frontier by about four months on Epoch's capability index [@edwards2026open] and by four to seven months on agentic cyber ranges [@institute2026far], above the three-month threshold. In early 2025 they caught up on one benchmark within about three months, yet closed models still took about 80% of tokens on one platform [@nagle2025latent]; switching within a week with under 5% loss has not been measured.
   - Basis: Open-weight models lag the frontier by about four months on Epoch's capability index (Edwards, p. 1) and by four to seven months on agentic cyber ranges (AISI, p. 1), above the three-month threshold; switching within a week with under 5% loss has not been measured.
   - Sources: @edwards2026open, @institute2026far, @nagle2025latent
2. **untested** A firm runs its AI-dependent critical services through a full outage of its primary provider (24 hours or more) on a second model, with no manual fallback.
   - Basis: No documented case of a firm running critical services through a 24-hour primary-provider outage on a second model. On 3 September 2026 ChatGPT, Claude and Grok failed together, possibly through a shared cloud dependency, and users switching overloaded the alternatives (Computing, cause unconfirmed), so a second model may not be an independent fallback.
   - Sources: @services2025summary, @computing2026azure

## Research so far

Outages: on 19–20 October 2025, a race condition in DynamoDB DNS automation disrupted services in AWS's N. Virginia (us-east-1) region for about 14.5 hours, with DynamoDB itself failing for about three hours [@services2025summary]. On 3 September 2026 ChatGPT, Claude and Grok failed at the same time, possibly through a shared dependency on one cloud region, and users who switched to the services still running added to their load [@computing2026azure]. So a second model is not always an independent fallback. In the market fall of late 2026, news summaries of Bloomberg and Reuters data reported record costs of insuring the debt of Oracle, Alphabet and CoreWeave [@news2026coreweave; @reuters2026cost]; spreads of the model labs themselves cannot yet be observed.

Providers and lock-in: since January 2026, the best open-weight models trail closed frontier models by about four months on Epoch's capability index [@edwards2026open]. On cyber tasks, the UK AISI finds a lag of 4 to 7 months, down from 6 to 10 months in 2025 [@institute2026far]. UK financial regulators are bringing AI into existing operational-resilience rules rather than writing new ones, and a proposed framework adds substitutability tiers and an explicit fallback doctrine [@shelby2026ai].

Borders: in January 2026, the US moved licences for H200-class chips to China from a presumption of denial to case-by-case review, under supply certifications and a cap under which shipments of a product to China and Macau may not exceed 50% of its shipments to US customers [@security2026revision]. Export controls are argued to spur self-reliance rather than stop development [@liu2026strategic].

How far from the criterion: the first part is close but not met. The lag is about four months on a general capability index and four to seven months on agentic cyber ranges, against a threshold of three. Yet users keep choosing closed models even when open ones are cheaper and better, about 80% of tokens on one platform in 2025, perhaps because of switching costs, brand loyalty or lack of information [@nagle2025latent]. So the natural fallback for a model is another model, and people are the fallback only where no permitted model is good enough, or where all fail together. The strongest counter is the shrinking open-weight lag.
