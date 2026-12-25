---
id: the-tail-is-always-short-of-data
title: Rare cases are always short of data
source: structural
---
Rare, extreme events dominate outcomes in finance, safety and crises, and they are scarce in any data. Models that do well inside the range of their data can fail on events without precedent, and often cannot tell which case they are in†: a weather model that never saw the strongest storms could not forecast them. People do not predict such events better. But they set the buffers, insurance, redundancy and rules for who decides when the unprecedented arrives, and they answer for the call that nobody can make from data. Where extremes have precedents in the data, AI can do well. This entry covers the shortage of data on extremes, not how rarely the AI fails in general or whether it knows when it is outside its data.

## Example

GraphCast, Pangu-Weather and Fuxi, AI weather models trained on data up to 2017, were tested on the local heat, cold and wind records set in 2020, more than 160,000 of them for heat alone. On ordinary weather they mostly beat the physics-based model of the European weather centre. On the records, they did worse at almost all lead times, and the further a record was broken, the more they underpredicted it, as if their forecasts had a cap [@zhang2025numerical].

A model can also fail without warning. A FourCastNet weather model trained on 1979–2015 data with roughly all Category 3–5 tropical cyclones removed forecast Hurricane Lee, a Category 5 storm of 2023, as a moderate one, “giving no signal that its forecast is inaccurate”, and it did the same across the 20 Category 5 storms of 2018–2023 [@sun2025can].

The pattern is not peculiar to weather. Language models whose arithmetic is near-perfect in base 10 sometimes drop to near zero when the same task is set in a less familiar base, such as 9 or 11 [@wu2023reasoning].

## Tests

1. **not met** † AI weather or risk models forecast events stronger than any in their training data, with skill no worse than for events inside the range of the data. This would be a direct test of extrapolation to “gray swans”. No human baseline exists here: people have not shown they can do this either.
   - Evidence: A FourCastNet trained without Category 3–5 cyclones could not forecast Category 5 storms [@sun2025can]; AI models underpredicted 2020 records the more, the further they were broken [@zhang2025numerical], and GraphCast's Dubai forecast drew on stronger storms elsewhere in its data, not extrapolation [@sun2025predicting].
   - Basis: FourCastNet trained without Category 3-5 cyclones could not forecast Category 5 storms, and AI models underpredict record-breaking extremes more than numerical models. GraphCast's 8-day forecast of the record 2024 Dubai rainfall (about twice the regional training maximum) is traced to stronger similar events elsewhere in its training data, with no evidence of extrapolation, and events in the global tail are poorly forecast (Sun, Hassanzadeh et al., abstract p. 1).
   - Sources: @sun2025can, @zhang2025numerical, @sun2025predicting
2. **untested** † In finance or safety, AI-designed defences, such as buffers, stress scenarios or redundancy, perform at least as well as human-designed ones in a historical or simulated crisis that the training data did not include.
   - Basis: No study compares AI-designed and human-designed defences in an unseen crisis.

## Research so far

The best evidence is from weather, and it gives the entry exactly its scope. GenCast beats the leading operational ensemble on 97.4% of 1,320 targets and predicts extreme weather and tropical cyclones better [@price2024probabilistic]. AI does well on extremes that have precedents in its data. But the FourCastNet of the example, trained without Category 3–5 tropical cyclones, could not forecast Category 5 storms. Versions that lacked such storms in only one basin showed some, reduced, skill there, matching the full model on only 3 of 13 Western Pacific storms [@sun2025can]. So the first criterion fails where no precedent exists anywhere in the data, which is the entry's case. A regional record can look like extrapolation without being one: GraphCast forecast the April 2024 Dubai storm, with nearly twice the highest rainfall for that region in its training data, 8 days ahead, but the authors trace this to stronger, similar storms elsewhere in the training data and find no evidence of extrapolation [@sun2025predicting]. People do not predict such events better. The human role argued here is the design of defences and the authority to decide, and no study measures AI against people on that.
 Models also struggle to tell when they are outside their data: in 2019-era models, calibration degraded across 80 shifted variants of CIFAR-10 and ImageNet [@ovadia2019can].