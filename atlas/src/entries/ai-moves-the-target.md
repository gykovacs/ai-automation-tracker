---
id: ai-moves-the-target
title: Using AI changes the world it learned from
source: structural
---
Deploying AI changes what rivals, customers and regulators do, so the data and goals it was built for shift because of its own use. AI also creates options people have never seen, and people often form a preference only when they see an option. So the more AI changes the world, the more new goals there are to set, and these cannot be set in advance. This entry covers the feedback of deployment on the data and goals, not change that comes from outside the AI.

## Example

Navigation apps sent commuters for the George Washington Bridge through the side streets of Leonia, New Jersey, until in January 2018 the town barred about 60 streets to non-residents at rush hour, with \$200 fines, and Waze changed its maps to match. The routing tool changed traffic, the town changed the rules, and the tool then had a new road network to learn [@porter2018town].

Markets show the same loop: when rival German fuel stations both adopted pricing algorithms, each algorithm faced a rival that the other's algorithm had itself changed [@assad2023algorithmic].

Google Flu Trends, built to predict the flu figures of the US Centers for Disease Control and Prevention from search queries, overestimated flu prevalence in 100 of 108 weeks from August 2011, and in February 2013 was predicting more than double the share of doctor visits for influenza-like illness that the Centers reported [@lazer2014parable]. Lazer and colleagues judge it likely that part of the error came from Google's own changes to search: from 2011 it suggested further search terms, and from 2012 it offered possible diagnoses for symptoms such as fever and cough, so the service changed the searches its model had been fitted to.

## Tests

1. **untested** A deployed predictive or pricing system that changes the behaviour it predicts keeps its accuracy and its intended objective over several retraining cycles, without people restating the objective, in a field setting with measured feedback (performative stability reached in practice, not only in theory).
   - Basis: Field evidence (fuel-price algorithms) shows that the target moves, but no study measures whether a deployed system keeps its accuracy and objective over retraining cycles; the atlas says no benchmark tests this end to end.
   - Sources: @assad2023algorithmic, @perdomo2020performative
2. **untested** When AI creates options that customers have never seen, it predicts their adoption before launch with error no larger than for familiar options.
   - Basis: The closest evidence is synthetic respondents on incremental concepts in a known category, which does not cover options nobody has seen.
   - Sources: @maier2025llms

## Research so far

Theory and field evidence show the loop. Performative prediction formalises how a deployed model shifts the data on which it is later judged [@perdomo2020performative]. Recommender systems optimised over long horizons have an incentive to shift users' preferences so that they are easier to satisfy, and such shifts can be estimated and penalised only if someone decides which shifts are acceptable [@carroll2022estimating]. Preference change caused by AI systems is a recognised research gap [@franklin2022recognising]. In the field, algorithmic pricing changed the German fuel market it was meant to serve [@assad2023algorithmic]. For the second criterion, incremental concept tests are the closest evidence [@maier2025llms]. They do not cover options that nobody has seen. No benchmark tests the first criterion end to end.
