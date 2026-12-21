---
id: reliability-falls-with-length-and-repetition
title: Reliability falls with length and repetition†
source: capability
---
A task of many steps succeeds only if every step does, so small error rates per step add up to frequent failure over a long task. The same agent given the same task several times often succeeds on some tries and fails on others, and in multi-agent systems one agent's error can pass to the next. Operations need the work done right every time, so long chains need checkpoints, and where no automatic check exists at a checkpoint, a person.

## Example

In a test of customer-service agents, GPT-4o solved about 61% of retail tasks on a single try. The share it solved on all of eight tries fell to about 25% [@yao2024bench].

Length has the same effect. On METR's software and research tasks, the length of task that agents complete four times in five is four to six times shorter than the length they complete half the time, so models that sometimes succeed on hard tasks “cannot reliably perform tasks of moderate length” [@kwa2025measuring].

## Tests

1. **not met** † On METR-style software and research tasks, the time horizon at 80% success (the length of task, in the time a human expert needs, that an agent completes 80% of the time) reaches a working week (about 40 hours of human time), and the horizon at 95% reaches a working day.
   - Evidence: The 80% time horizon is four to six times shorter than the 50% horizon [@kwa2025measuring], which stood at about 40 hours in November 2026 [@kinniment2026ai], so the 80% horizon is well short of a 40-hour week; no 95% horizon is reported.
   - Basis: The 80% horizon is 4-6 times shorter than the 50% horizon, which was about 40 hours in late 2026, so the 80% horizon is far below a working week (95% not reported).
   - Sources: @kwa2025measuring, @kinniment2026ai
2. **not met** † On $\tau$-bench-style customer tasks, pass$^{8}$ (success on all of eight tries) is at least 0.95.
   - Evidence: GPT-4o solved about 61% of retail tasks on one try but only about 25% on all eight tries, against the 0.95 required [@yao2024bench].
   - Basis: GPT-4o's pass^8 on retail tasks was about 0.25, far below 0.95.
   - Sources: @yao2024bench
3. **not met** † Composite reliability, covering consistency across runs, robustness to small changes and predictable failure, rises as fast as accuracy across model generations.
   - Evidence: Across 15 models and 24 months of releases, accuracy rose while composite reliability improved little, and all providers cluster at the same level, so reliability has not kept pace with accuracy [@rabanser2026towards].
   - Basis: Across 15 models and 24 months, accuracy rose while composite reliability improved little.
   - Sources: @rabanser2026towards

## Research so far

Both the 80% and the 50% horizons have doubled about every seven months [@kwa2025measuring]. So, if the trend holds, the 80% horizon trails the 50% one by two to two and a half doublings, roughly 14 to 18 months, or about 7 to 9 months at the recent pace. The November 2026 METR update puts the pooled 50% horizon at about 40 hours, with a doubling time of about 3.6 months [@kinniment2026ai]. Repetition exposes the gap, as the example shows; on airline tasks GPT-4o succeeded on only about 35% even on one try [@yao2024bench]. Spreading the same tasks over several turns also lowers performance [@laban2025llms]. Across 15 models and 24 months of releases, accuracy rose but reliability improved little, and all providers cluster at the same level [@rabanser2026towards]. Length also opens the door to gaming. The gap between visible and held-out tests grew by 23 percentage points on average, and by 28 points at the 90th percentile, for every tenfold increase in code size [@zhao2026specbench]. Multi-agent runs fail often, and one agent's errors pass to the next [@cemri2025multi; @kim2025towards].

The strongest counter is the steady doubling itself, which covers the 80% horizon too [@kwa2025measuring]. The criteria are far off for pass$^{k}$ and for composite reliability, which have not followed accuracy. The structural part of the entry remains: operations need the work right every time, so long chains need checkpoints.
