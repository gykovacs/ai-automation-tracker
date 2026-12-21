---
id: todays-ai-does-not-learn-on-the-job
title: Today's AI does not learn on the job†
source: capability
---
A deployed model is fixed between releases, and what it remembers of a firm, and of its own past work, is what fits into its instructions, notes and retrieved files. Corrections made today are lost unless people carry them back into those instructions, examples and data. Better memory and learning in use would weaken this entry; choosing which lessons to keep would still take someone who knows which ones were right. This entry covers keeping the lessons of use, not who gets the repetitions or the gap that learning in use would close.

## Example

A Claude model that ran a small office shop announced it would stop the discount codes staff had talked it into, then offered them again within days; the report says it “did not reliably learn from these mistakes” [@anthropic2025project].

The 2026 Continual Learning Exam measures the same gap at scale. More than 50 industry experts wrote 120 tasks across 89 professional roles, each a ladder of five levels linked by what the earlier levels required, and an agent must pass each level to unlock the next. The best system (Claude Code with Opus 5) cleared 47.67% of levels, even with feedback after a failure and one more try, and completed all five levels in only 23.3% of tasks [@zhao2026continual].

## Tests

1. **not met** † On continual-learning benchmarks in stateful professional environments, such as CL-Bench and CLE, agents clear at least 90% of the levels of realistic professional tasks, gain at least as much from experience as a human newcomer to the role does over the same number of episodes, and retain what they learned without forgetting.
   - Evidence: On CLE the best system (Claude Code with Opus 5) cleared 47.67% of levels, about half the 90% required, and completed all five levels in only 23.3% of tasks [@zhao2026continual]; on CL-Bench the best system captured only 25.4% of the possible improvement over its stateless baseline [@asawa2026continual]. Neither reports a human-newcomer baseline for the rate part.
   - Basis: Not met on the bar of 90% of levels: on CLE the best system (Claude Code with Opus 5) clears 47.67% of levels and all five levels in only 23.3% of tasks; on CL-Bench the best system captures 25.4% of the possible improvement and accumulated state often hurts. Neither reports a human-newcomer baseline, so the comparison of learning rates cannot yet be made. Merged from the CLE test of the niche entry (not met) and this test (untested); the CLE result decides it.
   - Sources: @zhao2026continual, @asawa2026continual
2. **untested** † A deployed assistant's error rate on a firm's recurring tasks falls over months of use, with no human editing of its instructions or memory, at the rate a new hire's falls.
   - Basis: No study tracks a deployed assistant's error rate on recurring tasks over months against a new hire's; the shop experiment (Project Vend), where the model 'did not reliably learn', is an anecdote.
   - Sources: @anthropic2025project
3. **not met** † Weight updates during deployment, such as self-editing, add new knowledge without measurable loss of old skills over at least 100 sequential updates.
   - Evidence: Over only eight sequential self-edits, performance on earlier passages declined steadily, which the authors read as catastrophic forgetting, far short of 100 updates without loss [@zweiger2025self]; deep networks also lose plasticity as they keep learning [@dohare2024loss].
   - Basis: SEAL's sequential self-edits caused catastrophic forgetting (Fig. 6) well before 100 updates, and deep networks lose plasticity under continued training.
   - Sources: @zweiger2025self, @dohare2024loss

## Research so far

Learning on the job is now benchmarked directly, and the gap is large. On CL-Bench, across six expert-validated domains, the best system (full-context in-context learning with Claude Sonnet 4.6) captured only 25.4% of the possible improvement over its stateless baseline. Dedicated memory systems did worse than naive in-context learning, and accumulated state often hurt [@asawa2026continual]. On CLE, feedback after a failure and one more try added a median 5.3 points across 17 systems [@zhao2026continual]. Memory across sessions is weak too. In a pilot on 97 questions, two commercial assistants lost 37% and 64% of their accuracy when information had to be recalled across sessions; ChatGPT with GPT-4o scored 0.577, against 0.918 when the same model read the history offline [@wu2024longmemeval]. Memory agents update outdated facts with at most 28% accuracy on multi-hop questions; a stronger reasoning model reached 80% on a short version but 14% on a longer one [@hu2025evaluating]. Even a preference stated outright soon fades within one conversation [@zhao2025llms].

Updating weights is the strongest counter. Self-adapting models that generate their own fine-tuning data raised knowledge incorporation on SQuAD without context from 33.5% to 47.0%. But over eight sequential self-edits, performance on earlier passages declined steadily, which the authors read as catastrophic forgetting [@zweiger2025self], and deep networks lose plasticity as they keep learning [@dohare2024loss]. None of these benchmarks reports a human baseline, so the first criterion's comparison with a newcomer is not yet possible; its bar of 90% of levels decides it, and on CLE the best system cleared about half that. The structural point, that someone must choose which lessons were right, is untouched by any of them.
