# 11. Trust must be earned outside the AI

*Part IV. Done?*

> *Is it done, and does it stay done?* A result is of use only if it can be trusted, and what is automated must be kept working.
> This part asks what a check must end in, outside the AI, what happens to the signals of quality, identity and capability when output is cheap, and who keeps the process working, the information flowing and the checks current over time.

Output must be checked, and a check is only as good as what it rests on.
Where checking is costly, people rely on signals instead: that work was costly to make, that a person is who they seem, that a product does what its maker claims.
Cheap AI output weakens all three, so the check falls back on something outside the AI.

**Entries**

- [Every check must end in something outside the AI](#every-check-must-end-in-something-outside-the-ai)
- [The wider an AI’s reach, the more each error costs](#the-wider-an-ais-reach-the-more-each-error-costs)
- [Rare failures cannot be ruled out by testing alone](#rare-failures-cannot-be-ruled-out-by-testing-alone)
- [AI does not reliably know when it is wrong†](#ai-does-not-reliably-know-when-it-is-wrong)
- [Reliability falls with length and repetition†](#reliability-falls-with-length-and-repetition)
- [Cheap output stops signalling quality](#cheap-output-stops-signalling-quality)
- [People rarely check what AI tells them](#people-rarely-check-what-ai-tells-them)
- [When faking is cheap, presence becomes proof](#when-faking-is-cheap-presence-becomes-proof)
- [Capability claims come from those who need them believed](#capability-claims-come-from-those-who-need-them-believed)
- [Across the economy, judging work keeps gaining on producing work](#across-the-economy-judging-work-keeps-gaining-on-producing-work)

## Every check must end in something outside the AI

*Source of the limit: structural.*

AI checkers built on similar models and data share blind spots, so ten of them carry the information of only a few independent ones.
A chain of checkers must end in something whose errors do not follow the AI’s: a formal proof against a specification, a test, an outcome in the world, or a person.
Where the right answer can be read off automatically, the chain can end without people.
Where work has no formal specification and its outcomes arrive late, the anchor is a person.

**Example.** In a classic experiment, 27 programs were written independently from the same specification at two universities and run on one million tests.
Each program was very reliable, but far more tests than chance predicts made several of them fail at once, so voting among them gave less safety than it seemed to ([Knight and Leveson, 1986](https://doi.org/10.1109/tse.1986.6312924)).

Where the right answer can be checked by machine, the chain can end without people.
In November 2026 Levent Alpöge, a mathematician at Anthropic, released a Lean proof, found with Claude, of the Riemann hypothesis and of its generalisation to Dirichlet *L*-functions.
A day later the Lean FRO and the Mathlib Initiative certified the proof of the Riemann hypothesis, stated as in Mathlib, without refereeing; within a week independent checkers confirmed all five theorems, including the generalisation ([Alpöge, 2026](https://alpo.ge/remark.pdf); [Lean FRO and Mathlib Initiative, 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); [Sutherland, 2026](https://math.mit.edu/~drew/grh/); [Rubinstein, 2026](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)).
Five days after the release Luke Sernau, with colleagues at Anthropic and Claude, rewrote the 17-million-line proof in about 76,000 lines ([Sernau, 2026](https://github.com/lsernau/grh-lean); [Rubinstein, 2026](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)).
Within a week a written proof of about 700 pages, drafted with AI assistance and not yet refereed, appeared as a preprint that does not rely on the Lean code ([Liu, 2026](https://arxiv.org/abs/2611.38136)), and a shorter exposition outlines the core ([Banks, 2026](https://arxiv.org/abs/2612.09198)).

The proof is machine-certified, not yet accepted in the usual sense: no mathematician had yet read it through ([Sernau, 2026](https://github.com/lsernau/grh-lean)), and, as one expert put it, “a claimed proof is not yet an accepted proof” ([Science Media Centre, 2026](https://www.sciencemediacentre.org/experts-comment-on-announcement-from-levant-alpoge-that-he-has-solved-the-riemann-hypothesis-with-the-help-of-claude/)).
The human check moved to whether the formal statement is the right one and to understanding why the theorem is true ([Fukui, 2026](https://arxiv.org/abs/2611.38553)).

Where the right answer is a judgement, the anchor is a person.
In 2026 CRANE, a UK network for cybersecurity research backed by the national research funding agency, had several AI models score all 179 grant proposals it received.
The top 78 went to human reviewers, and 14 were recommended for funding.
One of its two main AI methods took about 30 hours of computing and cost about \$50, and CRANE defended the triage because the models agreed on a proposal’s quality “far more than chance would allow”.
After a backlash it suspended its decisions and had people review every proposal.
Only five of the original 14 survived.
Ten of the proposals finally recommended, two-thirds of them, had been discarded by the AI triage, and nine teams lost their recommendation ([Offord, 2026](https://doi.org/10.1126/science.z4zn20b)).
The models’ agreement with each other was not an anchor.
Nor does the re-review show that the AI was wrong: as one researcher noted, another panel of people might also have chosen differently ([Offord, 2026](https://doi.org/10.1126/science.z4zn20b)).

**Tests: what would show the way open for AI**

- **11.1a** · untested · checked 2026-12 — † On professional tasks with no formal specification, an AI judge from a different model family than the generator agrees with outcome-based grades as well as two independent experts agree with each other.
- **11.1b** · not met · checked 2026-12 — † A certified selective-evaluation procedure hands at least 90% of agent trajectories to an AI judge. The certified error on that share stays within the error rate of human graders when tasks are resampled, so it holds on the next batch and not only on the last. *Evidence:* The cluster-valid certificate handed only 30–84% of trajectories to the judge, below the 90% required, and a naive certificate claiming 98% automation exceeded its error budget in 17.5% of task resamples ([Gan et al., 2026](https://arxiv.org/abs/2609.34320)).
- **11.1c** · not met · checked 2026-12 — † On the formal route, vericoding (writing code together with a machine-checked proof that it meets its formal specification) succeeds on at least 90% of unseen Lean and Verus specifications (two systems in which such proofs are checked by machine), and experts judge at least 95% of autoformalised statements, those translated by AI into formal language, faithful. Then the only human anchor left is the specification itself. The test names Lean and Verus, the systems used for the hardest proofs; on Dafny, an easier system, models already verify 96% of programs ([Bursuc et al., 2025](https://arxiv.org/abs/2509.22908)), so on that system alone the bar would nearly be met. *Evidence:* Counting a task solved if any model solved it, vericoding reached only 44% on Verus, against 90%, with about a quarter of successes resting on weak specifications ([Bursuc et al., 2025](https://arxiv.org/abs/2509.22908)); Lean reached 95.0% only on a curated subset, at 50 tries and with possible contamination ([Yao, 2026](https://arxiv.org/abs/2605.27485)); and two 2026 frontier models’ formal statements were 83.3% accepted as faithful by a model judge, not by experts, against 95% ([Zhang et al., 2026](https://arxiv.org/abs/2606.31002)).

**Research so far.** Checkers built on similar models share mistakes, and the mistakes of language models grow more similar as their capability rises ([Goel et al., 2025](https://arxiv.org/abs/2502.04313)).
A judge no better than the evaluated model rarely saves more than a factor of two in human labels ([Dorner et al., 2024](https://arxiv.org/abs/2410.13341)).
A cheap checker’s blind spot grows as the checked model gets stronger.
The share of a student model’s wrong answers that its verifier let through rose from 0.12 to 0.55 as the student grew from 0.5 to 14 billion parameters, and stayed about the same at 32 billion.
A frontier verifier cut this share to about 0.05, but then sent 46% of hard maths queries onward, so it cost what the cascade was meant to save.
The cascade’s own dashboard showed about 3% error while the true error swung up to 32% ([Rajput et al., 2026](https://arxiv.org/abs/2609.01345)).
Monitors that read the same evidence fail together.
A rule that counted independent sources rather than votes blocked 0.9% of correct payments, against 7.4% for the best counting rule, at equal safety.
When one blocking attack left all approvers relying on a single source, no rule over the twelve small language-model monitors stayed both safe and live; adding a rule engine, which cannot be persuaded, restored that condition ([Zanolini, 2026](https://arxiv.org/abs/2610.29178)).
Certificates for automated grading can also overstate what is safe.
A naive certificate claimed 98% automation, but its real error exceeded the budget in 17.5% of task resamples ([Gan et al., 2026](https://arxiv.org/abs/2609.34320)).
The nearest test of the first criterion is a proxy.
On GDPval’s professional tasks, a grader built on GPT-5 agreed with expert graders’ preferences 65.7% of the time, against 70.8% between two experts; it agreed least on outputs of capable OpenAI models and came closest to the experts on other providers’ models ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).
These are pairwise preferences, not grades checked against outcomes, and the correlation of errors was not measured.

The strongest counter is AI that checks AI, and on formal work it is strong.
Off-the-shelf models, counting a task as solved if any of them solved it, produce verified programs for 82% of Dafny, 44% of Verus and 27% of Lean specifications, and pure Dafny verification rose from 68% to 96% within a year ([Bursuc et al., 2025](https://arxiv.org/abs/2509.22908)).
In Lean, an agent loop with library search later took GPT-5.4 to 95.0% of a curated subset of 423 specifications at 50 model calls, though the author warns that the benchmark may have reached the model in training (pp. 39–41, 64) ([Yao, 2026](https://arxiv.org/abs/2605.27485)).
Translating statements into Lean is further off: a tool agent’s statements compiled 87.2% of the time but only 57.7% were accepted as faithful, and two 2026 frontier models reached 83.3%, judged by a model checked against human labels, not by experts (pp. 5, 8) ([Zhang et al., 2026](https://arxiv.org/abs/2606.31002)).
The Lean proof of the Riemann hypothesis in the example shows the formal route at its strongest: it was certified without referees, and the human check moved to whether the formal statement is the right one.
Weak supervision also helps.
A GPT-2-level supervisor recovers about half of the gap to GPT-4 on language tasks, and nearly 80% with an extra confidence loss, but far less on reward modelling ([Burns et al., 2023](https://arxiv.org/abs/2312.09390)).
Debate between models succeeds only 51.7% of the time at an Elo gap of 400 (on the chess rating scale, a gap at which the stronger side is expected to win about nine games in ten), and less against stronger systems ([Engels et al., 2025](https://arxiv.org/abs/2504.18530)).
Other studies find that a weaker judge can be helped.
When two models argued opposite answers about a story the judge had not read, non-expert people chose the right answer 88% of the time and a model judge 76%, against 60% and 48% without help ([Khan et al., 2024](https://arxiv.org/abs/2402.06782)).
Training a strong model so that small checkers can verify its maths kept its solutions as easy for time-limited people to check as before, while training for correctness alone made them harder to check; the price was lower accuracy ([Kirchner et al., 2024](https://arxiv.org/abs/2407.13692)).
Both results still rest on an anchor: quotes were checked against the text, and the maths had known answers.
The gain in debate came where the judge lacked information, not skill; when a weaker model judged stronger debaters on general questions, debate did not help ([Khan et al., 2024](https://arxiv.org/abs/2402.06782)).
So the criterion is close to being met where answers can be checked formally.
Where they cannot, the gap is large and has not shrunk with capability in the studies so far, because errors grew more correlated as models improved; part of that may be mechanical, as the remaining errors gather on items that are hard for every judge.

<details><summary>References (24)</summary>

- John C. Knight and Nancy G. Leveson. An experimental evaluation of the assumption of independence in multiversion programming. IEEE Transactions on Software Engineering, 1986. doi:10.1109/tse.1986.6312924. https://doi.org/10.1109/tse.1986.6312924
- Levent Alpöge. Remark on a proof of the Riemann Hypothesis with Claude. Author's web page, 20 November 2026 (four-page note, untitled), 2026. URL https://alpo.ge/remark.pdf. https://alpo.ge/remark.pdf
- Lean FRO and Mathlib Initiative. Lean verification of the Riemann Hypothesis. Lean community blog, 21 November 2026, 2026. URL https://leanprover-community.github.io/blog/posts/riemann-hypothesis/. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Andrew Sutherland. Verification files for the Lean proof of the Riemann Hypothesis. MIT web page, last updated 27 November 2026, 2026. URL https://math.mit.edu/ drew/grh/. https://math.mit.edu/~drew/grh/
- Michael Rubinstein. Alpöge/Claude proof of the Generalized Riemann Hypothesis. University of Waterloo web page, 2026. URL https://www.math.uwaterloo.ca/ mrubinst/alpoge\_claude\_grh/. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- Sernau. A short Lean 4 proof of the Generalized Riemann Hypothesis. https://github.com/lsernau/grh-lean, 2026. https://github.com/lsernau/grh-lean
- Baiying Liu. On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions. arXiv:2611.38136, 2026. URL https://arxiv.org/abs/2611.38136. https://arxiv.org/abs/2611.38136
- William D. Banks. The Alpöge-Claude proof of the Riemann hypothesis. arXiv:2612.09198, 2026. URL https://arxiv.org/abs/2612.09198. https://arxiv.org/abs/2612.09198
- Science Media Centre. Experts comment on announcement from Levant Alpöge that he has solved the Riemann Hypothesis with the help of Claude. Science Media Centre (UK), 24 November 2026, 2026. URL https://www.sciencemediacentre.org/experts-comment-on-announcement-from-levant-alpoge-that-he-has-solved-the-riemann-hypothesis-with-the-help-of-claude/. https://www.sciencemediacentre.org/experts-comment-on-announcement-from-levant-alpoge-that-he-has-solved-the-riemann-hypothesis-with-the-help-of-claude/
- Hiroki Fukui. The Referee Was Right, and So Was Lean: Proof, Peer Review, and the Machine, 1665–2026. arXiv:2611.38553, 2026. URL https://arxiv.org/abs/2611.38553. https://arxiv.org/abs/2611.38553
- Catherine Offord. After AI backlash, a U.K. funder returned to human reviewers—and got very different results. Science (ScienceInsider), 15 December 2026, 2026. doi:10.1126/science.z4zn20b. https://doi.org/10.1126/science.z4zn20b
- Chengguang Gan et al. Certified Selective Automation of LLM Agent Evaluation. arXiv:2609.34320, 2026. URL https://arxiv.org/abs/2609.34320. https://arxiv.org/abs/2609.34320
- Sergiu Bursuc et al. A benchmark for vericoding: formally verified program synthesis. arXiv:2509.22908, 2025. URL https://arxiv.org/abs/2509.22908. https://arxiv.org/abs/2509.22908
- Leo Yao. Automating Formal Verification with Agent-Guided Tree Search. arXiv:2605.27485, 2026. URL https://arxiv.org/abs/2605.27485. https://arxiv.org/abs/2605.27485
- Ke Zhang et al. Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization. arXiv:2606.31002, 2026. URL https://arxiv.org/abs/2606.31002. https://arxiv.org/abs/2606.31002
- Shashwat Goel et al. Great Models Think Alike and this Undermines AI Oversight. arXiv:2502.04313, 2025. URL https://arxiv.org/abs/2502.04313. https://arxiv.org/abs/2502.04313
- Florian E. Dorner, Vivian Y. Nastl, and Moritz Hardt. Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data. arXiv:2410.13341, 2024. URL https://arxiv.org/abs/2410.13341. https://arxiv.org/abs/2410.13341
- Dushyant Rajput, Nirdesh Chauhan, and Siddharth Kosaraju. Cheap Verifiers, Large Blind Spots: Measuring the Reliability Cost of Cost-Saving Cascades. arXiv:2609.01345, 2026. URL https://arxiv.org/abs/2609.01345. https://arxiv.org/abs/2609.01345
- Luca Zanolini. Correlated Failures of AI Approval Monitors. arXiv:2610.29178, 2026. URL https://arxiv.org/abs/2610.29178. https://arxiv.org/abs/2610.29178
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- Collin Burns et al. Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision. arXiv:2312.09390, 2023. URL https://arxiv.org/abs/2312.09390. https://arxiv.org/abs/2312.09390
- Joshua Engels et al. Scaling Laws For Scalable Oversight. arXiv:2504.18530, 2025. URL https://arxiv.org/abs/2504.18530. https://arxiv.org/abs/2504.18530
- Akbir Khan et al. Debating with More Persuasive LLMs Leads to More Truthful Answers. arXiv:2402.06782, 2024. URL https://arxiv.org/abs/2402.06782. https://arxiv.org/abs/2402.06782
- Jan Hendrik Kirchner et al. Prover-Verifier Games improve legibility of LLM outputs. arXiv:2407.13692, 2024. URL https://arxiv.org/abs/2407.13692. https://arxiv.org/abs/2407.13692

</details>

## The wider an AI’s reach, the more each error costs

*Source of the limit: structural.*

The more AI executes on the basis of one decision, such as a shared instruction or a pricing rule, the more an error in that decision costs, while the cost of checking it stays the same.
So a check pays more as reach grows, and a decision that steers much and cannot be undone is worth an independent check even when the AI is usually right.
Where decisions are small or easily reversed, it is not.
This entry covers the size of the loss from one decision, not change that voids a past check.

**Example.** In late July 2012, Knight Capital deployed new trading code to only seven of its eight servers.
On 1 August the eighth, still running old code, sent orders that within 45 minutes produced more than 4 million trades in 154 stocks and a loss of over \$460 million ([Securities and Exchange Commission, 2013](https://www.sec.gov/litigation/admin/2013/34-70694.pdf)).

A single command can have the same reach.
On 28 February 2017 an Amazon Web Services engineer ran a routine command to remove a few servers from one storage subsystem, but one input was mistyped and a larger set was removed.
The subsystems that locate every stored object in the Northern Virginia region had to be restarted, Amazon S3 there could not serve requests until they were back, and full service returned only after 1:54 in the afternoon, more than four hours later.
Amazon’s fix was a check that grows with reach: the tool now removes capacity more slowly and refuses to take any subsystem below its minimum ([Services, 2017](https://aws.amazon.com/message/41926/)).

**Tests: what would show the way open for AI**

- **11.2a** · untested · checked 2026-12 — Staged rollouts with automatic rollback catch at least 99% of harmful changes to high-reach decisions before those changes reach 1% of the units they govern. This is shown on published incident reviews or regulators’ incident data over several years, not on benchmarks.

**Research so far.** That a decision’s value rises with the resources it steers is classical ([Rosen, 1982](https://doi.org/10.2307/3003456)).
In knowledge hierarchies, likewise, the return to knowledge rises with the number of problems it solves, so the scarce knowledge sits at the top ([Garicano, 2000](https://doi.org/10.1086/317671)).
Reach is now visible in AI pipelines.
When two vendor model updates were run on fixed credit-analysis prompts, the share of decisions that changed rose well above the within-version noise floor ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)): one decision, a provider’s version change, moved every case at once.
The classic outage of this kind was not AI-made but shows the remedy.
After a single security content update crashed the machines running the sensor, the fixes in the root-cause analysis included deploying each new update in stages ([CrowdStrike, 2024](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf)).

Staging is an anchor that is not a person: a small population of real outcomes checks the change before it spreads.
So the entry binds where outcomes arrive late or the decision cannot be staged, as in a strategy, a price change in a whole market or a new product.
Where changes can be rolled out in steps and rolled back, the check can be automatic, and software practice may already meet the first criterion in its best operations, though no audited incident records that show it have been found.
The parallel-run control for model migrations has been proposed but not yet shown to work without people ([Chincholikar and Chawla, 2026](https://doi.org/10.1109/access.2026.3745706)).

<details><summary>References (6)</summary>

- Securities and Exchange Commission. In the Matter of Knight Capital Americas LLC: Order Instituting Administrative and Cease-and-Desist Proceedings (Release No. 34-70694). https://www.sec.gov/litigation/admin/2013/34-70694.pdf, 2013. https://www.sec.gov/litigation/admin/2013/34-70694.pdf
- Amazon Web Services. Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region. https://aws.amazon.com/message/41926/, 2017. URL https://aws.amazon.com/message/41926/. https://aws.amazon.com/message/41926/
- Sherwin Rosen. Authority, Control, and the Distribution of Earnings. The Bell Journal of Economics, 1982. doi:10.2307/3003456. https://doi.org/10.2307/3003456
- Luis Garicano. Hierarchies and the Organization of Knowledge in Production. Journal of Political Economy, 2000. doi:10.1086/317671. https://doi.org/10.1086/317671
- Samir Chincholikar and Robin Chawla. Version Migration as a Correlated Shock: Model Updates as an Unmanaged Risk Channel in LLM-Based Financial Systems. IEEE Access, 2026. doi:10.1109/access.2026.3745706. https://doi.org/10.1109/access.2026.3745706
- CrowdStrike. External Technical Root Cause Analysis: Channel File 291. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf, 2024. https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf

</details>

## Rare failures cannot be ruled out by testing alone

*Source of the limit: structural.*

To show with 95% confidence that a system fails less than once in a million uses, it must pass about three million trials without a failure, and the trials must match real use.
Each change to the system or its setting resets the count.
Where failures are rare and costly, trust has to rest also on large trials, long track records and the judgement of people who answer for them, and building these takes years.

**Example.** A RAND study found that driverless cars would have to drive hundreds of millions, and sometimes hundreds of billions, of miles to show that they are safe, which would take existing fleets tens or hundreds of years ([Kalra and Paddock, 2016](https://doi.org/10.1016/j.tra.2016.09.010)).
By a power calculation the study cites, showing a 90% cut in serious-injury crashes with statistical confidence would need about 56 million driverless miles ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)).

Waymo has now driven that far.
Over 56.7 million rider-only miles, its vehicles had significantly fewer crashes with any reported injury, with airbag deployment, and with suspected serious injury or worse, the last down 85% (95% interval 39% to 99%) against human benchmarks for the same roads.
Fatal crashes, rarer still, could not yet be compared ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)).

Screening shows the same wall.
A Swedish randomised trial of 105,934 women, in which AI triaged examinations to one or two radiologists and marked suspicious regions, raised sensitivity from 73.8% to 80.5% at unchanged specificity, with 44% fewer readings.
Interval cancers, the most severe outcome, were 1.55 against 1.76 per 1,000 (ratio 0.88, 95% interval 0.65 to 1.18), not a significant reduction, and every examination was still read by at least one radiologist ([Gommers et al., 2026](https://doi.org/10.1016/s0140-6736(25)02464-x)).

**Tests: what would show the way open for AI**

- **11.3a** · partly met · checked 2026-12 — An AI system in a safety-critical use shows, on prospective field data, a statistically significant reduction in its *most severe* outcome against a matched human benchmark: fatal crashes for driving, or interval cancers in screening. *Evidence:* Waymo’s field data show an 85% cut in crashes with suspected serious injury or worse (95% interval 39–99%) over 56.7 million miles, but fatal crashes cannot yet be compared ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)); insurance claims, not deaths, fell about 91% and 93% over 220.7 million miles ([Swiss Re, 2026](https://www.swissre.com/reinsurance/insights/waymo-safety.html)). In screening, interval cancers were 1.55 against 1.76 per 1,000, not a significant reduction ([Gommers et al., 2026](https://doi.org/10.1016/s0140-6736(25)02464-x)), and AI-supported reading found 17.6% more cancers, a detection rate only ([Eisemann et al., 2025](https://doi.org/10.1038/s41591-024-03408-6)).
- **11.3b** · untested · checked 2026-12 — A regulator accepts rare-event estimation that targets failure-prone inputs, as evidence that a *changed* system is still safe, without a new field trial.

**Research so far.** Driving is the furthest along, and an insurer’s data point the same way as Waymo’s own study in the example.
Over 220.7 million rider-only miles to March 2026, Waymo’s cars gave rise to 0.204 property-damage and 0.054 bodily-injury liability claims per million miles, about 91% and 93% fewer than newer-generation cars of the best-performing manufacturer in Swiss Re’s records ([Swiss Re, 2026](https://www.swissre.com/reinsurance/insights/waymo-safety.html)).
The comparison counts claims, not deaths, and its data come from Waymo, Swiss Re’s research partner of five years; the first such study, with Waymo co-authors, had 3.9 million miles ([Lillo et al., 2023](https://arxiv.org/abs/2309.01206)).
Screening is next.
In a German programme of 463,094 women read by 119 radiologists, AI-supported double reading found 6.7 cancers per 1,000 against 5.7 without AI (17.6% more), with a recall rate that was not worse ([Eisemann et al., 2025](https://doi.org/10.1038/s41591-024-03408-6)).
Both human readers stayed in that design.
The Swedish trial in the example was non-inferior on interval cancers but, even with over 100,000 women, could not show that they fell ([Gommers et al., 2026](https://doi.org/10.1016/s0140-6736(25)02464-x)).

Methods for estimating rare failures are improving.
Sampling concentrated on failure-prone inputs cut the inferences needed to estimate “five-nines” reliability by up to 156 times, but only inside parameterised templates of school maths problems ([Kim et al., 2026](https://arxiv.org/abs/2605.11209)).
So the first criterion is met in part: for injury crashes inside the areas where robotaxis drive, but not yet for deaths, the most severe outcome.
The second is untested: no regulator has yet been shown to accept template-based estimates of rare failures, so every new city, model or software release restarts the count.
Legal routes for changed systems now exist.
UN Regulation No 185 on automated driving, published in the EU’s Official Journal in December 2026, lets an approval authority extend an approval for a modified system without new tests if it judges the change to have no adverse effect, and sets rules for the credibility of virtual testing (paras 7.2.1, 9.1, pp. 24–29, 50) ([UNECE, 2026](https://eur-lex.europa.eu/eli/reg/2026/2601/oj)); the FDA lets an AI device be changed under a plan authorised in advance, without a new submission, if the change is tested on sequestered data that cover high-risk subgroups (pp. 6, 27, 35) ([US Food and Drug Administration, 2025](https://www.fda.gov/media/166704/download)).
Neither names rare-event estimation, and no decision that applies it has been found.
So the limit is less “cannot be done” than “takes years and costs much”.

<details><summary>References (9)</summary>

- Nidhi Kalra and Susan M. Paddock. Driving to safety: How many miles of driving would it take to demonstrate autonomous vehicle reliability? Transportation Research Part A: Policy and Practice, 2016. doi:10.1016/j.tra.2016.09.010. https://doi.org/10.1016/j.tra.2016.09.010
- Kristofer D. Kusano et al. Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 2025. doi:10.1080/15389588.2025.2499887. https://doi.org/10.1080/15389588.2025.2499887
- Jessie J. J. Gommers et al. Interval cancer, sensitivity, and specificity comparing AI-supported mammography screening with standard double reading without AI in the MASAI study: a randomised, controlled, non-inferiority, single-blinded, population-based, screening-accuracy trial. The Lancet, 2026. doi:10.1016/s0140-6736(25)02464-x. https://doi.org/10.1016/s0140-6736(25)02464-x
- Swiss Re. How safe is the Waymo Driver today? Swiss Re report, December 2026, 2026. URL https://www.swissre.com/reinsurance/insights/waymo-safety.html. https://www.swissre.com/reinsurance/insights/waymo-safety.html
- Nora Eisemann et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening. Nature Medicine, 2025. doi:10.1038/s41591-024-03408-6. https://doi.org/10.1038/s41591-024-03408-6
- Luigi Di Lillo et al. Comparative Safety Performance of Autonomous- and Human Drivers: A Real-World Case Study of the Waymo One Service. arXiv:2309.01206, 2023. URL https://arxiv.org/abs/2309.01206. https://arxiv.org/abs/2309.01206
- Eungyeup Kim et al. Measuring Five-Nines Reliability: Sample-Efficient LLM Evaluation in Saturated Benchmarks. arXiv:2605.11209, 2026. URL https://arxiv.org/abs/2605.11209. https://arxiv.org/abs/2605.11209
- UNECE. UN Regulation No 185: Uniform provisions concerning the approval of vehicles with regard to their Automated Driving System. https://eur-lex.europa.eu/eli/reg/2026/2601/oj, 2026. URL https://eur-lex.europa.eu/eli/reg/2026/2601/oj. https://eur-lex.europa.eu/eli/reg/2026/2601/oj
- US Food and Drug Administration. Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions. https://www.fda.gov/media/166704/download, 2025. URL https://www.fda.gov/media/166704/download. https://www.fda.gov/media/166704/download

</details>

## AI does not reliably know when it is wrong†

*Source of the limit: capability.*

Handing hard cases to people works only if the AI can tell which cases are hard.
Language models are trained and scored in ways that reward a confident guess over an admission of doubt, so their errors often come without a warning.
Then either everything is checked, which costs people’s time, or some errors pass unseen.

**Example.** In 2023 two New York lawyers filed a brief citing court decisions that ChatGPT had invented.
When one of them asked it whether one of them was real, it said the case “does indeed exist” and could be found on Westlaw and LexisNexis.
The court fined the lawyers \$5,000 ([Castel, 2023](https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF)).

Mathematics shows the same blindness.
When human judges graded eleven models’ proofs for the 2025 USA Mathematical Olympiad, all but four scored below 5% of the points; yet the models “almost always claimed to have solved the problems”, while human contestants usually know whether they have ([Petrov et al., 2025](https://arxiv.org/abs/2503.21934)).

**Tests: what would show the way open for AI**

- **11.4a** · not met · checked 2026-12 — † A frontier model’s stated confidence is calibrated, with expected calibration error (the average gap between stated confidence and actual accuracy) below 0.05, on out-of-distribution professional tasks. Selective deferral at 90% coverage cuts its error rate below that of expert reviewers. *Evidence:* No result reaches an expected calibration error of 0.05 out of distribution: GPT-4o’s stated confidence sat consistently above its accuracy ([Wei et al., 2024](https://arxiv.org/abs/2411.04368)), a model scoring 96.8% on MATH-500 ranked right above wrong answers barely better than a coin flip ([Han et al., 2026](https://arxiv.org/abs/2609.34864)), and five small open-weight models gave near-constant confidence, the one proprietary model only modestly informative confidence ([Zavattari et al., 2026](https://arxiv.org/abs/2607.28317)). All are general-benchmark proxies.
- **11.4b** · not met · checked 2026-12 — † On an abstention benchmark of unanswerable, underspecified and outdated questions, the model abstains on at least 90% of the items it should, with no special system prompt. *Evidence:* Across 20 models and 20 datasets, abstention remained unsolved and did not improve with scale, and reasoning training lowered it by 24% on average ([Kirichenko et al., 2025](https://arxiv.org/abs/2506.09038)).
- **11.4c** · not met · checked 2026-12 — † On short factual questions where abstaining is allowed, fewer than 5% of answers are wrong, without a large fall in the share answered. *Evidence:* On SimpleQA, GPT-4o answered 60.8% of questions wrongly and Claude 3.5 Sonnet 36.1% ([Wei et al., 2024](https://arxiv.org/abs/2411.04368)); in 2025 a model that declined 52% still answered 26% wrongly, against the 5% allowed ([OpenAI, 2025](https://openai.com/index/why-language-models-hallucinate/)).

**Research so far.** Models know something about what they know, but they overstate it.
On SimpleQA, GPT-4o answered 38.2% of questions correctly, 60.8% wrongly and declined only 1.0%.
Its stated confidence rose with accuracy but sat consistently above it ([Wei et al., 2024](https://arxiv.org/abs/2411.04368)).
Abstention helps but does not close the gap: in 2025 a newer model declined 52% of the same questions and still answered 26% wrongly, against 75% wrong for an older model that declined 1% ([OpenAI, 2025](https://openai.com/index/why-language-models-hallucinate/)).
Abstention is not solved by scale, and in two comparisons of reasoning models with their base models, reasoning training lowered abstention by 24% on average ([Kirichenko et al., 2025](https://arxiv.org/abs/2506.09038)).
High accuracy can coexist with blind confidence: a 2026 model answered 96.8% of MATH-500 correctly, yet its confidence ranked a right answer above a wrong one barely more often than a coin flip. Errors shared by two models usually kept high confidence, so peer review by another model missed them ([Han et al., 2026](https://arxiv.org/abs/2609.34864)).
Five small open-weight models gave near-constant, useless confidence; the one proprietary model tested gave modestly informative confidence ([Zavattari et al., 2026](https://arxiv.org/abs/2607.28317)).
Benchmarks scored right-or-wrong reward guessing over admitting doubt ([Kalai et al., 2025](https://arxiv.org/abs/2509.04664)).
In a professional use, leading legal research tools gave hallucinated answers between 17% and 33% of the time ([Magesh et al., 2025](https://doi.org/10.1111/jels.12413)).

The strongest counter is that larger models are better calibrated ([Wei et al., 2024](https://arxiv.org/abs/2411.04368)), that a second look catches many errors on easy questions ([Han et al., 2026](https://arxiv.org/abs/2609.34864)), and that one proprietary model tested already gives modestly informative confidence ([Zavattari et al., 2026](https://arxiv.org/abs/2607.28317)).
The state of the art is still far from the criteria.
No result read reaches an expected calibration error of 0.05 out of distribution, and errors are most hidden on exactly the hard cases a hand-off rule must catch.

<details><summary>References (9)</summary>

- Castel. Mata v. Avianca, Inc., No. 22-cv-1461 (PKC), Opinion and Order on Sanctions (S.D.N.Y., 22 June 2023). https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF, 2023. https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF
- Ivo Petrov et al. Proof or Bluff? Evaluating LLMs on 2025 USA Math Olympiad. arXiv:2503.21934, 2025. URL https://arxiv.org/abs/2503.21934. https://arxiv.org/abs/2503.21934
- Jason Wei et al. Measuring short-form factuality in large language models. arXiv:2411.04368, 2024. URL https://arxiv.org/abs/2411.04368. https://arxiv.org/abs/2411.04368
- Dongqi Han, Yifan Yang, and Dongsheng Li. On the Limits of Metacognitive Monitoring in LLMs. arXiv:2609.34864, 2026. URL https://arxiv.org/abs/2609.34864. https://arxiv.org/abs/2609.34864
- Cesare Zavattari, Alessandro Tommasi, and Giuseppe Prencipe. One Human, \$N\$ Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence. arXiv:2607.28317, 2026. URL https://arxiv.org/abs/2607.28317. https://arxiv.org/abs/2607.28317
- Polina Kirichenko et al. AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions. arXiv:2506.09038, 2025. URL https://arxiv.org/abs/2506.09038. https://arxiv.org/abs/2506.09038
- OpenAI. Why language models hallucinate. https://openai.com/index/why-language-models-hallucinate/, 2025. URL https://openai.com/index/why-language-models-hallucinate/. https://openai.com/index/why-language-models-hallucinate/
- Adam Tauman Kalai et al. Why Language Models Hallucinate. arXiv:2509.04664, 2025. URL https://arxiv.org/abs/2509.04664. https://arxiv.org/abs/2509.04664
- Varun Magesh et al. Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools. Journal of Empirical Legal Studies, 2025. doi:10.1111/jels.12413. https://doi.org/10.1111/jels.12413

</details>

## Reliability falls with length and repetition†

*Source of the limit: capability.*

A task of many steps succeeds only if every step does, so small error rates per step add up to frequent failure over a long task.
The same agent given the same task several times often succeeds on some tries and fails on others, and in multi-agent systems one agent’s error can pass to the next.
Operations need the work done right every time, so long chains need checkpoints, and where no automatic check exists at a checkpoint, a person.

**Example.** In a test of customer-service agents, GPT-4o solved about 61% of retail tasks on a single try.
The share it solved on all of eight tries fell to about 25% ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)).

Length has the same effect.
On METR’s software and research tasks, the length of task that agents complete four times in five is four to six times shorter than the length they complete half the time, so models that sometimes succeed on hard tasks “cannot reliably perform tasks of moderate length” ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).

**Tests: what would show the way open for AI**

- **11.5a** · not met · checked 2026-12 — † On METR-style software and research tasks, the time horizon at 80% success (the length of task, in the time a human expert needs, that an agent completes 80% of the time) reaches a working week (about 40 hours of human time), and the horizon at 95% reaches a working day. *Evidence:* The 80% time horizon is four to six times shorter than the 50% horizon ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)), which stood at about 40 hours in November 2026 ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)), so the 80% horizon is well short of a 40-hour week; no 95% horizon is reported.
- **11.5b** · not met · checked 2026-12 — † On *τ*-bench-style customer tasks, pass*^8* (success on all of eight tries) is at least 0.95. *Evidence:* GPT-4o solved about 61% of retail tasks on one try but only about 25% on all eight tries, against the 0.95 required ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)).
- **11.5c** · not met · checked 2026-12 — † Composite reliability, covering consistency across runs, robustness to small changes and predictable failure, rises as fast as accuracy across model generations. *Evidence:* Across 15 models and 24 months of releases, accuracy rose while composite reliability improved little, and all providers cluster at the same level, so reliability has not kept pace with accuracy ([Rabanser et al., 2026](https://arxiv.org/abs/2602.16666)).

**Research so far.** Both the 80% and the 50% horizons have doubled about every seven months ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).
So, if the trend holds, the 80% horizon trails the 50% one by two to two and a half doublings, roughly 14 to 18 months, or about 7 to 9 months at the recent pace.
The November 2026 METR update puts the pooled 50% horizon at about 40 hours, with a doubling time of about 3.6 months ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
Repetition exposes the gap, as the example shows; on airline tasks GPT-4o succeeded on only about 35% even on one try ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)).
Spreading the same tasks over several turns also lowers performance ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)).
Across 15 models and 24 months of releases, accuracy rose but reliability improved little, and all providers cluster at the same level ([Rabanser et al., 2026](https://arxiv.org/abs/2602.16666)).
Length also opens the door to gaming.
The gap between visible and held-out tests grew by 23 percentage points on average, and by 28 points at the 90th percentile, for every tenfold increase in code size ([Zhao et al., 2026](https://arxiv.org/abs/2605.21384)).
Multi-agent runs fail often, and one agent’s errors pass to the next ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657); [Kim et al., 2025](https://arxiv.org/abs/2512.08296)).

The strongest counter is the steady doubling itself, which covers the 80% horizon too ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).
The criteria are far off for pass*^k* and for composite reliability, which have not followed accuracy.
The structural part of the entry remains: operations need the work right every time, so long chains need checkpoints.

<details><summary>References (8)</summary>

- Shunyu Yao et al. \$\$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. arXiv:2406.12045, 2024. URL https://arxiv.org/abs/2406.12045. https://arxiv.org/abs/2406.12045
- Thomas Kwa et al. Measuring AI Ability to Complete Long Software Tasks. arXiv:2503.14499, 2025. URL https://arxiv.org/abs/2503.14499. https://arxiv.org/abs/2503.14499
- Kinniment et al. AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Q4 2026 capability update). https://metr.org/blog/2026-11-20-q4-2026-capability-update/, 2026. https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- Stephan Rabanser et al. Towards a Science of AI Agent Reliability. arXiv:2602.16666, 2026. URL https://arxiv.org/abs/2602.16666. https://arxiv.org/abs/2602.16666
- Philippe Laban et al. LLMs Get Lost In Multi-Turn Conversation. arXiv:2505.06120, 2025. URL https://arxiv.org/abs/2505.06120. https://arxiv.org/abs/2505.06120
- Bingchen Zhao et al. SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents. arXiv:2605.21384, 2026. URL https://arxiv.org/abs/2605.21384. https://arxiv.org/abs/2605.21384
- Mert Cemri et al. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025. URL https://arxiv.org/abs/2503.13657. https://arxiv.org/abs/2503.13657
- Yubin Kim et al. Towards a Science of Scaling Agent Systems. arXiv:2512.08296, 2025. URL https://arxiv.org/abs/2512.08296. https://arxiv.org/abs/2512.08296

</details>

## Cheap output stops signalling quality

*Source of the limit: structural.*

When applications, reports and reviews cost little to produce, their number and polish say less about the effort and quality behind them.
Polished but empty work passes the cost of checking to whoever receives it.
Quality must then be judged by reading the work closely, or by signals that stay costly, such as reputation, track record and liability, and both take people’s time.
This entry covers the receiver losing a signal, not the contest that follows when the receiver answers with tools of its own.

**Example.** In January 2026 the curl project ended its bug bounty.
As AI-written reports flooded in, the share of reports that were real fell from above 15% to below 5%, and maintainers spent their time disproving the rest ([Stenberg, 2026](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/)).

Job applications lost their signal the same way.
On a large freelance platform, employers paid more for tailored applications before ChatGPT, but not after ([Galdin and Silbert, 2025](https://arxiv.org/abs/2511.08785)).
Reviews are written with the same tools: between 6.5% and 16.9% of peer-review text at major AI conferences may have been substantially modified by language models ([Liang et al., 2024](https://arxiv.org/abs/2403.07183)).

**Tests: what would show the way open for AI**

- **11.6a** · untested · checked 2026-12 — † An AI screen of AI-assisted applications predicts later job performance or contract completion as well as cover letters predicted it before language models.
- **11.6b** · untested · checked 2026-12 — After LLM adoption, hiring markets show no fall in how often top-ability workers are hired.
- **11.6c** · untested · checked 2026-12 — † Provenance or AI-detection tools reliably separate effortful from generated work at scale, so that effort can again serve as a signal.

**Research so far.** Why the cost lands on the receiver follows from an older account of communication.
Clark and Brennan treat it as a joint activity in which people try to minimise the work both sides do, from the start of each message to its being understood, not only their own.
Of the costs they list, formulating and producing a message fall on the sender, and receiving and understanding it on the addressee.
Where the addressee cannot ask back at once, as in email and letters, repairs by others are very costly, so senders revise before sending, and a fault is less excusable because the sender had the chance to revise; with a group of readers, the costs of reading, of faults and of repairs all rise (pp. 135–136, 142–147) ([Clark and Brennan, 1991](https://doi.org/10.1037/10096-006)).
A language model cuts the sender’s cost of formulating and producing to almost nothing and leaves the reader’s cost where it was, so the sender’s effort no longer rises with what a message asks of its readers.
The chapter, from 1991, concerns two-way personal media and leaves books and other one-way media aside (p. 141); applying it to AI-written work is the atlas’s reading, not the authors’.

How large the shifted cost is has been measured so far only by asking the receivers.
In an online survey of 1,150 full-time US desk workers in September 2025 by BetterUp and the Stanford Social Media Lab, 40% said they had received “workslop” in the past month: AI-generated work that looks good but lacks the substance to move a task forward.
They put it at about 15% of the work they receive and spent on average 1 hour 56 minutes dealing with each instance, which the researchers value at \$186 per employee a month from self-reported salaries.
About half saw the sender as less creative, capable and reliable afterwards, and about a third were less willing to work with them ([Liu, 2025](https://www.cnbc.com/make-it/2025/09/23/ai-generated-workslop-is-destroying-productivity-and-teams-researchers-say.html); [BetterUp, 2025](https://www.betterup.com/workslop)).
The figures are self-reported, the survey’s method has not been published in detail, and they leave out the time the tools saved those who sent the work.

For the freelance platform in the example, a structural model estimates that if written applications stop signalling ability, workers in the top fifth are hired 19% less often and those in the bottom fifth 14% more often ([Galdin and Silbert, 2025](https://arxiv.org/abs/2511.08785)).
Theory predicts pooling once cheap artefacts look as good as costly ones.
In simulation, the high-quality seller’s premium collapsed from 0.20 of the problem’s value to zero, and participation by high types fell from 88% to 68% ([Bauer, 2026](https://arxiv.org/abs/2607.26327)).

The strongest counter is in the same paper: an outcome-based warranty, with damages at least as large as the value at stake and collectible, restores separation at any level of AI capability ([Bauer, 2026](https://arxiv.org/abs/2607.26327)).
That matches the entry’s “signals that stay costly”.
None of the criteria above has been decided.
For the second, the evidence is proxies.
The fall in what employers paid for tailored applications is observed, but the 19% fall in top-fifth hires is a model estimate, not an observed fall.
The nearest observed evidence comes from nearly 10,000 firms: AI-written edits cut how much profile text predicts later pay by 17.5%, and in entry-level roles more exposed to this, firms screened harder (by 0.28 standard deviations) and kept the quality of those they hired, with unchanged promotion and 0.9% higher retention, while hiring fell 5.7%, a fall not significant after correction for multiple tests (pp. 3, 32–33) ([Ramani and Zhang, 2026](https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view)).
That measures the average quality and number of hires, not how often top-ability workers are hired, so the test is untested.
Liability, reputation and close reading remain the substitutes, and all take people’s time or an answerable party.

<details><summary>References (8)</summary>

- Stenberg. The end of the curl bug-bounty. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/, 2026. https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/
- Anais Galdin and Jesse Silbert. Making Talk Cheap: Generative AI and Labor Market Signaling. arXiv:2511.08785, 2025. URL https://arxiv.org/abs/2511.08785. https://arxiv.org/abs/2511.08785
- Weixin Liang et al. Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews. arXiv:2403.07183, 2024. URL https://arxiv.org/abs/2403.07183. https://arxiv.org/abs/2403.07183
- Herbert H. Clark and Susan E. Brennan. Grounding in communication. In Lauren B. Resnick, John M. Levine, and Stephanie D. Teasley, editors, Perspectives on Socially Shared Cognition, pages 127–149. American Psychological Association, Washington, DC, 1991. doi:10.1037/10096-006. https://doi.org/10.1037/10096-006
- Jennifer Liu. AI-generated 'workslop' is here. It's killing teamwork and causing a multimillion dollar productivity problem, researchers say. CNBC Make It, 23 September 2025, 2025. URL https://www.cnbc.com/make-it/2025/09/23/ai-generated-workslop-is-destroying-productivity-and-teams-researchers-say.html. https://www.cnbc.com/make-it/2025/09/23/ai-generated-workslop-is-destroying-productivity-and-teams-researchers-say.html
- BetterUp. Workslop: The Hidden Cost of AI-Generated Busywork. BetterUp Labs, 2025. URL https://www.betterup.com/workslop. https://www.betterup.com/workslop
- Andreas Bauer. The Last Costly Signal: How Generative AI Collapses Competence Signaling and Why Liability Sustains Markets for Expert Services. arXiv:2607.26327, 2026. URL https://arxiv.org/abs/2607.26327. https://arxiv.org/abs/2607.26327
- Ramani and Zhang. Adversarial Hiring. https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view, 2026. URL https://drive.google.com/file/d/1\_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view. https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view

</details>

## People rarely check what AI tells them

*Source of the limit: structural.*

More and more people get their answers from AI, and most of them take the answer as given.
When Google shows an AI summary, users click through to any result about half as often as when it does not, and almost never to the summary’s own sources ([Chapekis, Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/)).
In experiments, people who read an AI answer decided as fast as they could and accepted it when it was wrong, and ended up less accurate than people with no help ([Si et al., 2024](https://arxiv.org/abs/2310.12558)) or with ordinary web search ([Spatharioti et al., 2023](https://arxiv.org/abs/2307.03744)).
Since AI answers are still sometimes wrong, the checking that individuals no longer do falls to someone else: the AI’s makers, the publishers of the sources, or tools that flag doubtful answers.
So as individuals check less, the need for someone to check grows.
Signs of doubt in the answer itself, such as flagging uncertain figures, bring some of the checking back.

**Example.** In March 2025 Pew Research Center tracked the browsing of 900 US adults across 68,879 Google searches, 12,593 of which showed an AI summary.
On pages with a summary, users clicked a traditional result on 8% of visits, against 15% on pages without one; they clicked a link inside the summary on 1% of visits; and they ended their browsing session after 26% of summary pages, against 16% of the others (sections “How we did this” and findings) ([Chapekis, Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/)).

What that means when the AI is wrong shows in a randomised experiment on buying a car.
Participants compared SUVs by cargo space against length, using either ordinary web search or an AI search tool, which on the last comparison gave the cargo space with the seats up instead of down.
On that task 93% of those using ordinary search chose correctly, against 47% of those using the AI.
Of the 30 AI users who asked a single question, 23 got the wrong answer and accepted it; no participant asked again after seeing an implausibly small figure, and the AI users rated the results as reliable as the others did (pp. 9–10) ([Spatharioti et al., 2023](https://arxiv.org/abs/2307.03744)).

**Tests: what would show the way open for AI**

- **11.7a** · not met · checked 2026-12 — When an AI answer is wrong, people who read it are at least as accurate as people given no AI help. *Evidence:* Checking claims with a wrong ChatGPT explanation, people were right 35% of the time, against 49% with no help and 54% with retrieved passages, and they spent as long on wrong explanations as on right ones (Si et al., pp. 5–6); on the car task, 47% of AI users chose correctly against 93% with ordinary search (Spatharioti et al., p. 9).
- **11.7b** · not met · checked 2026-12 — In field data, people follow the sources of AI answers at least as often as they follow results when no AI answer is shown. *Evidence:* Clicks on any result fell from 15% to 8% of visits when a summary was shown, and clicks on the summary’s sources were 1% ([Chapekis, Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/)). In surveys in six countries, 33% of those who saw AI search answers said they always or often clicked the links, and 28% rarely or never (pp. 32–33) ([Simon et al., 2025](https://doi.org/10.60625/risj-5bjv-yt69)). Those who trust the answers click more (46%) than those who distrust them (20%), so clicks may be for more detail rather than checking (p. 35).
- **11.7c** · partly met · checked 2026-12 — A way of presenting AI answers keeps people’s accuracy at or above their accuracy without AI both when the AI is wrong and when it is right. *Evidence:* Showing arguments for and against a claim kept accuracy above no help in both cases (56% against 49% when the plain explanation was wrong, 73% against 61% when it was right) but not above reading the passages, and cost accuracy when the AI was right (73% against 87%) (Si et al., pp. 5–7). Flagging low-confidence figures raised accuracy on the error task from 26% to 53–58%, with no no-AI group in that experiment (Spatharioti et al., p. 12). Laboratory only, crowdworkers, short tasks.
- **11.7d** · untested · checked 2026-12 — In everyday use, answers people accept without checking are wrong no more often than the sources they would otherwise have read.

**Research so far.** The shift is fast.
In six countries surveyed in June and July 2025, about 2,000 people each, 54% had seen an AI answer to a search in the past week, more than had used any AI tool themselves (34%), and 50% of those who had seen one said they trusted these answers, against about 20% who distrusted them (pp. 6, 12, 31, 33–34) ([Simon et al., 2025](https://doi.org/10.60625/risj-5bjv-yt69)).
Respondents’ reasons were speed, convenience and the belief that the AI “knows” more because it draws on so much; many said they check answers on health or politics against other sources (p. 36), but this is what people say, not what they were seen to do.
In the laboratory, people read an AI explanation in about 1.0 minute per claim against 2.5 minutes for the source passages, and in their own words trusted it because it “looks convincing” or because they knew nothing of the topic (pp. 5–6) ([Si et al., 2024](https://arxiv.org/abs/2310.12558)).
Showing both the explanation and the sources did not help: people were no more accurate than with the sources alone (pp. 7–8).

Against the claim: on routine tasks, where the AI was right, people with AI were as accurate as those with ordinary search and twice as fast (95.3% against 92.3%, 1.6 against 3.4 minutes), so not checking costs nothing when the answer is right (pp. 7, 9) ([Spatharioti et al., 2023](https://arxiv.org/abs/2307.03744)).
Cues of doubt bring checking back: with low-confidence figures flagged, people asked follow-up questions and more than doubled their accuracy on the error task (p. 12).
The open question is how often everyday AI answers are wrong where it matters, which none of these studies measures.

<details><summary>References (4)</summary>

- Chapekis (Pew Research Center). Google users are less likely to click on links when an AI summary appears in the results. https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/, 2025. URL https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/. https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/
- Chenglei Si et al. Large Language Models Help Humans Verify Truthfulness – Except When They Are Convincingly Wrong. arXiv:2310.12558, 2024. URL https://arxiv.org/abs/2310.12558. https://arxiv.org/abs/2310.12558
- Sofia Eleni Spatharioti et al. Comparing Traditional and LLM-based Search for Consumer Choice: A Randomized Experiment. arXiv:2307.03744, 2023. URL https://arxiv.org/abs/2307.03744. https://arxiv.org/abs/2307.03744
- Felix M. Simon, Rasmus Kleis Nielsen, and Richard Fletcher. Generative AI and news report 2025. Oxford University Research Archive (ORA) (University of Oxford), 2025. doi:10.60625/risj-5bjv-yt69. https://doi.org/10.60625/risj-5bjv-yt69

</details>

## When faking is cheap, presence becomes proof

*Source of the limit: structural.*

As AI makes voices, faces and video calls cheap to fake, seeing and hearing someone online no longer proves who they are.
Trust then moves to what is still hard to fake: meeting in person, calling back on a known number, signing before a witness, or credentials issued after a physical check, and all of these take people’s time.
This entry is about signals of identity, not of quality and effort.
Where parties already trust a secure channel, or nothing much is at stake, the limit is small.

**Example.** In 2024 a finance employee of the engineering firm Arup in Hong Kong made transfers of about HK\$200 million, roughly 25 million dollars, to five accounts after a video conference in which the chief financial officer and other colleagues were deepfakes ([Noto, 2024](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/)).

Hiring shows the same shift.
In July 2024 the security firm KnowBe4 found that a principal software engineer it had just hired, after four video interviews, a background check and references, was, by its account and that of the FBI and Mandiant, a North Korean worker using a stolen US identity and a photo that had been altered with AI; the work laptop began loading malware as soon as it arrived.
The firm’s first lesson was better vetting, “making sure that they are physically where they are supposed to be” ([Sjouwerman, 2024](https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us)).

**Tests: what would show the way open for AI**

- **11.8a** · not met · checked 2026-12 — Content provenance survives the main distribution platforms and is checked by default, so that a signed video call or recording can be trusted without a call-back. *Evidence:* A 2026 review by Microsoft, a founder of the main standard, finds that provenance records can be stripped and that high-confidence validation needs secure capture hardware, so signed media cannot yet be trusted by default ([Young et al., 2026](https://arxiv.org/abs/2602.18681)).
- **11.8b** · untested · checked 2026-12 — Privacy-preserving personhood or identity credentials are issued at scale with a single offline step and then verified automatically, and fraud losses from impersonation fall.
- **11.8c** · untested · checked 2026-12 — Firms and banks drop call-back and in-person requirements for high-value instructions without a rise in losses.

**Research so far.** Proposals for personhood credentials, which let a person prove they are real without revealing who they are, rest on an offline step at issuance, such as appearing in person, because CAPTCHAs no longer stop capable AI ([Adler et al., 2024](https://arxiv.org/abs/2408.07892)).
A 2026 review by Microsoft, a founder of the main provenance standard, finds that provenance records can be stripped, that authentic media can be made to look synthetic, and that high-confidence validation needs secure hardware in the capturing device ([Young et al., 2026](https://arxiv.org/abs/2602.18681)).
Gartner predicted in 2024 that by 2026 about 30% of firms would no longer consider identity verification reliable on its own ([iTnews, 2024](https://www.itnews.com.au/news/traditional-identity-verification-unusable-by-2026-gartner-604713)).
Against the entry, provenance and credentials, once issued, verify without a person, so the human work may be a one-off cost per person rather than a cost per transaction.
None of the criteria is met; the second is the most promising.
Its fraud losses overlap with those of scams that trick customers into paying, which include impersonation; their UK losses rose 19% in 2025 ([UK Finance, 2026](https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf)).

<details><summary>References (6)</summary>

- Noto. Scammers siphon \$25M from engineering firm Arup via AI deepfake 'CFO'. https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/, 2024. https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/
- Sjouwerman. How a North Korean Fake IT Worker Tried to Infiltrate Us. https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us, 2024. URL https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us. https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us
- Jessica Young et al. Media Integrity and Authentication: Status, Directions, and Futures. arXiv:2602.18681, 2026. URL https://arxiv.org/abs/2602.18681. https://arxiv.org/abs/2602.18681
- Steven Adler et al. Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892, 2024. URL https://arxiv.org/abs/2408.07892. https://arxiv.org/abs/2408.07892
- iTnews. Traditional identity verification unusable by 2026: Gartner. https://www.itnews.com.au/news/traditional-identity-verification-unusable-by-2026-gartner-604713, 2024. https://www.itnews.com.au/news/traditional-identity-verification-unusable-by-2026-gartner-604713
- UK Finance. Annual Fraud Report 2026. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf, 2026. URL https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf. https://www.ukfinance.org.uk/system/files/2026-06/UK%20Finance%20Fraud%20Report%202026.pdf

</details>

## Capability claims come from those who need them believed

*Source of the limit: structural.*

A provider’s financing, customers and valuation rest on what buyers and investors expect its models to do, so the provider chooses which results to show: the benchmark, the setting, the version, the best of several tries, the demonstration that worked.
None of this needs a false statement.
A score from the strongest setting of an unreleased model is true for that model, and the best of many private variants is true for the one that was kept; but the buyer gets the product that is sold, at its price, on its own work.
The evaluators who check the claims often depend on the providers for money, data or access.
A firm that automates on such claims automates on expectations, and the gap shows only after the work has been handed over.
The limit is small where a claim can be checked cheaply and independently before it is relied on: a held-out test graded by an outside body, a pilot on the buyer’s own tasks, or a statement made under securities or consumer law, where a false claim is costly.

**Example.** In December 2024 the organisers of the ARC Prize verified that a preview of OpenAI’s o3 scored 75.7% on their semi-private puzzle set within their public compute limit, and 87.5% with more compute; OpenAI had trained it on 75% of the public training set ([Chollet, 2024](https://arcprize.org/blog/oai-o3-pub-breakthrough)).
The claim held for the system tested.
The o3 released in April 2025 was, as OpenAI confirmed, a different model, and on the same set it scored 41% at low and 53% at medium reasoning effort ([ARC Prize Foundation, 2025a](https://arcprize.org/blog/analyzing-o3-with-arc-agi)).

On Chatbot Arena, a public leaderboard, providers could test variants privately and publish only the best: one audit found 27 private variants tested by Meta before Llama 4 ([Singh et al., 2025](https://arxiv.org/abs/2504.20879)), and Meta’s own launch post gave Llama 4 Maverick’s arena score for “an experimental chat version” ([Meta, 2025](https://ai.meta.com/blog/llama-4-multimodal-intelligence/)).

**Tests: what would show the way open for AI**

- **11.9a** · partly met · checked 2026-12 — For the headline results of a provider’s launch, an evaluator that takes no money from the provider reproduces the score, within its stated margin, on held-out tasks, with the model and settings that are sold. *Evidence:* Partly met: an independent evaluator reproduced sold models’ scores, but only on a public benchmark, not on held-out tasks. ARC Prize verified an o3 preview at 75.7% and 87.5% on ARC-AGI-1 ([Chollet, 2024](https://arcprize.org/blog/oai-o3-pub-breakthrough)), but the o3 sold scored 41% and 53% ([ARC Prize Foundation, 2025a](https://arcprize.org/blog/analyzing-o3-with-arc-agi)); Google’s unreleased model scored 35 of 42 olympiad points ([Google DeepMind, 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)), the sold variation only bronze level ([Google, 2025](https://blog.google/products/gemini/gemini-2-5-deep-think/)), and Google commissioned its one outside test ([Burnham, 2025](https://epoch.ai/blog/deep-think-math)). ARC Prize, which takes xAI and Google donations, verifies sold models ([ARC Prize Foundation, 2025b](https://arcprize.org/blog/arc-prize-2025-results-analysis); [Kamradt, 2025](https://arcprize.org/blog/arc-prize-verified-program)); Epoch’s re-runs matched eight sold models’ self-reports, but on a public benchmark ([Lee and Edelman, 2025](https://epoch.ai/data-insights/self-reported-gpqa)).
- **11.9b** · not met · checked 2026-12 — Providers report, with each published score, how many variants and settings were tried and whether the scored model is the one sold. *Evidence:* No provider reports how many variants were tried: Meta tested 27 private variants before Llama 4 ([Singh et al., 2025](https://arxiv.org/abs/2504.20879)), the o3 scored in December 2024 is not the o3 sold ([ARC Prize Foundation, 2025a](https://arcprize.org/blog/analyzing-o3-with-arc-agi)), and the sold Deep Think is “a variation” of the olympiad model ([Google, 2025](https://blog.google/products/gemini/gemini-2-5-deep-think/)). Anthropic disclosed that its 79.4%, against 72.5% by default, came from parallel attempts filtered by its own scoring model, but not the number of variants tried ([Anthropic, 2025](https://www.anthropic.com/news/claude-4)).
- **11.9c** · untested · checked 2026-12 — A public record of the providers’ dated forecasts of capability and adoption shows at least half of them met by their date.

**Research so far.** The case for overstatement.
The audit of the arena in the example also estimated that Google and OpenAI had received 19.2% and 20.4% of all the arena’s data; most of its authors work at Cohere, a competing provider ([Singh et al., 2025](https://arxiv.org/abs/2504.20879)).
In February 2026 OpenAI stopped reporting a leading coding benchmark, SWE-bench Verified, after finding that all the frontier models it probed, its own, Anthropic’s and Google’s, could reproduce some of the reference fixes or problem statements, and so had seen them in training ([OpenAI, 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)); models also name the files to be fixed from the issue text alone more often on that benchmark than on other repositories ([Liang et al., 2025](https://arxiv.org/abs/2506.12286)).
Passing that benchmark is also not the same as being merged by maintainers ([METR, 2026](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)).
OpenAI funded the FrontierMath benchmark, owns its 300 problems and holds their solutions except for a 50-problem holdout, and the benchmark’s maker conceded that its communication with the mathematicians who wrote them “should have been more systematic and transparent” ([Besiroglu and Sevilla, 2025](https://epoch.ai/blog/openai-and-frontiermath)).
Google’s “Hands on with Gemini” video showed a fluid spoken exchange; the prompts behind it were still images with written text, some with hints ([Chen, 2023](https://developers.googleblog.com/en/how-its-made-interacting-with-gemini-through-multimodal-prompting)), and Google said it had made “a few edits” ([Coldewey, 2023](https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/)).
Regulators have begun to act on claims about AI itself, so far against marketing and small firms rather than frontier results: the SEC fined two investment advisers \$225,000 and \$175,000 for claiming AI they did not use ([Securities and Exchange Commission, 2024](https://www.sec.gov/newsroom/press-releases/2024-36)); the FTC’s “Operation AI Comply” included a firm that sold “the world’s first robot lawyer” ([Federal Trade Commission, 2024](https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes)); California found Tesla’s use of “autopilot” and “Full Self-Driving Capability” misleading ([California Department of Motor Vehicles, 2025](https://www.dmv.ca.gov/portal/news-and-media/dmv-finds-tesla-violated-california-state-law/)); and federal prosecutors charged the founder of a shopping app whose automation rate was, they allege, effectively zero, the work being done by contractors in the Philippines ([Rollet, 2025](https://techcrunch.com/2025/04/10/fintech-founder-charged-with-fraud-after-ai-shopping-app-found-to-be-powered-by-humans-in-the-philippines)).
Forecasts are claims too.
In March 2025 Anthropic’s chief executive said that within three to six months AI would be writing 90% of the code ([Council on Foreign Relations, 2025](https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic)); the best large-scale measure found about 29% of United States Python functions written by AI at the end of 2024 ([Daniotti et al., 2026](https://doi.org/10.1126/science.adz9311)), and no comparable measure has been found for the date he named.
This atlas was itself researched with Anthropic’s model, and its claims, including the forecast above, were treated with the same scepticism.

The case against.
Where outside bodies graded the results, frontier claims have mostly held in direction.
Besides the ARC result above, Google DeepMind’s 2025 olympiad result was graded and certified by the competition’s coordinators at 35 of 42 points ([Google DeepMind, 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)), a few months after the best model scored 12.6 of 42 on that year’s USA olympiad in an independent test ([Petrov et al., 2025](https://arxiv.org/abs/2503.21934)).
That result, too, was for a system not sold.
The Deep Think that Google released was “a variation” of it, reaching “Bronze-level performance” on the same olympiad by Google’s internal evaluations, with the full model given only to selected mathematicians ([Google, 2025](https://blog.google/products/gemini/gemini-2-5-deep-think/)); the one outside evaluation of the released version was “commissioned by Google” ([Burnham, 2025](https://epoch.ai/blog/deep-think-math)).
The ARC Prize verifies sold models on its held-out set, and in December 2025 reported Claude Opus 4.5 at 37.6% on ARC-AGI-2 ([ARC Prize Foundation, 2025b](https://arcprize.org/blog/arc-prize-2025-results-analysis)); but it now takes donations from xAI, Google and other labs, while stating that they do not affect verification, and it suspects that its first two puzzle sets are being overfitted ([Kamradt, 2025](https://arcprize.org/blog/arc-prize-verified-program); [ARC Prize Foundation, 2025b](https://arcprize.org/blog/arc-prize-2025-results-analysis)).
On a fresh copy of a widely used school mathematics benchmark, the 2024 frontier models of OpenAI, Anthropic and Google showed little or no sign of having memorised it, while some smaller model families did ([Zhang et al., 2024](https://arxiv.org/abs/2405.00332)).
On a public benchmark, sold models’ self-reports reproduce: for eight models from eight developers, Epoch AI’s own runs of GPQA Diamond came within 2.7 points below to 2.8 points above the developers’ scores, inside its margin of about 4 to 6 points; but the questions are public, not held out, only one model per developer was checked, and Epoch has taken OpenAI’s money for FrontierMath ([Lee and Edelman, 2025](https://epoch.ai/data-insights/self-reported-gpqa); [Besiroglu and Sevilla, 2025](https://epoch.ai/blog/openai-and-frontiermath)).
Independent re-runs can also rise.
OpenAI claimed “over 25%” on FrontierMath for the o3 preview in “aggressive test-time compute settings”, and the first independent run of the released model was reported at about 10% ([Wiggers, 2025](https://techcrunch.com/2025/04/20/openais-o3-ai-model-scores-lower-on-a-benchmark-than-the-company-initially-implied)); but the evaluator’s later runs of the same released model scored 17–19% on the same problem set, and up to 33% on a revised version ([Epoch AI, 2026](https://epoch.ai/data/benchmarks.csv)).
Benchmarks err in both directions: in the coding audit above, 59.4% of 138 problems that o3 could not reliably solve had flawed tests or descriptions ([OpenAI, 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
Some providers state how their best scores were obtained: Anthropic reported 72.5% on that coding benchmark for Claude Opus 4, and 79.4% from parallel attempts filtered by its own scoring model ([Anthropic, 2025](https://www.anthropic.com/news/claude-4)); the method is disclosed, but the higher score is not what a buyer gets by default.
The checkers have their own ties.
METR takes no money from AI companies but uses their free tokens and model access ([METR, 2026a](https://metr.org/about)), and an audit scoped and paid for by the audited firm “may be functionally indistinguishable from first-party audit” ([Raji et al., 2022](https://arxiv.org/abs/2206.04737)).

Why it matters for automation: news about future technology moves investment before it moves productivity ([Beaudry and Portier, 2006](https://doi.org/10.1257/aer.96.4.1293)), optimism builds capacity that investors may later lose ([Caballero, 2026](https://www.nber.org/papers/w34722)), and management practices spread beyond the evidence for them ([Abrahamson, 1991](https://doi.org/10.2307/258919)).
How far from the criteria: the first two are not met, and the third has not been measured.
Claims about what a frontier model can do at its best, where outside graders exist, have mostly held, though often at a higher cost or for a version that was not sold; the findings of falsehood concern marketing, products and dates.
The strongest counter is that independent checks have so far confirmed the direction of most frontier claims; the practical answer is that a firm should rely on what it has tested on its own work.

<details><summary>References (32)</summary>

- François Chollet. OpenAI o3 Breakthrough High Score on ARC-AGI-Pub. ARC Prize blog, 20 December 2024, 2024. URL https://arcprize.org/blog/oai-o3-pub-breakthrough. https://arcprize.org/blog/oai-o3-pub-breakthrough
- ARC Prize Foundation. Analyzing o3 and o4-mini with ARC-AGI. https://arcprize.org/blog/analyzing-o3-with-arc-agi, 2025a. URL https://arcprize.org/blog/analyzing-o3-with-arc-agi. https://arcprize.org/blog/analyzing-o3-with-arc-agi
- Shivalika Singh et al. The Leaderboard Illusion. arXiv:2504.20879, 2025. URL https://arxiv.org/abs/2504.20879. https://arxiv.org/abs/2504.20879
- Meta. The Llama 4 herd: The beginning of a new era of natively multimodal AI innovation. https://ai.meta.com/blog/llama-4-multimodal-intelligence/, 2025. URL https://ai.meta.com/blog/llama-4-multimodal-intelligence/. https://ai.meta.com/blog/llama-4-multimodal-intelligence/
- Google DeepMind. Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/, 2025. https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/
- Google. Try Deep Think in the Gemini app. https://blog.google/products/gemini/gemini-2-5-deep-think/, 2025. URL https://blog.google/products/gemini/gemini-2-5-deep-think/. https://blog.google/products/gemini/gemini-2-5-deep-think/
- Burnham. Evaluating Gemini 2.5 Deep Think's math capabilities. https://epoch.ai/blog/deep-think-math, 2025. URL https://epoch.ai/blog/deep-think-math. https://epoch.ai/blog/deep-think-math
- ARC Prize Foundation. ARC Prize 2025 Results & Analysis. https://arcprize.org/blog/arc-prize-2025-results-analysis, 2025b. URL https://arcprize.org/blog/arc-prize-2025-results-analysis. https://arcprize.org/blog/arc-prize-2025-results-analysis
- Kamradt. Announcing ARC Prize Verified. https://arcprize.org/blog/arc-prize-verified-program, 2025. URL https://arcprize.org/blog/arc-prize-verified-program. https://arcprize.org/blog/arc-prize-verified-program
- Lee and Edelman. AI developers accurately report GPQA Diamond scores for recent models. https://epoch.ai/data-insights/self-reported-gpqa, 2025. URL https://epoch.ai/data-insights/self-reported-gpqa. https://epoch.ai/data-insights/self-reported-gpqa
- Anthropic. Introducing Claude 4. https://www.anthropic.com/news/claude-4, 2025. URL https://www.anthropic.com/news/claude-4. https://www.anthropic.com/news/claude-4
- OpenAI. Why we no longer evaluate SWE-bench Verified. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/, 2026. URL https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- Shanchao Liang, Spandan Garg, and Roshanak Zilouchian Moghaddam. The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason. arXiv:2506.12286, 2025. URL https://arxiv.org/abs/2506.12286. https://arxiv.org/abs/2506.12286
- METR. Many SWE-bench-passing PRs would not be merged into main. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/, 2026. URL https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/. https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
- Besiroglu and Sevilla. Clarifying the creation and use of the FrontierMath benchmark. https://epoch.ai/blog/openai-and-frontiermath, 2025. URL https://epoch.ai/blog/openai-and-frontiermath. https://epoch.ai/blog/openai-and-frontiermath
- Chen. How it's Made: Interacting with Gemini through multimodal prompting. https://developers.googleblog.com/en/how-its-made-interacting-with-gemini-through-multimodal-prompting, 2023. URL https://developers.googleblog.com/en/how-its-made-interacting-with-gemini-through-multimodal-prompting. https://developers.googleblog.com/en/how-its-made-interacting-with-gemini-through-multimodal-prompting
- Coldewey. Google's best Gemini demo was faked. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/, 2023. URL https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/. https://techcrunch.com/2023/12/07/googles-best-gemini-demo-was-faked/
- Securities and Exchange Commission. SEC Charges Two Investment Advisers with Making False and Misleading Statements About Their Use of Artificial Intelligence. https://www.sec.gov/newsroom/press-releases/2024-36, 2024. URL https://www.sec.gov/newsroom/press-releases/2024-36. https://www.sec.gov/newsroom/press-releases/2024-36
- Federal Trade Commission. FTC Announces Crackdown on Deceptive AI Claims and Schemes. https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes, 2024. URL https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes. https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes
- California Department of Motor Vehicles. DMV Finds Tesla Violated California State Law. https://www.dmv.ca.gov/portal/news-and-media/dmv-finds-tesla-violated-california-state-law/, 2025. URL https://www.dmv.ca.gov/portal/news-and-media/dmv-finds-tesla-violated-california-state-law/. https://www.dmv.ca.gov/portal/news-and-media/dmv-finds-tesla-violated-california-state-law/
- Rollet. Fintech founder charged with fraud after 'AI' shopping app found to be powered by humans in the Philippines. https://techcrunch.com/2025/04/10/fintech-founder-charged-with-fraud-after-ai-shopping-app-found-to-be-powered-by-humans-in-the-philippines, 2025. URL https://techcrunch.com/2025/04/10/fintech-founder-charged-with-fraud-after-ai-shopping-app-found-to-be-powered-by-humans-in-the-philippines. https://techcrunch.com/2025/04/10/fintech-founder-charged-with-fraud-after-ai-shopping-app-found-to-be-powered-by-humans-in-the-philippines
- Council on Foreign Relations. CEO Speaker Series with Dario Amodei of Anthropic (transcript). https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic, 2025. URL https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic. https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic
- Simone Daniotti et al. Who is using AI to code? Global diffusion and impact of generative AI. Science, 2026. doi:10.1126/science.adz9311. https://doi.org/10.1126/science.adz9311
- Ivo Petrov et al. Proof or Bluff? Evaluating LLMs on 2025 USA Math Olympiad. arXiv:2503.21934, 2025. URL https://arxiv.org/abs/2503.21934. https://arxiv.org/abs/2503.21934
- Hugh Zhang et al. A Careful Examination of Large Language Model Performance on Grade School Arithmetic. arXiv:2405.00332, 2024. URL https://arxiv.org/abs/2405.00332. https://arxiv.org/abs/2405.00332
- Wiggers. OpenAI's o3 AI model scores lower on a benchmark than the company initially implied. https://techcrunch.com/2025/04/20/openais-o3-ai-model-scores-lower-on-a-benchmark-than-the-company-initially-implied, 2025. URL https://techcrunch.com/2025/04/20/openais-o3-ai-model-scores-lower-on-a-benchmark-than-the-company-initially-implied. https://techcrunch.com/2025/04/20/openais-o3-ai-model-scores-lower-on-a-benchmark-than-the-company-initially-implied
- Epoch AI. Epoch AI Benchmarking Hub: benchmark runs (data file, accessed 20 December 2026). https://epoch.ai/data/benchmarks.csv, 2026. URL https://epoch.ai/data/benchmarks.csv. https://epoch.ai/data/benchmarks.csv
- METR. About METR. https://metr.org/about, 2026a. URL https://metr.org/about. https://metr.org/about
- Inioluwa Deborah Raji et al. Outsider Oversight: Designing a Third Party Audit Ecosystem for AI Governance. arXiv:2206.04737, 2022. URL https://arxiv.org/abs/2206.04737. https://arxiv.org/abs/2206.04737
- Paul Beaudry and Franck Portier. Stock Prices, News, and Economic Fluctuations. American Economic Review, 2006. doi:10.1257/aer.96.4.1293. https://doi.org/10.1257/aer.96.4.1293
- Ricardo J. Caballero. Speculative Growth and the AI "Bubble". NBER Working Paper w34722, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w34722. https://www.nber.org/papers/w34722
- Eric Abrahamson. Managerial Fads and Fashions: The Diffusion and Rejection of Innovations. Academy of Management Review, 1991. doi:10.2307/258919. https://doi.org/10.2307/258919

</details>

## Across the economy, judging work keeps gaining on producing work

*Source of the limit: market.*

Across the US economy, occupations whose tasks are mostly judging output (reviewing, auditing, diagnosing, approving) have grown faster than occupations whose tasks are mostly producing it, and generative AI has not reversed this so far ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
If AI makes a first draft cheap while someone must still certify, answer for and pass judgement on the result, the work that is left for people moves from producing to checking, and checking takes a larger share of jobs.
The pattern is older than generative AI.
It runs mainly between broad groups of occupations, such as health, education and management against office support, and so far it shows no sign of speeding up after 2022 ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
A paid workforce that checks AI output itself (raters, annotators, red-teamers, auditors) exists, but no published series counts it, so whether checking AI is becoming an industry of its own cannot yet be measured ([Wagner et al., 2026](https://data-workers.org/policy-iloconvention/)).
This entry covers the split between judging and producing work across the economy, not checking inside one firm or one task.

**Example.** Scoring all 19,265 task statements in the US O\*NET database as producing ("execution") or judging ("evaluation"), and linking them to national employment statistics for 323 white-collar occupation groups, Gan finds that employment grew more slowly in execution-heavy occupations in every window since 2012.
The annualised slopes are –0.088 in 2012–2016, –0.136 in 2016–2019, –0.103 in 2019–2022 and –0.136 in 2022–2025, and equality across the four windows is not rejected (p = 0.21), so the gradient predates generative AI and shows no break after it (pp. 15–16).
Over 2019–2025, O\*NET’s own ratings of evaluation activities predicted employment growth more strongly still: +0.104 per standard deviation (t = 4.9), against an execution coefficient of –0.376 (p. 15).
The author reads this as "evaluation-heavy occupations grew over 2019–2025" (p. 15), and notes that rising demand for health, education, management and regulated professional services is another description of the same fact (p. 19).

**Tests: what would show the way open for AI**

- **11.10a** · not met · checked 2026-12 — Since 2022, employment in occupations whose work is mainly judging output falls relative to occupations whose work is mainly producing it. *Evidence:* The opposite holds. Execution-heavy white-collar occupations grew more slowly in 2022–2025 (annualised slope –0.136) as in every window since 2012, with no detected break (pp. 4, 16); the O\*NET evaluation-activity composite predicts higher 2019–2025 growth (p. 15). The design can reject only large changes in slope (minimum detectable difference about 0.089 a year, p. 16), and with family fixed effects the execution coefficient falls from about –0.70 to –0.14 and loses significance (p. 18) ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
- **11.10b** · untested · checked 2026-12 — The paid workforce employed to check AI output (raters, annotators, red-teamers, auditors) stops growing or shrinks as AI judges take over the checking.
- **11.10c** · not met · checked 2026-12 — In sectors that adopted AI earlier, occupations whose work is mainly judging lose ground relative to the same occupations in other sectors. *Evidence:* Comparing the same occupation across industries, execution-heavy occupations, not evaluation-heavy ones, shrank faster in 2022–2025 in sectors with more 2017 AI use (b = –0.50, p = 0.011), but the 2016–2019 estimate is similar (–0.60, p = 0.235), the gradient turns positive once software adoption enters, and no gradient appears across industries within a sector (pp. 20–21). The author concludes the design "does not attribute any part of the execution gradient to AI adoption" (p. 21) ([Gan, 2026](https://arxiv.org/abs/2607.20807)).

**Research so far.** The mechanism has a simple form.
If some share of judging work stays human because certification, liability and ownership of judgement cannot be fully delegated, cheaper AI execution cuts human labour most where work is mostly execution (pp. 5–6); and if cheaper execution raises the number of outputs to check while checking capacity is fixed, the share that can be checked falls unless the check can be mechanised (p. 7) ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
Data work for AI covers producing, cleaning, labelling and annotating data, content moderation, and verifying outputs to optimise or retrain systems (pp. 8, 11), and the authors of a policy report on it argue that this work "is structurally necessary to artificial intelligence" (p. 12) ([Wagner et al., 2026](https://data-workers.org/policy-iloconvention/)).
Neither source counts how many people check AI output or how that number has moved.

The evidence against is strong in three places.
First, the judging-producing gradient is not an AI effect: it is present from 2012, lies largely between occupational families, and adds little beyond O\*NET’s existing evaluation ratings (raising the R-squared by only 0.006 to 0.011, pp. 3, 15) ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
Second, exposure to language models does show a change: its employment gradient is significantly steeper in 2022–2025 than in the pandemic window (–0.089 against –0.035 a year, p = 0.009, p. 17), and post-2022 employment fell most, by 11.5%, in occupations both high in execution and high in observed AI use (p. 21), so AI may be cutting producing work before it adds judging work ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
Third, execution-heavy occupations had higher relative wage growth over 2019–2025 (+0.102, pp. 22–23), which does not fit a simple story of falling demand for producing work ([Gan, 2026](https://arxiv.org/abs/2607.20807)).
The model also predicts that if judgement is learnt by doing execution, the supply of judges falls only after a cohort lag, and that prediction remains untested (pp. 1, 27) ([Gan, 2026](https://arxiv.org/abs/2607.20807)).

<details><summary>References (2)</summary>

- Li Gan. Execution and Evaluation: Task Content, Labor Demand, and the Evaluator Pipeline. arXiv:2607.20807, 2026. URL https://arxiv.org/abs/2607.20807. https://arxiv.org/abs/2607.20807
- Salim Wagner et al. Data Work in the ILO Platform Labor Convention. DAIR Institute policy report, 2026. URL https://data-workers.org/policy-iloconvention/. https://data-workers.org/policy-iloconvention/

</details>

## Where the chapter stands

Where answers can be checked formally, AI is close to checking AI, and that part of the chapter is shrinking.
Where they cannot, errors grow more correlated with capability, rare failures take years of evidence to rule out, models do not know reliably when they are wrong, and cheap output erodes the signals people used.
Of those tests, one is met in part; the others are not met or not yet run.
People who get answers from AI rarely check them: when the AI is wrong they end up less accurate than people with no help, and they follow its sources less often than they follow ordinary search results; showing doubt in the answer brings some checking back.
Across the economy, occupations that judge work have kept gaining on those that produce it, a trend older than generative AI, and nobody counts the people paid to check AI output.
Signals of identity erode too: cheap fakes are moving trust about identity to channels that are hard to fake, and how much human verification work this adds has not been measured.
Frontier capability claims, where outside graders exist, have mostly held in direction, often for a costlier or unreleased version; for a firm, the claim that counts is the one it has tested on its own work.

## Where the ideas come from

Verification as the cost that does not fall is the central argument of [Catalini et al. (2026)](https://arxiv.org/abs/2602.20946), the closest work to this atlas.
An AI judge no better than the model it evaluates can save at most a factor of two in human labels ([Dorner et al., 2024](https://arxiv.org/abs/2410.13341)).
Agreement among AI judges overstates the evidence because their errors are dependent ([Hossain et al., 2026](https://arxiv.org/abs/2609.22512); [Yue and Vance, 2026](https://arxiv.org/abs/2612.02380)).
That the value of a decision rises with the resources it steers is classical ([Rosen, 1982](https://doi.org/10.2307/3003456)), and chief-executive pay rises with firm size ([Gabaix and Landier, 2008](https://doi.org/10.1162/qjec.2008.123.1.49)).
The value of keeping options open under irreversibility is the real-options literature ([Henry, 1974](https://ideas.repec.org/a/aea/aecrev/v64y1974i6p1006-12.html); [Dixit and Pindyck, 1994](https://openlibrary.org/isbn/9780691034102)).

The statistics of ultra-high reliability are settled: life-critical reliability cannot be demonstrated by testing ([Butler and Finelli, 1993](https://doi.org/10.1109/32.210303); [Kalra and Paddock, 2016](https://doi.org/10.1016/j.tra.2016.09.010)), and accidents in tightly coupled systems are normal ([Perrow, 1999](https://openlibrary.org/isbn/9780691004129)).

AI collapses written signals in some labour markets ([Galdin and Silbert, 2025](https://arxiv.org/abs/2511.08785)).
In experiments, it made screening of job applicants and start-up pitches 4–9% less accurate, though for senders from non-English-speaking countries screening became more accurate, because there ChatGPT helped experts more than non-experts ([Cowgill et al., 2026](https://doi.org/10.1287/mnsc.2024.07027)).
Liability may be the last costly signal ([Bauer, 2026](https://arxiv.org/abs/2607.26327)).

Model judges, like crowd raters, rank longer answers with minor factual errors above short correct ones ([Wu and Aji, 2023](https://arxiv.org/abs/2307.03025)), and models tend to tell users what they want to hear ([Sharma et al., 2023](https://arxiv.org/abs/2310.13548)).

The strongest counter to this chapter is AI that checks AI: debate between models ([Irving et al., 2018](https://arxiv.org/abs/1805.00899)), weak models supervising strong ones ([Burns et al., 2023](https://arxiv.org/abs/2312.09390)), AI critics that find bugs humans miss ([McAleese et al., 2024](https://arxiv.org/abs/2407.00215)), and formal verification of generated code ([Dalrymple et al., 2024](https://arxiv.org/abs/2405.06624); [Bursuc et al., 2025](https://arxiv.org/abs/2509.22908)).
Where work can be specified formally, this moves the human check to the specification rather than removing it.
The counter-literature itself concedes limits: the success of oversight falls as the capability gap between overseer and overseen grows ([Engels et al., 2025](https://arxiv.org/abs/2504.18530)), and monitoring a model’s reasoning is a fragile opportunity ([Korbak et al., 2025](https://arxiv.org/abs/2507.11473)).
In an audit for hidden objectives, human teams with access to a model’s weights and training data succeeded, while a team with access only through the interface did not ([Marks et al., 2025](https://arxiv.org/abs/2503.10965)).
In a practitioner survey, most teams evaluated their agents mainly by people (Chapter [9](09-the-slowest-part-sets-the-pace.md)) ([Pan et al., 2025](https://arxiv.org/abs/2512.04123)), and AI legal research tools still gave wrong answers in a sizeable share of queries ([Magesh et al., 2025](https://doi.org/10.1111/jels.12413)).

The strongest recent case for a chain that ends without people is mathematics: the 2026 Lean proof of the Riemann hypothesis found with Claude, told in the entry *Every check must end in something outside the AI* ([Alpöge, 2026](https://alpo.ge/remark.pdf)).
Trust in high-stakes uses can be built, as the screening and driving records in the entry *Rare failures cannot be ruled out by testing alone* show ([Eisemann et al., 2025](https://doi.org/10.1038/s41591-024-03408-6); [Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)).
This weakens the claim that rare failures cannot be handled, and shifts it to the cost and time of building the evidence.

Even a well-calibrated language model must make up some facts, about as often as facts appear only once in its training data ([Kalai and Vempala, 2023](https://arxiv.org/abs/2311.14648)); training and evaluation reward confident guesses over admitting doubt, so errors often come without warning ([Kalai et al., 2025](https://arxiv.org/abs/2509.04664)).
Success on every one of several repeated tries falls far below success on one try ([Yao et al., 2024](https://arxiv.org/abs/2406.12045)), performance drops when a task is revealed over several turns instead of all at once (Chapter [1](01-purpose-comes-from-people.md)) ([Laban et al., 2025](https://arxiv.org/abs/2505.06120)), and multi-agent systems fail in recurring ways ([Cemri et al., 2025](https://arxiv.org/abs/2503.13657)).

On identity, the growing difficulty of telling people from machines online is the premise of proposals for personhood credentials ([Adler et al., 2024](https://arxiv.org/abs/2408.07892)).
Provenance standards attach signed records of origin to media, but their records can be stripped and their strongest guarantees need secure capture hardware ([Young et al., 2026](https://arxiv.org/abs/2602.18681)).
The threat is documented and the responses are being built; how much human verification work it adds has not been measured.

<details><summary>References (36)</summary>

- Florian E. Dorner, Vivian Y. Nastl, and Moritz Hardt. Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data. arXiv:2410.13341, 2024. URL https://arxiv.org/abs/2410.13341. https://arxiv.org/abs/2410.13341
- Elias Hossain, Niloofar Yousefi, and Ser-Nam Lim. Agreement Overstates Evidence: Error Dependence in LLM Judge Consensus. arXiv:2609.22512, 2026. URL https://arxiv.org/abs/2609.22512. https://arxiv.org/abs/2609.22512
- Liang Yue and Eric A. Vance. Taught Alike, Graded Alike: Why Better Models Make the Same Mistakes. arXiv:2612.02380, 2026. URL https://arxiv.org/abs/2612.02380. https://arxiv.org/abs/2612.02380
- Sherwin Rosen. Authority, Control, and the Distribution of Earnings. The Bell Journal of Economics, 1982. doi:10.2307/3003456. https://doi.org/10.2307/3003456
- Xavier Gabaix and Augustin Landier. Why Has CEO Pay Increased So Much? The Quarterly Journal of Economics, 2008. doi:10.1162/qjec.2008.123.1.49. https://doi.org/10.1162/qjec.2008.123.1.49
- Claude Henry. Investment Decisions Under Uncertainty: The “Irreversibility Effect”. American Economic Review, 64 (6): 1006–1012, 1974. URL https://ideas.repec.org/a/aea/aecrev/v64y1974i6p1006-12.html. https://ideas.repec.org/a/aea/aecrev/v64y1974i6p1006-12.html
- Avinash K. Dixit and Robert S. Pindyck. Investment under Uncertainty. Princeton University Press, Princeton, NJ, 1994. URL https://openlibrary.org/isbn/9780691034102. https://openlibrary.org/isbn/9780691034102
- Christian Catalini, Xiang Hui, and Jane Wu. Some Simple Economics of AGI. arXiv:2602.20946, 2026. URL https://arxiv.org/abs/2602.20946. https://arxiv.org/abs/2602.20946
- Ricky W. Butler and George B. Finelli. The infeasibility of quantifying the reliability of life-critical real-time software. IEEE Transactions on Software Engineering, 1993. doi:10.1109/32.210303. https://doi.org/10.1109/32.210303
- Nidhi Kalra and Susan M. Paddock. Driving to safety: How many miles of driving would it take to demonstrate autonomous vehicle reliability? Transportation Research Part A: Policy and Practice, 2016. doi:10.1016/j.tra.2016.09.010. https://doi.org/10.1016/j.tra.2016.09.010
- Charles Perrow. Normal Accidents: Living with High-Risk Technologies (updated edition). Princeton University Press, Princeton, NJ, 1999. URL https://openlibrary.org/isbn/9780691004129. https://openlibrary.org/isbn/9780691004129
- Anais Galdin and Jesse Silbert. Making Talk Cheap: Generative AI and Labor Market Signaling. arXiv:2511.08785, 2025. URL https://arxiv.org/abs/2511.08785. https://arxiv.org/abs/2511.08785
- Bo Cowgill, Pablo Hernández-Lagos, and Nataliya Langburd Wright. Does AI Cheapen Talk? Theory and Evidence from Global Entrepreneurship and Hiring. Management Science, 2026. doi:10.1287/mnsc.2024.07027. https://doi.org/10.1287/mnsc.2024.07027
- Andreas Bauer. The Last Costly Signal: How Generative AI Collapses Competence Signaling and Why Liability Sustains Markets for Expert Services. arXiv:2607.26327, 2026. URL https://arxiv.org/abs/2607.26327. https://arxiv.org/abs/2607.26327
- Minghao Wu and Alham Fikri Aji. Style Over Substance: Evaluation Biases for Large Language Models. arXiv:2307.03025, 2023. URL https://arxiv.org/abs/2307.03025. https://arxiv.org/abs/2307.03025
- Mrinank Sharma et al. Towards Understanding Sycophancy in Language Models. arXiv:2310.13548, 2023. URL https://arxiv.org/abs/2310.13548. https://arxiv.org/abs/2310.13548
- Geoffrey Irving, Paul Christiano, and Dario Amodei. AI safety via debate. arXiv:1805.00899, 2018. URL https://arxiv.org/abs/1805.00899. https://arxiv.org/abs/1805.00899
- Collin Burns et al. Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision. arXiv:2312.09390, 2023. URL https://arxiv.org/abs/2312.09390. https://arxiv.org/abs/2312.09390
- Nat McAleese et al. LLM Critics Help Catch LLM Bugs. arXiv:2407.00215, 2024. URL https://arxiv.org/abs/2407.00215. https://arxiv.org/abs/2407.00215
- David Dalrymple et al. Towards Guaranteed Safe AI: A Framework for Ensuring Robust and Reliable AI Systems. arXiv:2405.06624, 2024. URL https://arxiv.org/abs/2405.06624. https://arxiv.org/abs/2405.06624
- Sergiu Bursuc et al. A benchmark for vericoding: formally verified program synthesis. arXiv:2509.22908, 2025. URL https://arxiv.org/abs/2509.22908. https://arxiv.org/abs/2509.22908
- Joshua Engels et al. Scaling Laws For Scalable Oversight. arXiv:2504.18530, 2025. URL https://arxiv.org/abs/2504.18530. https://arxiv.org/abs/2504.18530
- Tomek Korbak et al. Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety. arXiv:2507.11473, 2025. URL https://arxiv.org/abs/2507.11473. https://arxiv.org/abs/2507.11473
- Samuel Marks et al. Auditing language models for hidden objectives. arXiv:2503.10965, 2025. URL https://arxiv.org/abs/2503.10965. https://arxiv.org/abs/2503.10965
- Melissa Z. Pan et al. Measuring Agents in Production. arXiv:2512.04123, 2025. URL https://arxiv.org/abs/2512.04123. https://arxiv.org/abs/2512.04123
- Varun Magesh et al. Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools. Journal of Empirical Legal Studies, 2025. doi:10.1111/jels.12413. https://doi.org/10.1111/jels.12413
- Levent Alpöge. Remark on a proof of the Riemann Hypothesis with Claude. Author's web page, 20 November 2026 (four-page note, untitled), 2026. URL https://alpo.ge/remark.pdf. https://alpo.ge/remark.pdf
- Nora Eisemann et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening. Nature Medicine, 2025. doi:10.1038/s41591-024-03408-6. https://doi.org/10.1038/s41591-024-03408-6
- Kristofer D. Kusano et al. Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 2025. doi:10.1080/15389588.2025.2499887. https://doi.org/10.1080/15389588.2025.2499887
- Adam Tauman Kalai and Santosh S. Vempala. Calibrated Language Models Must Hallucinate. arXiv:2311.14648, 2023. URL https://arxiv.org/abs/2311.14648. https://arxiv.org/abs/2311.14648
- Adam Tauman Kalai et al. Why Language Models Hallucinate. arXiv:2509.04664, 2025. URL https://arxiv.org/abs/2509.04664. https://arxiv.org/abs/2509.04664
- Shunyu Yao et al. \$\$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. arXiv:2406.12045, 2024. URL https://arxiv.org/abs/2406.12045. https://arxiv.org/abs/2406.12045
- Philippe Laban et al. LLMs Get Lost In Multi-Turn Conversation. arXiv:2505.06120, 2025. URL https://arxiv.org/abs/2505.06120. https://arxiv.org/abs/2505.06120
- Mert Cemri et al. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025. URL https://arxiv.org/abs/2503.13657. https://arxiv.org/abs/2503.13657
- Steven Adler et al. Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892, 2024. URL https://arxiv.org/abs/2408.07892. https://arxiv.org/abs/2408.07892
- Jessica Young et al. Media Integrity and Authentication: Status, Directions, and Futures. arXiv:2602.18681, 2026. URL https://arxiv.org/abs/2602.18681. https://arxiv.org/abs/2602.18681

</details>

---

[← 10. AI changes how work is organised](10-ai-changes-how-work-is-organised.md) · [Contents](../README.md#contents) · [12. Systems must be kept working →](12-systems-must-be-kept-working.md)
