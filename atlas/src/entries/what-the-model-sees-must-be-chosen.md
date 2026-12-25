---
id: what-the-model-sees-must-be-chosen
title: Someone must choose what the model sees
source: structural
---
A model sees only what is put before it at each step, and today it uses long inputs less reliably than short ones†: facts in the middle of a long input are often missed. So someone, or something, has to choose what the model sees at the moment of decision. A retrieval system can choose by similarity, but choosing by relevance means knowing what the decision is for. Larger windows ease the limit of size, not the limit of relevance. This entry covers written knowledge that must be selected, not knowledge that was never written.

## Example

When the document holding the answer was placed in the middle of 20 retrieved documents, GPT-3.5-Turbo answered worse than when it was given no documents at all. Giving it more than 20 documents hardly helped [@liu2023lost].

Choosing by relevance is harder than choosing by size. The leading retriever on a standard benchmark scored 59.0 there but 18.3 on real questions from sites such as StackExchange, where the useful documents were those an expert answer had cited and could be found only by reasoning about what the question needed, not by matching its words [@su2024bright].

## Tests

1. **not met** † Size: on non-literal long-context tests such as NoLiMa, models keep at least 90% of their short-context score at 128,000 tokens and more, and their effective context equals the claimed one.
   - Evidence: On NoLiMa, GPT-4o fell from 99.3% to 69.7% already at 32,000 tokens, about 70% of its short-context score against the 90% required [@modarressi2025nolima]; of models claiming at least 32,000 tokens, only half held up at that length [@hsieh2024ruler]; and a 2026 benchmark of 46 models still found effective context shorter than claimed, though its top model was nearly length-insensitive on natural documents [@chen2026longbench].
   - Basis: On NoLiMa, GPT-4o fell from 99.3% to 69.7% at 32K, and effective lengths are far below claimed (GPT-4.1: 16K of 1M); a 2026 sweep of 46 models still finds effective context shorter than claimed, though the top LongBench Pro model is nearly length-insensitive on natural documents.
   - Sources: @modarressi2025nolima, @hsieh2024ruler, @chen2026longbench
2. **not met** † Relevance: on reasoning-intensive retrieval, where relevance depends on the need and not on surface similarity, retrievers reach the scores they reach on ordinary retrieval (about 0.6 nDCG@10, a standard score from 0 to 1 for the quality of the top ten results). Context compacted for one question still serves the questions that come later, better than random deletion.
   - Evidence: On BRIGHT the leading retriever scored 18.3 nDCG@10 against 59.0 on a standard benchmark [@su2024bright], and the best 2026 pipeline reached 46.8, still short of about 0.6 [@sun2025diver]; compacted context served later questions no better than random deletion on text corpora [@yao2026evaluating].
   - Basis: On BRIGHT the leading retriever at release scored 18.3 nDCG@10 (59.0 on a standard benchmark), with query reasoning adding at most 12.2 points (Su et al.); by 2026 a multi-stage pipeline with LLM query expansion and reranking reaches 46.8 (31.9 on original queries) (Sun et al., abstract p. 1, Tables 2-3 p. 7), still well below about 0.6. For sentence selection on text corpora, compacted context served later questions no better than random deletion; on agent trajectories it beat random by 22 points but stayed far below the full context (Yao et al., pp. 1, 7, 31).
   - Sources: @su2024bright, @sun2025diver, @yao2026evaluating
3. **untested** † Over a realistic sample of firm tasks, the share of tasks that fail for lack of context falls below 5% without people curating the context. Business deployment reports would show this as context no longer constraining use.
   - Basis: Only qualitative evidence exists that 'context constrains sophisticated use'; no study measures the share of tasks that fail for lack of context.
   - Sources: @appel2025anthropic

## Research so far

Size is improving but not solved. Of models claiming at least 32,000 tokens, only half held up at 32,000 [@hsieh2024ruler]. When the answer is not a literal match, 11 models fell below half their short-context score at 32,000 tokens, and GPT-4o fell from 99.3% to 69.7% [@modarressi2025nolima]. On realistic long tasks, the best model answering directly scored 50.1%, against 53.7% for experts with 15 minutes; a reasoning model reached 57.7% [@bai2024longbench]. A 2026 benchmark of 46 models still found effective context shorter than claimed [@chen2026longbench].

Relevance is the structural half, and the evidence supports it. On the benchmark of the example, reasoning about the query added up to 12.2 points [@su2024bright]. By 2026 a pipeline that rewrites queries with a language model and reranks the results reached 46.8, and 31.9 on the original queries, still well short of the standard-benchmark level [@sun2025diver]. When agents kept the sentences needed for the question at hand, the result served later questions no better than random deletion on text corpora. On recorded agent trajectories it did better, by about 22 points, but stayed far below the full context [@yao2026evaluating]. What matters later depends on ends not yet known, so choosing context means knowing what the work is for. On the third criterion, an analysis of business API traffic concludes that “context constrains sophisticated use” [@appel2025anthropic], but no study counts the share of firm tasks that fail for lack of context, so it is untested.
