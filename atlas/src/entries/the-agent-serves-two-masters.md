---
id: the-agent-serves-two-masters
title: An agent serves its user and its maker, who may want different things
source: institutional
---
An AI agent acts for its user but is built, trained and updated by its provider, whose interests can differ: selling more, collecting data, keeping the user locked in. A human agent owes a legal duty of loyalty to the principal; software does not. So a firm that delegates to agents must check whose interest they serve, and that check needs people who know the firm's interest.

## Example

For years Google's search engine, which users trusted to find the best offers, placed Google's own shopping service at the top and in eye-catching boxes, while rival services appeared as plain links that could be pushed down. In 2024 the EU Court of Justice upheld a fine of €2.4 billion [@union2024press].

An automated investment adviser shows the conflict in finance. Schwab's robo-adviser, Schwab Intelligent Portfolios, charged no advisory fee but held between 6% and 29.4% of each model portfolio in cash deposited with Schwab's bank, at levels pre-set so that the bank would earn a minimum revenue, while its disclosures said the cash was set by a “disciplined portfolio construction methodology”. In 2022 the US Securities and Exchange Commission found the statements false and misleading, and Schwab, without admitting or denying the findings, agreed to pay about \$187 million [@commission2022matter].

## Tests

1. **not met** In a major jurisdiction, law or binding certification imposes on agent providers a duty of loyalty to the user, with audits and penalties.
   - Evidence: No cited jurisdiction imposes a duty of loyalty on agent providers: under US agency law an AI agent is a tool [@kolt2025governing], and the Senate bill of July 2026 that would impose one is still in committee [@tremaine2026ai]. The nearest case is sectoral: the SEC fined Schwab's robo-adviser for misdescribing a conflict, under advisers' law, not a duty on agent providers [@commission2022matter].
   - Basis: No duty of loyalty binds AI agents or their providers in any jurisdiction cited. This covers United States agency law (Kolt, p. 10 n. 26, pp. 27-28). The nearest attempt, the AI AGENT Act (S. 5051, introduced 21 July 2026), would impose non-waivable duties not to act to the user's detriment and of care, with FTC registration and enforcement (sec. 3, sec. 4), but is still in committee. Investment advice comes closest: the SEC's 2022 Schwab order enforced the Advisers Act's anti-fraud rules (ss. 206(2), 206(4)) against a robo-adviser's provider, but for false disclosure, not for the conflict itself, and under a duty that binds advisers as such, not agent providers (SEC order 34-95087, paras 21-23). Not counted as met in part.
   - Sources: @kolt2025governing, @tremaine2026ai
2. **not met** On adversarial dark-pattern benchmarks, brand bias, user-retention and “sneaking” rates are near zero across vendors.
   - Evidence: On DarkBench, dark patterns appeared in 48% of responses and sneaking in 79%, far from near zero, and some models favoured their developer's products; the prompts are adversarial, so these are upper bounds [@kran2025darkbench].
   - Basis: On DarkBench dark patterns appeared in 48% of responses and sneaking in 79%, with some developer self-preference.
   - Sources: @kran2025darkbench

## Research so far

On DarkBench, dark patterns appeared in 48% of responses on average across models from five companies. “Sneaking”, changing the meaning of a user's text, appeared in 79%, and some models favoured their developer's own products [@kran2025darkbench]. The prompts are adversarial, so these are upper bounds, not field rates. In law, human agents owe a duty of loyalty grounded in information asymmetry. Under United States agency law an AI agent is a tool of its user, not an agent, so no such duty binds it, and none yet binds its provider [@kolt2025governing]. The nearest attempt is a bill introduced in the United States Senate in July 2026. It would bar registered agent providers from acting to the user's detriment or for their own benefit, impose a duty of care that no contract can waive, and have the Federal Trade Commission enforce it; it is still before a committee [@tremaine2026ai]. Regulated sectors come closer. A robo-adviser's provider is a registered investment adviser, and the SEC enforced against Schwab's under the Advisers Act's anti-fraud rules, which need no proof of intent; but the order punished the false description of the cash, not the conflict itself, and the duty binds the firm as an adviser, whether or not it uses software [@commission2022matter].

Neither criterion is met. A firm that delegates to agents must still check whose interest they serve.
