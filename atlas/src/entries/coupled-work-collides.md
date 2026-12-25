---
id: coupled-work-collides
title: Tasks that depend on each other get in each other's way
source: structural
---
Coordination costs come from how the parts of the work depend on one another. Agents working at the same time on parts that depend on each other produce conflicting results, and each conflict has to be found and reconciled. More agents help on parts that are independent and add conflicts on parts that are not, so the coupling of the work, not the number of agents, limits what parallel agents can gain.

## Example

The makers of the coding agent Devin illustrate the risk with a hypothetical: split “build a Flappy Bird clone” between two sub-agents, and one may build a background that looks like Super Mario Bros., the other a bird that does not look or move like the one in Flappy Bird, leaving a third agent to fit the two together [@yan2025don]. In controlled tests, adding agents cut performance on sequential planning by 39% to 70% [@kim2025towards].

Anthropic's research system, in which a lead agent starts three to five sub-agents in parallel, cut research time by up to 90% on complex queries, which split into separate searches. Given vague instructions, the sub-agents got in each other's way: asked about the semiconductor shortage, one explored the 2021 car-chip crisis while two others duplicated each other's work on 2025 supply chains. Its builders judge that most coding tasks have fewer truly parallel parts than research [@anthropic2025we].

## Tests

1. **not met** † N agents working in parallel on coupled work, such as shared files or sequential plans, achieve at least N/2 speed-up, with integration failures no more frequent than in a human team of the same size.
   - Evidence: Far from an N/2 speed-up: two coding agents on possibly conflicting features succeeded about 30% less often than one [@khatua2026cooperbench]; on sequential planning, adding agents cut performance by 39–70% at the same token budget [@kim2025towards]; frameworks failed on 41–86.7% of runs [@cemri2025multi]; and structured branch-and-merge took longer (2,080 against 1,804 s; 1,583 against 693 s) [@geng2026effective]. No human-team comparison exists.
   - Basis: On coupled, sequential planning tasks, adding agents cut performance by 39-70% at the same token budget (Kim et al., pp. 3, 11), and multi-agent frameworks failed on 41-86.7% of runs. On 600+ coding tasks with potentially conflicting features, two agents succeeded about 30% less often together than one agent doing both (Khatua et al., p. 1). With structured branch-and-merge, multi-agent coding gained accuracy but took longer, not less time (Sonnet 4.5: 2,080 vs 1,804 s on PaperBench; 1,583 vs 693 s on Commit0-Lite; Geng and Neubig, Table 2, p. 5), so there is no N/2 speed-up. No study gives the human-team comparison.
   - Sources: @kim2025towards, @cemri2025multi, @khatua2026cooperbench, @geng2026effective
2. **not met** † Multi-agent systems beat the best single agent on sequential planning benchmarks.
   - Evidence: On sequential planning every multi-agent variant did worse than the single agent, by 39% to 70% [@kim2025towards]; the gains with structured multi-agent coding come from decomposable shared-code tasks, not sequential planning [@geng2026effective].
   - Basis: Every multi-agent variant did worse than the single agent on sequential planning (-39% to -70%; Kim et al.). The counter-example of structured multi-agent coding (Geng and Neubig, Table 2) is on decomposable shared-code tasks, not sequential planning benchmarks.
   - Sources: @kim2025towards

## Research so far

Across six benchmarks, multi-agent set-ups gained as much as +80.8% on finance tasks that split into parts. Once a single agent passed about 45% accuracy, adding agents made results worse. Independent agents amplified errors 17.2 times, and central coordination contained this to 4.4 times [@kim2025towards]. Seven popular multi-agent frameworks failed on 41% to 86.7% of runs [@cemri2025multi]. On over 600 coding tasks in which two agents implement features that may conflict, agents succeeded about 30% less often together than one agent doing both [@khatua2026cooperbench]. With a manager, isolated workspaces and merges gated by tests, two to four coding agents beat a single agent on accuracy, 63.3% against 57.2% on PaperBench with Claude Sonnet 4.5, but took longer, not less time: 2,080 against 1,804 seconds there, and 1,583 against 693 seconds on Commit0-Lite [@geng2026effective].

So the coupling of the work, not the number of agents, sets the limit. Neither criterion is met. The strongest counter is that architecture matched to the task helps, and a predictive model picked the best architecture for 87% of held-out configurations [@kim2025towards]; structured branch-and-merge raises accuracy on shared code, though not speed [@geng2026effective]. That moves the human work to deciding how to split the work.
