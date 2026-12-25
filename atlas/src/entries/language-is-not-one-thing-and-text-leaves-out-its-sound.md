---
id: language-is-not-one-thing-and-text-leaves-out-its-sound
title: Local language is the least written down
source: structural
---
Language varies by time, region, profession, firm and team, and the local varieties are the least written down, so a model trained mostly on public text fits them worst. Intent reaches the AI through language, so misreading what “urgent” or “done” means in a team is a mistake about what is wanted, not only about words. Only the people who use a local variety can tell the AI what its words mean there. Whether communities also drift away from AI's style on purpose, which would keep the gap open, is contested.

## Example

In 2017 a Palestinian construction worker posted a photo of himself by a bulldozer captioned, in colloquial Arabic, “good morning”. Facebook's machine translation rendered it “hurt them” in English and “attack them” in Hebrew, and Israeli police arrested and questioned him for hours; no Arabic-speaking officer had read the post [@hern2017facebook].

## Tests

1. **not met** † On dialect, low-resource language and culturally specific benchmarks, such as VALUE, EnDive and Global-MMLU's culturally sensitive subset, the gap between the best model's scores on standard and on non-standard or low-resource varieties falls below 2 points.
   - Evidence: Gaps exceed 2 points: Claude 3.5 Sonnet scored 88.45% on standard and 67.18% on Jamaican English Winograd items [@gupta2025endive]; GPT-4o scored 0.832 against 0.716 on AAVE [@lin2024assessing], and the VALUE benchmark documents dialect gaps [@ziems2022value].
   - Basis: Gaps exceed 2 points for frontier models: Claude 3.5 Sonnet 88.45% vs 67.18% on Jamaican English WSC, GPT-4o 0.832 vs 0.716 on AAVE.
   - Sources: @gupta2025endive, @lin2024assessing, @ziems2022value
2. **not met** † When rewriting workplace text, models preserve dialect and cultural markers at the rate human editors do, with an identity erasure rate near zero.
   - Evidence: When professionalising Indian, Singaporean and Nigerian English, models erased 10.26% of cultural markers on average (3.5–20.5% by model), far from near zero; no human-editor rate has been reported [@navneet2026ai].
   - Basis: Models erase 10.26% of cultural markers on average (3.5% to 20.5% by model) when professionalising Indian, Singaporean and Nigerian English, far from near zero; no human-editor rate is reported.
   - Sources: @navneet2026ai

## Research so far

Gaps on dialects are documented [@ziems2022value; @lin2024assessing; @gupta2025endive], and so is the Western tilt of evaluation itself. 28% of MMLU questions need culturally sensitive knowledge, and 84.9% of its geographic questions concern North America or Europe [@singh2024global]. When models “professionalise” text written in Indian, Singaporean and Nigerian English, they erase 10.26% of cultural markers on average (3.5% to 20.5% by model), while keeping the meaning [@navneet2026ai]. Rewriting by language models reduces the variance of writing complexity by 21–50% [@sourati2025shrinking]. These results measure how far models fit public varieties. No benchmark tests firm- or team-specific usage, which is the entry's core case.
