---
id: automating-firms-pass-costs-to-other-firms
title: Automating firms pass costs to other firms
source: structural
---
A firm that automates keeps the savings but passes some costs to others: lost demand when workers lose income, errors passed downstream, a thinner commons. So firms may automate more, and keep less oversight, than is good for firms as a group. Automation then goes further than it should, through an externality among competing firms rather than a lack of capability, and it may be reversed later, at a cost, when the failures show or are regulated. This entry covers the overshoot, not the state's answer that prices one of these costs back.

## Example

The curl project, offered bounties, paid by the Internet Bug Bounty project, for security bugs. When AI-written reports flooded in, the share of reports confirmed as vulnerabilities fell from above 15% to below 5%, the maintainers spent their time debunking them, and in January 2026, for this and other reasons, the project ended its bounty [@stenberg2026end].

In US commuting zones in 1990–2007, industrial robots cut local employment, and Acemoglu and Restrepo's calibrated model attributes about two-thirds of the fall in labour demand to the contraction of local nontradable work, such as construction, retail and personal services, as those who lost work or pay spent less nearby. That loss fell on other firms, not on the ones that bought the robots [@acemoglu2019robots].

## Tests

1. **untested** Across industries, firms' automation rates do not exceed what a joint-profit benchmark predicts. In an empirical calibration of the demand externality, the gap is below 5% of displaced employment.
   - Basis: Over-automation is only modelled; there is no empirical calibration of the demand externality.
   - Sources: @falk2026ai, @turegeldinova2025ai
2. **not met** Regions where more firms automate show no extra demand loss beyond what each firm internalises.
   - Evidence: On a proxy, an earlier technology: in US commuting zones in 1990–2007, robots cut local employment, about two-thirds of it through local nontradable work the adopters did not bear [@acemoglu2019robots], as theory predicts [@falk2026ai]. For AI before generative models, one standard deviation more exposure lowered local employment-to-population by 0.976 points in 2010–21, mostly in manufacturing and low-skill services [@huang2024labor], though the aggregate effect may be near zero [@huang2025labor].
   - Basis: On a close proxy, an earlier automation technology rather than AI: in US commuting zones in 1990-2007, industrial robots cut local employment, and the authors' calibrated model attributes about two-thirds of the decline in labour demand to the contraction of the local nontradable sector (construction, retail, personal services), a demand loss beyond the adopting firms (Acemoglu and Restrepo, JPE 2020, sect. VI, p. 2240 in the author copy, 'With these parameter values'; sect. V.G). For AI (before generative models): across 722 US commuting zones in 2010-21, one SD more AI exposure (share of AI-adopting firms) lowered employment-to-population by 0.976 points (Huang, IMF WP/24/199, pp. 14-15), the losses mainly in manufacturing and low-skill services, which include retail and food (coefficient -5.29 for low-skill services, Table 4, p. 18). Counter: the same author's general-equilibrium model gives an aggregate effect of -0.20 to +0.15 points for one more adopter per 1,000 firms (Huang 2025, p. 35), so the regional loss may be largely relative.
   - Sources: @acemoglu2019robots, @falk2026ai, @huang2024labor, @huang2025labor

## Research so far

The mechanism is now formal. In a task-based model, each firm captures the full cost saving from automation but bears only part of the demand loss it causes. Rational firms then automate beyond the joint optimum, and more competition and better AI can amplify the excess [@falk2026ai]. A model of AI as a “centripetal” technology suggests, in an extension it only sketches, that firms can over-adopt relative to joint profits because each ignores the industry-wide loss of differentiation [@turegeldinova2025ai].

There is no empirical estimate of the gap to the joint-profit benchmark, so the first criterion is untested. The second is not met for an earlier automation technology, the industrial robots of the example [@acemoglu2019robots]. For AI before generative models, across 722 US commuting zones in 2010–21, one standard deviation more exposure to AI-adopting firms lowered the local employment-to-population ratio by 0.976 points, with the losses mainly in manufacturing and in low-skill services such as retail and food (pp. 14–18) [@huang2024labor]; the study does not split the loss between adopters and other firms. The same author's model of the whole economy puts the effect of one more adopter per thousand firms at between $-0.20$ and $+0.15$ points (p. 35) [@huang2025labor], so the regional losses may be largely relative. The strongest counter is that wage adjustment and new tasks have historically reabsorbed displaced workers, though @falk2026ai show that wage adjustment need not remove the excess; they also note that if reabsorption keeps pace, the externality may be too small to detect.
