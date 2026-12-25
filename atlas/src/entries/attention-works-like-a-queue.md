---
id: attention-works-like-a-queue
title: Attention works like a queue
source: structural
---
Requests for a person's judgement arrive unevenly. When the people who must answer are busy most of the time, waiting times grow slowly at first and then explode as they near full load [@kingman1961single]. Each switch between tasks costs time [@monsell2003task] and leaves attention behind on the last one [@leroy2009is], and frequent interruptions raise stress and effort even when people keep pace [@mark2008cost]. Models write far faster than people read: people process information at about ten bits per second [@zheng2024unbearable], so a chain of agents that multiplies the messages a person must read is paced by reading, not writing. The human pool therefore needs slack, and adding a little more AI activity to a nearly full pool can stall the whole system suddenly. Such thresholds have been measured only for queues outside AI; none has been measured for AI. This entry covers how load turns into delay, not that the reasons share one pool of people.

## Example

A simulation of a hypothetical acute hospital in England found that bed shortages begin to appear once average occupancy passes about 85%, and that at 90% or more a hospital faces regular shortages and periodic crises, though on average beds are still free [@bagust1999dynamics].

Real wards show such a threshold. In the discharge records of 82,280 high-risk patients in 83 German hospitals in 2004 and 2005, departmental occupancy had no measurable effect on deaths in the first seven days below a tipping point of about 92.5%, but above it the risk of death rose, and occupancy accounted for one in seven deaths among the patients who met it. The authors trace the tipping point to staff who have used up their slack and are forced to ration care [@kuntz2015stress].

## Tests

1. **untested** In code-review or approval data, waiting time does not rise convexly as reviewer utilisation approaches 90%. Test: fit a Kingman-type curve to time-to-first-review against reviewer load.
   - Basis: No study fits queueing curves to AI review data. Nearest proxy: in vendor telemetry on 22,000 developers, median time to first review rose 156.6% while merged PRs per developer rose 16.2% (Faros 2026, pp. 10, 17), which fits a queue, but reviewer load is not measured.
   - Sources: @kingman1961single, @ai2026ai

## Research so far

Heavy-traffic queueing gives waiting times that explode as utilisation nears one [@kingman1961single]. Switch costs are real [@monsell2003task], and attention residue lowers performance on the next task [@leroy2009is]; neither could be read in full, so no numbers are used. In one experiment, interrupted people worked faster, at the cost of stress and effort [@mark2008cost]. An idle share of about 80% in agent sessions fits agents queueing for people, though interactive sessions are also idle by design while a person reads or thinks, so it does not show a queue [@wilmers2026employment]. Agent-authored pull requests, most of them merged and many only after human changes, feed the review queue as human ones do [@watanabe2026use]. In vendor telemetry, the median wait for a first review rose 156.6% between each team's quarters of lowest and highest AI adoption [@ai2026ai]. That fits a queue, but reviewer load was not measured, so no curve can be fitted.

Where the load grows steadily rather than in bursts, the pool can stretch, and the strain shows in thinner checks rather than longer waits. At ICLR, a machine-learning conference, reviewed submissions rose from 1,565 in 2019 to 19,474 in 2026, and reviews written from 4,764 to 75,859, so reviews per paper stayed near four, partly because from 2025 every submission needed an author registered to review. Per-report measures did not keep up: mean review length fell from its 2022 peak of 507 words to 439 in 2026, and mean reviewer confidence fell from 3.77 to 3.62. The author notes that this is not a causal test, because the growth in submissions, the reviewing rule and a trial of AI feedback on reviews coincide [@gan2026execution].

No study has fitted queueing curves to AI review data. The criterion is untested.
