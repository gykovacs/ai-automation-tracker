---
id: stakes-rise-with-reach
title: The wider an AI's reach, the more each error costs
source: structural
---
The more AI executes on the basis of one decision, such as a shared instruction or a pricing rule, the more an error in that decision costs, while the cost of checking it stays the same. So a check pays more as reach grows, and a decision that steers much and cannot be undone is worth an independent check even when the AI is usually right. Where decisions are small or easily reversed, it is not. This entry covers the size of the loss from one decision, not change that voids a past check.

## Example

In late July 2012, Knight Capital deployed new trading code to only seven of its eight servers. On 1 August the eighth, still running old code, sent orders that within 45 minutes produced more than 4 million trades in 154 stocks and a loss of over \$460 million [@commission2013matter].

A single command can have the same reach. On 28 February 2017 an Amazon Web Services engineer ran a routine command to remove a few servers from one storage subsystem, but one input was mistyped and a larger set was removed. The subsystems that locate every stored object in the Northern Virginia region had to be restarted, Amazon S3 there could not serve requests until they were back, and full service returned only after 1:54 in the afternoon, more than four hours later. Amazon's fix was a check that grows with reach: the tool now removes capacity more slowly and refuses to take any subsystem below its minimum [@services2017summary].

## Tests

1. **untested** Staged rollouts with automatic rollback catch at least 99% of harmful changes to high-reach decisions before those changes reach 1% of the units they govern. This is shown on published incident reviews or regulators' incident data over several years, not on benchmarks.
   - Basis: No cited study reports catch rates of staged rollouts on audited multi-year incident records; CrowdStrike is a single incident where staging was absent.
   - Sources: @crowdstrike2024external
## Research so far

That a decision's value rises with the resources it steers is classical [@rosen1982authority]. In knowledge hierarchies, likewise, the return to knowledge rises with the number of problems it solves, so the scarce knowledge sits at the top [@garicano2000hierarchies]. Reach is now visible in AI pipelines. When two vendor model updates were run on fixed credit-analysis prompts, the share of decisions that changed rose well above the within-version noise floor [@chincholikar2026version]: one decision, a provider's version change, moved every case at once. The classic outage of this kind was not AI-made but shows the remedy. After a single security content update crashed the machines running the sensor, the fixes in the root-cause analysis included deploying each new update in stages [@crowdstrike2024external].

Staging is an anchor that is not a person: a small population of real outcomes checks the change before it spreads. So the entry binds where outcomes arrive late or the decision cannot be staged, as in a strategy, a price change in a whole market or a new product. Where changes can be rolled out in steps and rolled back, the check can be automatic, and software practice may already meet the first criterion in its best operations, though no audited incident records that show it have been found. The parallel-run control for model migrations has been proposed but not yet shown to work without people [@chincholikar2026version].
