---
id: a-small-centre-cannot-answer-every-disturbance
title: A few people at the centre cannot handle every local problem
source: structural
---
An organisation meets disturbances at every level, from customers, suppliers, markets, regulators and its own agents. A controller can answer only as many kinds of disturbance as it can tell apart. Either the agents absorb most of the variety themselves, which is safe only as far as the checks on their work allow, or the variety reaches people, through layers that lose information or summaries whose omissions are judgements about what matters. Both routes keep people at several levels, not only at the top. This entry covers how disturbances spread across the levels of an organisation, not who has the skill to steer agents.

## Example

In the early stages of the Three Mile Island accident in 1979, more than 100 alarms went off, with no way to suppress the unimportant ones and pick out the important ones. The alarm printer fell more than an hour behind [@kemeny1979report].

Hospital alarms show the same overload in everyday work. In 2013 the Joint Commission, which accredits US hospitals, reported that monitors can raise several hundred alarm signals per patient per day, that an estimated 85 to 99% of them need no clinical action, and that clinicians, overwhelmed, turn alarms down or off. Of 98 alarm-related events reported to it, mostly voluntarily, between January 2009 and June 2012, 80 ended in death, and it named alarm fatigue the most common contributing factor [@commission2013medical]. Staff who cannot tell the few signals that matter from the many that do not miss some of those that matter.

The same ceiling appears in the laboratory. In studies of people steering teams of robots, one person could manage at most one robot plus as many others as could be serviced while that one was left alone. When the load was very high, operators stopped attending to every robot: they placed robots in separate regions and ignored any robot in a region where no task turned up [@crandall2005validating].

## Tests

1. **untested** † One person oversees at least 100 agents doing work without automatic checks, in a setting where errors are later audited by people, such as claims handling or content moderation. The share of errors that escape is no higher than under one overseer per ten agents, because the agents' own flags reliably pick out the hard cases.
   - Basis: The only evidence is a model with small open-weight models on GSM8K and HotpotQA, in which a 2% audit share rubber-stamps (Zavattari, p. 4); the one proprietary model gave informative confidence. No study of claims handling or moderation at this ratio exists.
   - Sources: @zavattari2026one
2. **not met** † Agents absorb disturbances locally with certified error rates, so that what reaches people is a small, well-chosen remainder.
   - Evidence: No certified local error rates exist: in production, people still evaluate most agents and step in within ten steps for most of them [@pan2025measuring], and targeted review of flagged cases gained about 15 points only at small scale [@kale2025reliable].
   - Basis: No certified local error rates exist: most production agents are still evaluated by people, and targeted human review of flagged cases gains about 15 points only at small scale.
   - Sources: @pan2025measuring

## Research so far

In a model of audited agents, past a threshold of miscalibration, auditing the outputs the agents are least sure of is worse than auditing at random, and in that model, with an audit share of 2%, oversight was rubber-stamping almost whatever the calibration. Errors were correlated even across model families, because hard cases are hard for all [@zavattari2026one]. Targeted human review of cases a monitor had flagged raised detection [@kale2025reliable], the second route working at small scale. In production, people still evaluate most agents and step in within ten steps for most of them [@pan2025measuring]. The first route is starting in code: at one software firm, automated review overtook human review in coverage within months, in the same entry [@he2026ai].

So the qualified entry holds, though the direct test is still to be run. How far agents can absorb variety depends on how well their work can be checked, and on that the evidence is mixed. Neither criterion is met for work without automatic checks.
