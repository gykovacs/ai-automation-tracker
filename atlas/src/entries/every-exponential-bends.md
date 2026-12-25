---
id: every-exponential-bends
title: Every exponential bends
tests_heading: capability continuing
---
Growth that looks exponential is usually the early part of an S-curve, but the shape says nothing about when it bends. Pretraining loss falls as a power law, so each doubling of compute buys less than the one before, and human text is running out. Progress has continued because new curves were stacked on top: reinforcement learning on checkable problems, longer reasoning at inference, tools and agents. Each of these also shows diminishing returns: ten times more inference compute buys a roughly fixed gain. Whether the stack as a whole saturates is open. The strongest counter-evidence is that the length of tasks agents complete has recently doubled faster, not slower.

## Example

The number of transistors on a chip doubled about every two years for nearly half a century, but in 2020 economists estimated that it took more than 18 times as many researchers to keep it doubling as in the early 1970s [@bloom2020are]. That curve had not yet bent; what it shows is the premise, that each doubling cost more than the last.

Farming shows the same premise. US yields of corn, soybeans, cotton and wheat have grown at about 1.5% a year since 1960, roughly steadily, while the effective number of researchers working to improve seed yields rose more than 23-fold for corn and soybeans between 1969 and 2009, counting only research on seed efficiency [@bloom2020are].

## Tests

1. **met** The METR 50% time horizon of the best public model grows by at least a factor of two in at least one of any two successive 12-month periods, on a fixed task suite.
   - Evidence: Met, so capability continues: the 50% time horizon is doubling every 3.6 months (95% CI 2.1–4.9), and every 1.65 months on verifiable tasks [@kinniment2026ai], after doubling about every seven months from 2019 to 2025 [@kwa2025measuring]; both are far faster than the twofold-a-year rate the test requires.
   - Basis: Reworded so that met means the bet gives way (capability continues); the same evidence now meets it. The time horizon is doubling every 3.6 months (95% CI 2.1-4.9), and every 1.65 months (95% CI 0.79-3.99) on verifiable TH2 tasks, far faster than the less-than-twofold-a-year criterion (METR Q4 2026, pp. 30-32).
   - Sources: @kinniment2026ai, @kwa2025measuring
2. **untested** On a held-out benchmark refreshed each year, the gain per tenfold increase in training plus inference compute does not halve over two successive model generations.
   - Basis: No study tracks gain per tenfold training-plus-inference compute on a refreshed held-out benchmark across generations; ord2025inference gives only a rough inference-compute exchange rate. The nearest proxy, against time rather than compute, runs against the bet: three of four capability indices show a roughly 2-3x faster trend for reasoning models, WeirdML none (Denain and Barry 2026).
   - Sources: @ord2025inference, @denain2026have
3. **untested** The time horizon passes 1,000 hours on verifiable tasks by 2029 with doubling times under six months.
   - Evidence: Untested until the period the test names ends, in 2029; so far, the doubling-time leg holds: 3.6 months overall and 1.65 on verifiable tasks, under six. The horizon leg does not yet: about 40 hours against 1,000, and the suites' longest task is 200 hours, so 1,000 cannot be measured on them [@kinniment2026ai].
   - Basis: The doubling time (3.6 months; 1.65 on verifiable tasks) is under six months, but horizons stand at about 40 hours, far from 1,000, with the 2029 deadline still ahead; the current suites top out at 200 hours, so a new suite is needed to measure 1,000 (METR Q4 2026, pp. 30-32, 69).
   - Sources: @kinniment2026ai

## Research so far

Pretraining loss falls as a power law of compute, so each doubling buys less in absolute terms [@kaplan2020scaling; @hoffmann2022training]. Public human text will be fully used between 2026 and 2032 [@villalobos2022will]. Yet the measured trend has not bent; it has steepened. The 50% time horizon doubled about every seven months from 2019 to 2025 [@kwa2025measuring]. In late 2026, frontier models reach about 40 hours on METR's pooled suite (95% interval 13 to 2,645 hours), with a doubling time of 3.6 months (95% CI 2.1–4.9) [@kinniment2026ai]. On the verifiable tasks of the new suite alone, the doubling time is 1.65 months (95% CI 0.79 to 3.99). The longest task in the suites is 200 hours, which naive extrapolation reaches in July 2027, so a horizon of 1,000 hours could not be measured on them [@kinniment2026ai]. Measured against time rather than compute, three of four capability indices are best fitted by a separate, roughly two to three times faster trend for reasoning models; the fourth, WeirdML, shows no acceleration, and the three that do are in programming and mathematics, where answers are easy to check [@denain2026have]. METR notes, though, that agents have worse judgement than experts on tasks without clear feedback, and that easy-to-run evaluations may overstate real-world capability [@kinniment2026ai]. Horizons at 80% reliability are four to six times shorter than at 50% [@kwa2025measuring].

How far from settling: the first test is met, and the third, untested until 2029, holds so far on its doubling leg, so the trend currently runs against the bet. The strongest counter-evidence is the shortened doubling time. The strongest support is METR's own caveat on tasks without feedback.
