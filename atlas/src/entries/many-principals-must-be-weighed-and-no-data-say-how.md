---
id: many-principals-must-be-weighed-and-no-data-say-how
title: When work serves many people, someone must weigh them, and no data say how
source: structural
---
A firm serves owners, customers, employees, regulators and the public. Where their goals conflict, any plan serves them in some proportion, and no data say what the proportion should be: choosing it is a value choice, not a calculation. AI can lay out the options and their costs; the choice stays with those who govern the firm and must defend it to those who lose. Where goals agree, this hurdle disappears. This entry covers the weighting of interested parties, not contested norms that bind all of them or the balance between two kinds of error within one use.

## Example

In June 2020 Danone's shareholders, with more than 99% support, made it the first listed company to write social and environmental goals into its articles as an “entreprise à mission”. Nine months later, under pressure from investors over sales and margin growth that lagged some rivals', the board removed the chief executive who had led the change [@danone2020danone; @rte2021danone].

Asking the public does not settle the weights either. When Anthropic and the Collective Intelligence Project had a representative sample of 1,002 US adults write and vote on principles for a language model, the 38,252 votes still had to be turned into a constitution. With “no particular ‘true' reference point” for how many statements to keep, the researchers kept as many ideas as their own constitution already had, 95 [@huang2024collective].

## Tests

1. **untested** AI-drafted compromises on contested firm or public decisions are endorsed by every affected group at rates above those of skilled human mediators, in a pre-registered field setting. A board, council or works council then adopts them without changing the weights.
   - Basis: No pre-registered field test with board adoption exists; AI mediators helping groups find common ground (Tessler et al.) is a lab study, not a field test with every affected group.
   - Sources: @tessler2024ai
2. **untested** The losing parties accept an AI-set weighting between stakeholders as legitimate when it is presented as such. An example criterion is acceptance in a survey experiment, no lower than for a human-set weighting.
   - Basis: No survey experiment compares the perceived legitimacy of AI-set and human-set stakeholder weightings among the losing parties.

## Research so far

AI can gather and summarise views at scale, but people still choose the weights. In Collective Constitutional AI, the model trained on the public's principles showed lower bias on nine social dimensions than the baseline, and its authors list many “subjective decision points”, such as which statements to seed and how to turn votes into principles, all of which a team of AI researchers took [@huang2024collective]. AI mediators have also helped groups of five find common ground, with statements preferred to those of human mediators 56% to 44%; the rule weighting every participant equally was chosen by the designers [@tessler2024ai]. Disagreement among the people who rate responses is not noise. Over 30% of examples in two preference datasets showed disagreement, and over 75% of the disagreements came from underspecified tasks or differences in style, not from annotator error [@zhang2024diverging]. Standard reward models treat this disagreement as noise and predict a confident preference even where annotators diverge [@zhang2024diverging]. That no single way of combining conflicting preferences meets every basic fairness condition is a theorem, not a gap in capability [@mishra2023ai]. It binds any decider, human boards included, so it moves the question from accuracy to legitimacy. Social choice theory offers principled compromises, not a way around it [@conitzer2024social]. So the criteria above are about acceptance and legitimacy, which no capability gain supplies by itself. No field test of the first criterion exists.
