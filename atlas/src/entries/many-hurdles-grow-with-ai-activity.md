---
id: many-hurdles-grow-with-ai-activity
title: Many hurdles grow with AI activity
source: structural
---
More AI activity produces more decisions, more collisions, more output to check, more artefacts to maintain and a faster-moving world, and replacing juniors with AI shrinks the supply of trained experts and fresh human works. The attention needed per unit of output falls, but where output grows faster, the total rises: Jevons' paradox, applied to human attention. After AI coding tools, far more code was written [@he2025speed], and in a telemetry study of GitHub developers, interactive coding agents raised lines of code by 958% but releases by only 20%, while developers deleted 12.2 times as many lines as before and added 7.0 times as many: AI lets them try far more, and human review filters most of it out [@demirer2026writing]; scientists using language models post more papers whose polish says less about their quality [@kusumegi2025scientific]. Capability wears some hurdles down while activity builds others up, and keeping agents under control may grow with capability itself. Hurdles that rest on a stock that feeds itself, such as trust, the supply of trained experts or the flow of fresh human work, may hold for a while and then give way quickly once activity has run them down. The result is a race, not a march. This entry covers how the total demand on human attention scales with output.

## Example

From January to August 2026, arXiv's mathematics listings rose by a third over the same months of 2025, from 35,307 to 47,127, about 12% above a counterfactual built from other fields, and single-author submissions rose by 55%. arXiv had already tightened who may post, citing an “unsustainable increase in nonscientific submissions”, higher rejection rates and the burden on its staff; the authors stress that their method finds the surge, not the share caused by AI [@nee2026generative].

Across 168,553 authors on arXiv, bioRxiv and SSRN, those who began drafting with language models posted 36.2%, 52.9% and 59.8% more preprints a month than comparable non-adopters. In human-written papers, more complex prose went with a higher chance of publication; in papers written with a model the relation reversed, so polish stopped signalling merit, and reviewers had more to sort on substance [@kusumegi2025scientific].

## Tests

1. **untested** Human checking effort per accepted unit of output falls by at least as much as output rises. Test: review hours per merged change stay constant or fall as AI-assisted changes double, in repository panels.
   - Basis: No panel reports review hours per merged change. Nearest proxy, one vendor report, not peer-reviewed: merged PRs per developer +16.2%, average time in review +199.6%, PRs merged with no review +31.3% (Faros 2026, pp. 5, 10, 17); elapsed time, not reviewer hours, and AI-assisted changes did not double. Code volume rose far more than releases.
   - Sources: @he2025speed, @demirer2026writing, @ai2026ai
2. **untested** Self-feeding stocks (trust, trained experts, fresh human works) decline linearly with AI use, with no threshold, in panel data.
   - Basis: No threshold for a self-feeding stock has been measured.

## Research so far

Code volume rose far more than shipped work after AI tools. In open-source projects, code volume rose after adoption while warnings and complexity stayed high [@he2025speed]. In vendor telemetry, time in review, merges with no review at all and bugs per developer all rose with AI adoption; this is elapsed time rather than reviewer hours, and the report is not peer-reviewed [@ai2026ai]. Hiring of young workers is falling in AI-exposed occupations where AI substitutes [@brynjolfsson2025canariesb], which shrinks the stock of future checkers. The strongest counter is a null maintenance trial [@borg2025echoes], which suggests that AI-written code need not be harder for the next developer to change, at least for a small feature in the short term. No threshold for a self-feeding stock has been measured, so the second criterion is untested too.
