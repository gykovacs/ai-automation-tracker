---
id: ai-does-not-reliably-know-when-it-is-wrong
title: AI does not reliably know when it is wrong†
source: capability
---
Handing hard cases to people works only if the AI can tell which cases are hard. Language models are trained and scored in ways that reward a confident guess over an admission of doubt, so their errors often come without a warning. Then either everything is checked, which costs people's time, or some errors pass unseen.

## Example

In 2023 two New York lawyers filed a brief citing court decisions that ChatGPT had invented. When one of them asked it whether one of them was real, it said the case “does indeed exist” and could be found on Westlaw and LexisNexis. The court fined the lawyers \$5,000 [@castel2023mata].

Mathematics shows the same blindness. When human judges graded eleven models' proofs for the 2025 USA Mathematical Olympiad, all but four scored below 5% of the points; yet the models “almost always claimed to have solved the problems”, while human contestants usually know whether they have [@petrov2025proof].

## Tests

1. **not met** † A frontier model's stated confidence is calibrated, with expected calibration error (the average gap between stated confidence and actual accuracy) below 0.05, on out-of-distribution professional tasks. Selective deferral at 90% coverage cuts its error rate below that of expert reviewers.
   - Evidence: No result reaches an expected calibration error of 0.05 out of distribution: GPT-4o's stated confidence sat consistently above its accuracy [@wei2024measuring], a model scoring 96.8% on MATH-500 ranked right above wrong answers barely better than a coin flip [@han2026limits], and five small open-weight models gave near-constant confidence, the one proprietary model only modestly informative confidence [@zavattari2026one]. All are general-benchmark proxies.
   - Basis: Models consistently overstate confidence and no cited result reaches ECE 0.05 out of distribution; confidence barely ranks right above wrong answers on MATH-500. The evidence comes from general benchmarks (SimpleQA, GSM8K, MATH-500), a proxy for out-of-distribution professional tasks.
   - Sources: @wei2024measuring, @han2026limits, @zavattari2026one
2. **not met** † On an abstention benchmark of unanswerable, underspecified and outdated questions, the model abstains on at least 90% of the items it should, with no special system prompt.
   - Evidence: Across 20 models and 20 datasets, abstention remained unsolved and did not improve with scale, and reasoning training lowered it by 24% on average [@kirichenko2025abstentionbench].
   - Basis: AbstentionBench finds abstention unsolved across 20 models and 20 datasets, not improved by scale and worsened 24% by reasoning training.
   - Sources: @kirichenko2025abstentionbench
3. **not met** † On short factual questions where abstaining is allowed, fewer than 5% of answers are wrong, without a large fall in the share answered.
   - Evidence: On SimpleQA, GPT-4o answered 60.8% of questions wrongly and Claude 3.5 Sonnet 36.1% [@wei2024measuring]; in 2025 a model that declined 52% still answered 26% wrongly, against the 5% allowed [@openai2025language].
   - Basis: On SimpleQA the best-reported models give 36-61% wrong answers (GPT-4o 60.8%, o1-preview 48.1%, Claude 3.5 Sonnet 36.1% while declining 35%); in 2025 gpt-5-thinking-mini still gave 26% wrong answers while abstaining on 52%, and o4-mini 75% wrong (OpenAI, SimpleQA table).
   - Sources: @wei2024measuring, @openai2025language

## Research so far

Models know something about what they know, but they overstate it. On SimpleQA, GPT-4o answered 38.2% of questions correctly, 60.8% wrongly and declined only 1.0%. Its stated confidence rose with accuracy but sat consistently above it [@wei2024measuring]. Abstention helps but does not close the gap: in 2025 a newer model declined 52% of the same questions and still answered 26% wrongly, against 75% wrong for an older model that declined 1% [@openai2025language]. Abstention is not solved by scale, and in two comparisons of reasoning models with their base models, reasoning training lowered abstention by 24% on average [@kirichenko2025abstentionbench]. High accuracy can coexist with blind confidence: a 2026 model answered 96.8% of MATH-500 correctly, yet its confidence ranked a right answer above a wrong one barely more often than a coin flip. Errors shared by two models usually kept high confidence, so peer review by another model missed them [@han2026limits]. Five small open-weight models gave near-constant, useless confidence; the one proprietary model tested gave modestly informative confidence [@zavattari2026one]. Benchmarks scored right-or-wrong reward guessing over admitting doubt [@kalai2025language]. In a professional use, leading legal research tools gave hallucinated answers between 17% and 33% of the time [@magesh2025hallucinationfree].

The strongest counter is that larger models are better calibrated [@wei2024measuring], that a second look catches many errors on easy questions [@han2026limits], and that one proprietary model tested already gives modestly informative confidence [@zavattari2026one]. The state of the art is still far from the criteria. No result read reaches an expected calibration error of 0.05 out of distribution, and errors are most hidden on exactly the hard cases a hand-off rule must catch.
