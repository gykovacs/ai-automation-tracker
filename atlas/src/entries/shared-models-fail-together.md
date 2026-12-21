---
id: shared-models-fail-together
title: Shared models fail together
source: structural
---
When many firms rely on the same few models, they make the same mistakes at the same time. Losses that strike many policyholders at once are hard to insure. Insurers have begun to exclude AI risks from standard cover [@journal2026insurer], which leaves the risk with the firm and with the people who must contain it. The same correlation limits AI that checks AI.

## Example

On 19 July 2024 one faulty update to a security program used by many firms crashed Windows computers across the world at once, grounding airlines and disrupting hospitals and banks [@crowdstrike2024external; @parametrix2024crowdstrike]. About a quarter of the Fortune 500 were hit, with losses estimated at \$5.4 billion, of which only an estimated 10–20% was insured [@parametrix2024crowdstrike].

Shared failure also shows in who is failed. Commercial services from Google, Microsoft, Amazon and others that read sentiment, faces and speech, tested on eleven datasets, failed the same cases more often than independent errors would, so some users were misclassified by every service. When Amazon's sentiment service cut its error rate on one dataset by 2.5% between 2020 and 2021, none of its 303 improvements was on a case that the other two services had both failed [@toups2023ecosystem].

## Tests

1. **untested** † Across frontier models from different providers, agreement conditional on both being wrong is no higher than among independent human experts answering the same held-out multiple-choice items.
   - Basis: Re-set against a human baseline (independent human experts on the same items), which no study found measures for multiple-choice items. Models agree on about 60% of joint errors on HELM against 33% by chance, and larger models are more correlated (Kim et al. 2025). The nearest measurement is on paper ratings, not multiple-choice items: on 1,404 submissions, eight LLMs from eight families had scoring-error correlations of 0.36-0.62, 2-4x those between human reviewers (Wei et al. 2026, p. 4, Table 12); after measurement-error correction the human figure falls from 0.19 to 0.00 while the LLMs' stays at 0.34. It points against the limit giving way but is not the test's measurement.
   - Sources: @kim2025correlated, @wei2026second
2. **partly met** Insurers offer affirmative AI cover without aggregate exclusions for foundation-model failure.
   - Evidence: Affirmative cover exists, such as a Lloyd's coverholder's policies since April 2025 that pay when an AI system underperforms [@armilla2025armilla], but no public product covers aggregation across many insureds [@leung2026insurability]; generative-AI exclusions for general liability have been available since January 2026 [@journal2026arising], and insurers have begun to exclude AI risks from standard cover [@journal2026insurer].
   - Basis: Affirmative AI products exist (Munich Re, Armilla, AIUC), but foundation-model concentration remains an uninsured frontier and exclusions are spreading. No public product covers aggregation across many insureds (Leung p. 9), so only the first half holds. Optional ISO generative-AI exclusions for CGL policies have existed since January 2026, and Berkley has adopted one of the broadest for management liability (Insurance Journal, 7 Dec 2026).
   - Sources: @leung2026insurability, @journal2026insurer, @journal2026arising

## Research so far

Errors are strongly correlated. On HELM, pairs of models agree about 60% of the time when both are wrong, against 33% by chance; people's errors are correlated too [@hedden2026algorithmic], and in one dermatology comparison human dermatologists were more alike than the models [@toups2023ecosystem], but no study found measures human experts on the same multiple-choice items, so the first criterion is untested. The nearest measurement is on paper ratings: across 1,404 submissions to six machine-learning venues, the scoring errors of eight models from eight families correlated at 0.36 to 0.62, two to four times the correlation between human reviewers, and after correction for measurement error the human figure fell from 0.19 to 0.00 while the models' stayed at 0.34 (p. 4, Table 12) [@wei2026second]. Larger and more accurate models are more correlated, even across providers and architectures [@kim2025correlated]. In the study of the example, improvements to one service rarely helped those failed by all [@toups2023ecosystem].

Insurance is adjusting. A coding of 55 AI threat classes against 26 insurance products finds that foundation-model concentration is the clearest new insurability frontier, because one upstream failure correlates losses across many insureds [@leung2026insurability]. Cover is growing in both directions, with affirmative policies for AI failures and exclusions of AI from standard policies. But in a coding of public products, none covers aggregation across many insureds [@leung2026insurability], and the announcements of affirmative cover do not say how losses from one shared model failing across many insureds are capped.

How far from the criterion: far. Correlation rises with capability [@kim2025correlated]. The strongest counter is that welfare costs of monoculture are debated [@hedden2026algorithmic].
