---
id: what-people-want-changes-and-only-they-can-say-so
title: What people want changes, and only they can say so
source: structural
---
What people want, what markets reward and what rules require keep shifting, so a specification that was right yesterday can be wrong today. Predictable change can be built into the specification, and a change in the facts can be tracked by a learning system. A change in what people want has to be noticed and reported by them. The faster such change comes, the larger the share of work that goes into renewing specifications rather than carrying them out. This entry covers change in what people want that comes from outside the AI, not change that the AI's own use causes.

## Example

Netflix paid a million dollars in 2009 for a better way to predict how users would rate DVDs, then did not put the winning method into service. Its engineers wrote that the extra accuracy did not justify the engineering effort, and that their focus had shifted: by then the firm had moved to streaming, where people pick something to watch now rather than plan a queue for the post [@amatriain2012netflix].

One person's wants move the same way. In HorizonBench, simulated users talk with an assistant over six months, about 4,300 turns, and their preferences change after life events they mention without stating the new preference; how often and how much they change is set from a 13-week study of 160 people. The best of 25 frontier models picked the current preference in 52.8% of five-option questions, and every model chose the outdated one more often than evenly spread errors would predict [@li2026horizonbench].

## Tests

1. **not met** † On a benchmark in which a user's preferences change during a long interaction without being announced, an agent detects the change from behaviour alone within as few interactions as an attentive human assistant, and then follows the new preference with at least 90% accuracy.
   - Evidence: On a close proxy, with the change implied by a mentioned life event, the best of 25 frontier models chose the current preference in 52.8% of five-option questions, against 90% required [@li2026horizonbench]; open models followed implied changes in 2.2–13.3% of cases, against 93.3% for one annotator [@reza2026personalized]. On looser memory proxies, agents reached at most 28% on multi-hop questions that require forgetting outdated facts [@hu2025evaluating], and two assistants lost 37% and 64% across sessions [@wu2024longmemeval].
   - Basis: On a close proxy, where the change is implied by a life event the simulated user mentions rather than by behaviour alone, accuracy is far below 90%: on HorizonBench the best of 25 frontier models (Claude Opus 4.5) reaches 52.8% on five-option questions, and stating the change in one sentence adds 11-22 points for two newer models (Li et al., abstract p. 1, Sec. 5.2 p. 7); open models up to 32B follow implied changes in 2.2-13.3% of cases against near-perfect following of stated ones, while one human annotator resolves 93.3% of 15 accepted items (Reza, abstract p. 1, pp. 5, 8). No benchmark with real users or a human-assistant baseline on detection speed exists; memory benchmarks on updating stated facts (LongMemEval, at most 28% on multi-hop forgetting) are a looser proxy.
   - Sources: @li2026horizonbench, @reza2026personalized, @wu2024longmemeval, @hu2025evaluating
2. **untested** In a firm, the human hours spent keeping AI specifications (prompts, rules, evaluation sets) current do not rise with the rate of change in the market or in regulation.
   - Basis: The atlas calls the cost of keeping specifications current unmeasured.
## Research so far

Models do not track changed preferences on their own. In memory benchmarks, updating facts is hard. In a pilot on 97 questions, two commercial assistants lost 37% and 64% of their accuracy when information had to be recalled across sessions [@wu2024longmemeval], and memory agents reached at most 28% on multi-hop questions that require forgetting outdated facts [@hu2025evaluating]. On the training side, methods exist that weight recent preference data more heavily when preferences drift [@son2024right]. They still need the new preference data, so someone has to supply the signal.

Two 2026 benchmarks test the first criterion with simulated users of this kind. On HorizonBench, the benchmark of the example, the best model was Claude Opus 4.5, and one added sentence stating the change raised two newer models' accuracy by 11 to 22 points [@li2026horizonbench]. In a smaller study of open models up to 32 billion parameters, stated changes were followed almost always and implied ones in only 2.2–13.3% of cases, while one annotator resolved 93.3% of the 15 items whose premise they accepted [@reza2026personalized]. A stated event should be an easier signal than behaviour alone, so on this proxy the first criterion is not met. No such test has been run with real users. The second criterion, the cost of keeping specifications current, is unmeasured.
