---
id: some-cases-nobody-has-decided
title: Some cases no one has decided yet, and someone must
source: structural
---
No firm, team or person has written down what to do in every case. Some cases are too rare to be worth a rule; others cannot be decided until they arrive. Each case that no rule covers goes back to a person, or the AI guesses. Guessing is acceptable where errors are cheap and reversible; where they are not, such cases come back to people, and their number grows with the volume of work. This entry covers cases that no rule or person has settled, not meaning that a person holds but left unsaid.

## Example

When a power cut darkened traffic lights across much of San Francisco on 20 December 2025, Waymo's cars, built to treat a dark signal as a four-way stop, may ask remote staff to confirm. They passed more than 7,000 dark signals that day, but the spike in requests created a backlog, cars waited at junctions, and Waymo temporarily paused its service [@waymo2025autonomously].

New York City's chatbot for business owners, released in autumn 2023 to give answers drawn from more than 2,000 city business web pages, told testers that landlords need not accept tenants with housing vouchers, that employers could take a cut of workers' tips and that restaurants could go cash-free, all contrary to the city's rules [@lecher2024nyc]. The city added disclaimers, narrowed the questions the bot would answer, and took it down in February 2026 [@lecher2026mamdani]. Asked questions it could not settle, the bot guessed, in a field where a wrong answer is costly, and the city's remedy was to answer fewer of them.

## Tests

1. **untested** In a production deployment that runs for at least a year, the rate of escalations and of human interventions per case falls towards zero as volume grows, while error costs stay at or below those of the human process. The costly cases would then be handled without new rules being written by people.
   - Basis: No study tracks escalations per case against volume over time; the production surveys and the Taobao field experiment are cross-sections, not trends over volume.
   - Sources: @pan2025measuring, @wang2026agentic

## Research so far

Uncovered cases still go to people. In a survey of practitioners, most deployed agents handed over to a person within ten steps [@pan2025measuring]. Agents that succeed on a task once often fail it on a repeat [@yao2024bench]; such reliability is the precondition for leaving the uncovered cases to the AI. In a field experiment on Alibaba's Taobao, customer ratings fell for the chats an AI agent handled, and the cases it could not settle still went to people [@wang2026agentic]. In business API traffic, 77% of uses follow automation patterns. The same report finds that “context constrains sophisticated use”. For some firms, the cost of gathering the right context may hold back AI in complex domains [@appel2025anthropic]. A stylised model shows that a fixed share of novel decisions keeps human effort proportional to task size: better agents lower the constant but not the scaling [@liang2026novelty]. The example's confirmation step was itself a design choice, which the operator can change in software or meet by staffing for peaks, so it shows that escalations spike with rare events, not that they cannot be designed away. No study yet tracks escalations per case against volume over time.
