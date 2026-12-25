---
id: only-the-person-who-wants-the-work-can-say-when-it-is-done
title: Only the person who wants the work knows how good it must be
source: structural
---
Every instruction leaves open what counts as finished and good enough: how polished, how thorough, at what cost in time and money. That rule belongs to whoever wants the result, and often it forms only when they see a draft. An AI can guess it, and it can ask, but someone must still answer and accept the result. This entry covers the rule for stopping and accepting, not background the person holds but did not say, and not cases no rule has settled.

## Example

In more than 1,600 annotated traces from seven multi-agent systems, not knowing when to stop was among the most common failures. Agents unaware of the conditions for ending the task accounted for 12.4% of the failures, and stopping before every objective was met for another 6.2%. In one system, which had no predefined workflow, agents often stopped too early; the authors link this to termination conditions being less obvious there [@cemri2025multi].

## Tests

1. **untested** † On a benchmark of open-ended tasks where each requester records, before seeing any output, when they would count the task as finished, an agent given only the task text stops at a point the requester accepts in at least 90% of tasks, as often as a human assistant given the same text.
   - Basis: No benchmark holds back requesters' own acceptance rules. In annotated agent traces, failing to recognise when to end and ending too early together make up 18.6% of failures (Cemri et al., p. 2).
   - Sources: @cemri2025multi
2. **not met** † Models meet at least 90% of the requirements a prompt leaves unstated, by default and without asking.
   - Evidence: Models met unstated requirements by default in 41.1% of cases, well for formatting and poorly for conditional requirements, and unstated requirements were about twice as likely to regress when the model or prompt changed [@yang2025prompts].
   - Basis: Models guessed unspecified requirements in 41.1% of cases (Yang et al., abstract and p. 5), far below the 90% bar.
   - Sources: @yang2025prompts
3. **untested** In field data from deployed coding or document agents, requesters accept more than 90% of tasks on the first version delivered, with no request for revision, and the share does not fall as tasks grow longer.
   - Basis: No vendor or independent study reports first-pass acceptance and revision rounds by task length.

## Research so far

Instructions to AI leave much unsaid, and the gap is not closed by writing more. Models guess unstated requirements in 41.1% of cases, and their accuracy is on average 22.6% lower when a requirement is left unstated. Stating every requirement does not solve it either: with 19 requirements written out together, gpt-4o met only 85.0% of them on average [@yang2025prompts]. Asking works better. Agents that may question the user recover most of the lost performance on underspecified coding tasks, though some models never ask [@vijayvargiya2025ambig]. Both results leave the person in the loop: the requirement is either written down or given when asked.

The theory of contracts explains why. Complete specification is often impossible, and even where possible it is often not worth the cost; parties then plan to fill in the terms later, once more is known, or leave them to a third party to settle [@hadfieldmenell2019incomplete]. How good is good enough is the classic term left open in this way. In agent traces, the failures linked to stopping are frequent, but the traces do not show whether the agent lacked the person's rule or failed to apply a rule it had [@cemri2025multi].

How far from the criterion: untested for the stopping rule itself; for unstated requirements in general, far. The strongest counter is agents that learn a person's standards over many tasks, which would leave the person to set the rule once rather than for every task.
