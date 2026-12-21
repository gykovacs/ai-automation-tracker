---
id: the-physical-world-is-automated-slowly
title: The physical world is automated slowly†
source: capability
---
Building, repairing, caring and moving things are today automated far more slowly than thinking work. Optimistic forecasts have the stock of robots doubling about once a year, which is fast, but from a small base, so the doing lags the thinking for years. Where the thinking is automated and the doing is not, the doing becomes the bottleneck, and its share of costs and jobs rises. Where work is mostly done on screens, this limit does not apply.

## Example

The International Energy Agency estimates that about one in five planned data centre projects could be at risk of delay if grid constraints are not addressed, and waiting times for transformers and cables have doubled in three years [@agency2025energy]. The thinking runs in software, but the buildings, power lines and transformers that carry it are built at the pace of physical work.

In 2025 almost 6,900 humanoid robots were sold worldwide, and many were offered for testing, research and pilot projects rather than for commercial use [@robotics2026world]. Even a yearly doubling from so small a base takes years to matter.

## Tests

1. **not met** † A general-purpose robot completes at least 80% of a standard list of household or warehouse tasks in sites it has never seen, at least half as fast as a person, in independent trials.
   - Evidence: Against the 80% bar, in simulation the BEHAVIOR Challenge winner completed 48.2% of 100 tasks [@he2026wam]; real homes were tested only in three of the developer's own [@intelligence2025vision], and demonstrated robots run two to ten times slower than people [@riviere2026where].
   - Basis: No independent real-world trial on a standard task list exists. The best standard list result is in simulation: in the 2026 BEHAVIOR Challenge (100 household tasks, private test instances, time limit 1.5x mean human time) the winner completed 48.2% of tasks in full and the runner-up 41.2% (He et al., Table 4, p. 14). In real homes, the best result covers three unseen homes in the developer's own trials, scored by partial progress; developers' demos show household robots two to ten times slower than people (Riviere and Denain, sect. 2).
   - Sources: @intelligence2025vision, @he2026wam, @riviere2026where
2. **not met** General-purpose robots are deployed at a scale of at least a million units outside factory cells, at a cost per working hour below the local minimum wage.
   - Evidence: The 4.66 million robots in service are narrow industrial ones [@robotics2025world]; almost 6,900 humanoids were sold in 2025, many for testing and pilots [@robotics2026world], far short of a million general-purpose units. Amazon's more than a million robots mostly have limited autonomy, and household robots are two to ten times slower than people [@riviere2026where]; a leading general-purpose model was tested in only three homes [@intelligence2025vision].
   - Basis: The robots deployed at scale (about 4.66 million) are narrow industrial robots. Almost 6,900 humanoids were sold in 2025, many for testing, research and pilots rather than broad commercial deployment (IFR Service Robots 2026, p. 15); Amazon's more than a million robots mostly have limited autonomy (Riviere and Denain, sect. 1).
   - Sources: @robotics2025world, @robotics2026world, @intelligence2025vision, @riviere2026where

## Research so far

Industrial robots are many but narrow. 542,076 were installed in 2024, and the operational stock reached about 4.66 million, growing 11% a year since 2019 [@robotics2025world]. General-purpose robots are at the research stage. A vision-language-action model trained on about 400 hours of mobile-robot data, plus other robot and web data, cleaned kitchens and bedrooms in homes it had not seen. It was evaluated in three such homes [@intelligence2025vision]. In the 2026 BEHAVIOR Challenge, 100 household tasks run in simulation on private test instances with a time limit of 1.5 times the mean human time, the winning entry completed 48.2% of tasks in full and the runner-up 41.2% [@he2026wam]. A review of developers' own demonstrations finds household robots two to ten times slower than people [@riviere2026where]. Robot foundation models promise faster progress [@team2025gemini], and forecasts of an industrial explosion put the first robot doubling times at about a year, shrinking to weeks or days only later [@davidson2025industrial].

Neither criterion is met. The first may move fastest, since generalisation to new homes is now shown, but on a handful of sites. The second depends on cost and production capacity, which grow at the double-digit annual rates above, not at the pace of software.
