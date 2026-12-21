---
id: some-data-cannot-be-shared
title: Some data cannot be shared
source: institutional
---
Privacy law, trade secrets, confidentiality agreements and rules against exchanging information with rivals keep much of a firm's information away from outside models. Models run inside the firm, or trained without moving the data, can use some of it, but someone inside must then prepare the data, adapt and check the model, and answer for its use. Where neither is possible, the work that needs the data stays with the people allowed to see it.

## Example

In 2023 Samsung found that staff had put confidential company material, including source code, into ChatGPT, and temporarily banned generative AI on company devices while it built an in-house tool for its own staff [@moore2023samsung].

Hospitals meet the same limit. Under an agreement from September 2015, the Royal Free London NHS Foundation Trust let DeepMind process about 1.6 million partial patient records, not pseudonymised, to test Streams, an app for detecting acute kidney injury [@office2017royal]. In 2017 the Information Commissioner found that patients would not reasonably have expected their data to go to a third party to test a new app, that processing so many records was not necessary and proportionate, and that the processing did not fully comply with data protection law, and asked the trust to sign an undertaking [@office2017royal]. Data the trust held for patients' care could reach an outside developer only on terms the law allowed, and the trust had to answer for them.

## Tests

1. **not met** † Models trained with formal privacy guarantees, such as differential privacy (a bound on how much any one record can change the model; a smaller $\varepsilon$ is stricter) with $\varepsilon$ $\leq$ 2, or federated across firms, perform within 2 points of non-private models of the same size and vintage on standard and domain benchmarks.
   - Evidence: VaultGemma ($\varepsilon \leq 2$) scored 11.24 against 39.75 for the non-private Gemma3 1B on TriviaQA and 26.45 against 38.31 on ARC-C, gaps of about 12–29 points against the 2 allowed [@sinha2025vaultgemma].
   - Basis: VaultGemma (epsilon <= 2) scores 11.24 vs 39.75 on TriviaQA and 26.45 vs 38.31 on ARC-C against non-private Gemma3 1B, far beyond 2 points.
   - Sources: @sinha2025vaultgemma
2. **untested** In regulated sectors, AI tasks that need confidential data run from start to finish with no insider who prepares the data, adapts the model or answers for its use, and regulators accept them.
   - Basis: No study measures end-to-end confidential-data tasks without an insider, or regulators accepting them; it is as much a question of law as of capability.

## Research so far

Private training works, but at a large cost in capability. VaultGemma, a 1-billion-parameter model trained from scratch with sequence-level differential privacy ($\varepsilon$ $\leq$ 2.0), performs about like non-private models of five years earlier [@sinha2025vaultgemma]. On TriviaQA it scores 11.24, against 39.75 for the non-private Gemma3 1B, and on ARC-C 26.45 against 38.31 [@sinha2025vaultgemma]. Federated learning can bring models to data that cannot be moved [@kairouz2019advances], but it still needs the data holder to prepare the data and answer for its use. The answer firms most often choose is neither: they run a model inside their own cloud or premises under confidentiality contracts, as Samsung did in the example. The inside work that needs is set up once for a firm and a system, not repeated for each case, so where a model can run inside the firm this limit is small, and that tells against the entry. The first criterion is far from met. The second is a matter of law as much as of capability.
