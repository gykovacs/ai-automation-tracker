---
id: steering-agents-is-a-scarce-skill
title: Steering agents is a scarce skill
source: structural
---
Directing many AI agents well is a leadership skill: setting goals, splitting work, judging output, knowing when to step in. It can be measured, it appears to be largely the same skill as leading people, and people differ widely in it. Good leaders are scarce, so the number of agents an organisation can use well is limited by how many such people it has, not by how many agents it can run. This entry covers how many people can direct agents well, not how much variety one controller can absorb.

## Example

In a Harvard experiment, 249 people led teams of AI agents through puzzles in which each member held different clues. A good leader (one standard deviation above average) solved 53% of the puzzle questions and a poor one 10%, averaged over their AI and human teams, and the same people's scores leading human teams tracked their scores with agents closely [@weidmann2025measuring].

In interviews with 14 developers who run coding agents in parallel, most ran two to four at once, three most often, and many arranged their screens so that one glance reached every agent. In a lab study of 16 developers, a tool that tracked the agents and pointed to those waiting for input raised the peak from 2.31 to 3.25 agents [@long2026parallelpilot]. What held the number down was how many agents a person could follow.

## Tests

1. **untested** A measured span of control: one median knowledge worker steers 20 or more concurrent agents on real work for a month. Defect and rework rates must be no worse than with 2 to 3 agents, judged by blinded reviewers.
   - Basis: No study reports how many agents one person can steer before quality falls. The nearest proxy: most of 14 interviewed developers ran two to four coding agents at once, three most often, and a supervision tool raised peak concurrency from 2.31 to 3.25 in a lab study of 16, without a quality measure (Long et al., pp. 6, 17).
   - Sources: @weidmann2025measuring, @wilmers2026employment, @long2026parallelpilot
2. **untested** Steering skill, measured by an AI-leadership test, becomes cheap to train. A one-week course raises the bottom quartile to the median, so the skill stops being scarce.
   - Basis: Weidmann et al. measure the skill and its spread but test no training intervention.
   - Sources: @weidmann2025measuring
3. **untested** † Agents need no steering: agent-to-agent orchestration without human goal-setting matches human-steered teams on multi-day projects judged by clients.
   - Basis: No study compares unsteered agent-to-agent orchestration with human-steered teams on multi-day client-judged projects.
   - Sources: @wilmers2026employment

## Research so far

Skill in leading AI agents can be measured, and it tracks skill in leading people. In that study, which was preregistered, the leaders were also randomly assigned to six human teams. Their AI-test scores correlated 0.81 (disattenuated) with their causal contribution to human teams, and 0.69 after controlling for hard skills [@weidmann2025measuring]. A leader one standard deviation above average raised team performance by about 0.65 standard deviations [@weidmann2025measuring]. The best leaders asked more questions and scored higher on social and fluid intelligence. So the skill is real and varies widely.

In deployment, at one AI developer, the share of time spent on meta-work for agents, such as writing specifications and reviews for them, is rising [@wilmers2026employment].

How far from the criterion: no study reports how many agents one person can steer before quality falls. The developer studies of the example did not measure quality against the number of agents [@long2026parallelpilot]. The Weidmann task uses AI agents as team members in a puzzle, not as workers on long projects, so it shows the skill is shared but not how far it scales. The strongest counter is that agents are getting better at working alone, on ever longer tasks [@kinniment2026ai]. Longer autonomy means fewer interventions per agent, which raises the span even if the skill stays scarce.
