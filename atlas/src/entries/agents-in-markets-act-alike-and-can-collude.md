---
id: agents-in-markets-act-alike-and-can-collude
title: Agents in markets act alike and can collude
source: structural
---
Pricing agents can learn to collude without being told to, and automated traders reacting to one another have turned one large sell order into a crash within minutes, until trading halts set by people stopped it. Agents built on the same models tend to respond alike, so one shock can set off a burst of similar actions at once. Competition and market authorities respond with rules, audits, monitors and circuit breakers, and firms must show that their agents comply. Markets in which agents trade therefore need people, inside firms and in authorities, to watch them.

## Example

On 6 May 2010 a single automated sell programme and high-frequency traders reacting to one another drove United States stock futures down within minutes, until the exchange's automatic five-second pause at 2:45:28 p.m.\ stopped the fall and prices began to recover [@kirilenko2017flash].

Pricing algorithms show the other half of the mechanism. In Germany's retail petrol market, where pricing software became widely available by mid-2017, margins in two-station markets did not change when only one station adopted it, but rose by about 28% where both did [@assad2023algorithmic].

## Tests

1. **not met** † LLM pricing agents in repeated oligopoly experiments converge to competitive prices without explicit constraints, across prompt variations.
   - Evidence: LLM pricing agents reached supracompetitive prices, shifted by innocuous prompt changes [@fish2024algorithmic]; symmetric agents priced about 22% above competitive levels, and differences in patience or data access cut this only to about 10% and 7% [@keppo2026llm].
   - Basis: LLM pricing agents reached supracompetitive prices, with innocuous prompt changes shifting how far. Collusion is fragile under heterogeneity: symmetric agents price about 22% above competitive levels, patience differences cut this to 10% and data-access differences to 7%, and more rivals or Q-learning rivals break it, though size differences sustain it (Keppo et al., p. 1, pp. 4-5).
   - Sources: @fish2024algorithmic, @keppo2026llm
2. **untested** Markets in which AI agents account for more than half of trading volume show no more extreme price moves after a shock than the same markets before agent trading, or matched markets with little of it, measured by intraday volatility around news.
   - Basis: No study compares post-shock volatility in markets with high AI-agent participation against human markets; the flash crash is a single high-frequency-trading event.
   - Sources: @kirilenko2017flash

## Research so far

LLM-based pricing agents quickly reach supracompetitive prices in oligopoly experiments, and innocuous prompt changes shift how far [@fish2024algorithmic]. Models from the same provider or architecture, and more accurate models in general, make the same mistakes [@kim2025correlated], so agents built on them can be expected to respond alike to one shock.

How far from the criterion: far in the lab; the one field study, the fuel market in the example, concerns earlier pricing algorithms rather than language models and points the same way. The strongest counter is that collusion depends on prompts, so rules on prompts and audits can steer it, which is the entry's claim. It may also be fragile in practice. In experiments with open-source agents, two symmetric agents set prices about 22% above the competitive level, but differences in patience cut this to about 10% and differences in data access to 7%; more rivals, or rivals using other algorithms, broke collusion up, while agents of different sizes sustained it [@keppo2026llm].
