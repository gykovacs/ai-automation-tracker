---
id: some-bets-on-people-have-no-record-to-score
title: Some decisions about people have no record to learn from
source: structural
---
Where decisions about people are frequent and recorded, as in bail, lending and volume hiring, statistical rules match or beat human judges. Deciding whom to back as a founder, whom to hire at the top or whom to take as a partner is different: the cases are few, and the evidence is years of conduct, above all when keeping one's word was costly, much of it never written down. There no data set exists for any judge, and the decision stays with a person who holds the record and has a stake in the bet. Where the counterpart is anonymous and the deal is standard, the limit is small. This entry covers judgements of individuals from conduct that was never recorded, not slow outcomes in general.

## Example

In a survey of almost 900 venture capitalists, 95% named the founding team as important to their decisions and 47% named it the most important factor, ahead of product and technology [@gompers2019venture]. The same survey shows how few such bets there are: the median firm closed about four deals a year, each picked from roughly a hundred opportunities [@gompers2019venture].

Buying a whole firm can be such a bet. When Berkshire Hathaway became an 80% partner in Borsheims, an Omaha jeweller run by the Friedman family, early in 1989, the business had no audited accounts; Berkshire took no inventory, verified no receivables and did not audit it, but drew up a one-page contract on the strength of what Ike Friedman told it [@buffett1989chairman]. A year later Buffett reported that all the surprises had been on the plus side [@buffett1990chairman]. The evidence was a family he had long admired and their word, judged by an owner with his own money at stake, not a data set.

## Tests

1. **untested** † In a prospective, pre-registered test, AI selections of first-time founders from applications and interviews beat the choices of experienced investors on realised outcomes, such as follow-on funding or survival after three to five years.
   - Basis: LLM ratings of business plans correlate 0.52 with investors' ratings, which compares AI with judges, not outcomes. VCBench scores LLMs retrospectively on 9,000 anonymised founder profiles with known outcomes (precision up to 53.7-59.1% at 3.0-4.3% recall against a 9% base rate; Chen et al., Table 4 p. 10), but uses profiles rather than applications and interviews, and rescales investor baselines to the inflated base rate, which the authors say may misrepresent the gap (Sec. 7.1, p. 12). No prospective, pre-registered outcome test was found.
   - Sources: @csaszar2024artificial, @chen2025vcbench
2. **untested** In a firm or fund, AI makes senior-hire or partner decisions, and the human sign-off is nominal: overrides are rare and are not followed by better outcomes.
   - Basis: No study of AI senior-hire or partner decisions with nominal human sign-off exists.
3. **not met** † Predictions of individual life outcomes from rich data beat simple baselines by a wide margin. On the Fragile Families challenge, that would mean a holdout R$^2$ (the share of the variation in outcomes predicted on data held back from training) of at least 0.4 for material hardship and GPA, about twice the 2020 best (0.23 and 0.19), on a fresh holdout. No human baseline exists here: people have not shown they can do this either.
   - Evidence: The best 2020 holdout R$^2$ was 0.23 for material hardship and 0.19 for GPA, about half the 0.4 required and barely above a four-variable baseline, and about 0.05 for other outcomes [@salganik2020measuring]; no later result beats it.
   - Basis: In the Fragile Families Challenge the best holdout R^2 was about 0.2 (hardship 0.23, GPA 0.19) and 0.03-0.06 for other outcomes, barely above a four-variable baseline; no later AI result beats it.
   - Sources: @salganik2020measuring

## Research so far

Where records are frequent, the evidence is against human judgement. In bail decisions, a model could cut crime by up to 24.7% at the same jailing rate, or cut jailing by up to 41.9% with no rise in crime [@kleinberg2017human]. Across 15 firms hiring low-skilled service workers, managers who hired against test recommendations got worse hires [@hoffman2017discretion]. That is why the entry is narrowed.

Where the record is thin, the evidence is weak in both directions. LLM ratings of 138 business plans correlated 0.52 with those of experienced investors [@csaszar2024artificial]. That compares AI with judges, not with outcomes, so it cannot show who bets better. VCBench scores models on 9,000 anonymised founder profiles with known outcomes. The most precise models were right in 54–59% of their picks, against 9% success in the sample, but found only 3–4% of the successful founders, and the investor baselines are real-world rates rescaled to the sample, which the authors warn may not compare like with like [@chen2025vcbench]. That test is retrospective and uses profiles, not interviews, so no prospective test of the first criterion exists. Model judges are also swayed by style: in a 2023 study they preferred longer answers with factual errors to short correct ones [@wu2023style]. Still, picks right 54–59% of the time against a 9% base rate are about a sixfold lift, a strong signal even in a retrospective test, and the evidence most likely to weaken this entry. So the narrowed entry is open, not refuted. Its test is the first criterion. Even with rich records, individual lives resist prediction: in the Fragile Families Challenge, the best 2020 holdout R$^2$ was 0.23 for material hardship and 0.19 for GPA, and about 0.05 for other outcomes [@salganik2020measuring], so the third criterion is not met.
