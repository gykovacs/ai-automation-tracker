# 22. Will capability or its funding stall?

*Part VIII. What follows*

The main reasons do not depend on a ceiling for capability, though the entries marked † rest partly on present capability, and many tests elsewhere are, for now, thresholds of capability.
The following are claims that capability itself may stall or stay uneven.
One bet is not about capability: whether the providers’ business can pay for the frontier; there a met test means the supply of AI continues.
The tests carry no †, because every one of them is a test of capability or of its supply.
They are contested, and the argument does not need them: if they hold, they strengthen the argument; if they fail, it still stands.
The 2026 evidence below moved against most of them.

**Entries**

- [Every exponential bends](#every-exponential-bends)
- [New ways of framing a problem come from people](#new-ways-of-framing-a-problem-come-from-people)
- [AI still needs far more examples than people do](#ai-still-needs-far-more-examples-than-people-do)
- [The brain is efficient, and its units are rich](#the-brain-is-efficient-and-its-units-are-rich)
- [A model is not a brain](#a-model-is-not-a-brain)
- [The providers’ business may not last](#the-providers-business-may-not-last)

## Every exponential bends

Growth that looks exponential is usually the early part of an S-curve, but the shape says nothing about when it bends.
Pretraining loss falls as a power law, so each doubling of compute buys less than the one before, and human text is running out.
Progress has continued because new curves were stacked on top: reinforcement learning on checkable problems, longer reasoning at inference, tools and agents.
Each of these also shows diminishing returns: ten times more inference compute buys a roughly fixed gain.
Whether the stack as a whole saturates is open.
The strongest counter-evidence is that the length of tasks agents complete has recently doubled faster, not slower.

**Example.** The number of transistors on a chip doubled about every two years for nearly half a century, but in 2020 economists estimated that it took more than 18 times as many researchers to keep it doubling as in the early 1970s ([Bloom et al., 2020](https://doi.org/10.1257/aer.20180338)).
That curve had not yet bent; what it shows is the premise, that each doubling cost more than the last.

Farming shows the same premise.
US yields of corn, soybeans, cotton and wheat have grown at about 1.5% a year since 1960, roughly steadily, while the effective number of researchers working to improve seed yields rose more than 23-fold for corn and soybeans between 1969 and 2009, counting only research on seed efficiency ([Bloom et al., 2020](https://doi.org/10.1257/aer.20180338)).

**Tests: what would show capability continuing**

- **22.1a** · met · checked 2026-12 — The METR 50% time horizon of the best public model grows by at least a factor of two in at least one of any two successive 12-month periods, on a fixed task suite. *Evidence:* Met, so capability continues: the 50% time horizon is doubling every 3.6 months (95% CI 2.1–4.9), and every 1.65 months on verifiable tasks ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)), after doubling about every seven months from 2019 to 2025 ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)); both are far faster than the twofold-a-year rate the test requires.
- **22.1b** · untested · checked 2026-12 — On a held-out benchmark refreshed each year, the gain per tenfold increase in training plus inference compute does not halve over two successive model generations.
- **22.1c** · untested · checked 2026-12 — The time horizon passes 1,000 hours on verifiable tasks by 2029 with doubling times under six months.

**Research so far.** Pretraining loss falls as a power law of compute, so each doubling buys less in absolute terms ([Kaplan et al., 2020](https://arxiv.org/abs/2001.08361); [Hoffmann et al., 2022](https://arxiv.org/abs/2203.15556)).
Public human text will be fully used between 2026 and 2032 ([Villalobos et al., 2022](https://arxiv.org/abs/2211.04325)).
Yet the measured trend has not bent; it has steepened.
The 50% time horizon doubled about every seven months from 2019 to 2025 ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).
In late 2026, frontier models reach about 40 hours on METR’s pooled suite (95% interval 13 to 2,645 hours), with a doubling time of 3.6 months (95% CI 2.1–4.9) ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
On the verifiable tasks of the new suite alone, the doubling time is 1.65 months (95% CI 0.79 to 3.99).
The longest task in the suites is 200 hours, which naive extrapolation reaches in July 2027, so a horizon of 1,000 hours could not be measured on them ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
Measured against time rather than compute, three of four capability indices are best fitted by a separate, roughly two to three times faster trend for reasoning models; the fourth, WeirdML, shows no acceleration, and the three that do are in programming and mathematics, where answers are easy to check ([Denain and Barry, 2026](https://epoch.ai/publications/have-ai-capabilities-accelerated)).
METR notes, though, that agents have worse judgement than experts on tasks without clear feedback, and that easy-to-run evaluations may overstate real-world capability ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)).
Horizons at 80% reliability are four to six times shorter than at 50% ([Kwa et al., 2025](https://arxiv.org/abs/2503.14499)).

How far from settling: the first test is met, and the third, untested until 2029, holds so far on its doubling leg, so the trend currently runs against the bet.
The strongest counter-evidence is the shortened doubling time.
The strongest support is METR’s own caveat on tasks without feedback.

<details><summary>References (7)</summary>

- Nicholas Bloom et al. Are Ideas Getting Harder to Find? American Economic Review, 2020. doi:10.1257/aer.20180338. https://doi.org/10.1257/aer.20180338
- Kinniment et al. AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Q4 2026 capability update). https://metr.org/blog/2026-11-20-q4-2026-capability-update/, 2026. https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- Thomas Kwa et al. Measuring AI Ability to Complete Long Software Tasks. arXiv:2503.14499, 2025. URL https://arxiv.org/abs/2503.14499. https://arxiv.org/abs/2503.14499
- Jared Kaplan et al. Scaling Laws for Neural Language Models. arXiv:2001.08361, 2020. URL https://arxiv.org/abs/2001.08361. https://arxiv.org/abs/2001.08361
- Jordan Hoffmann et al. Training Compute-Optimal Large Language Models. arXiv:2203.15556, 2022. URL https://arxiv.org/abs/2203.15556. https://arxiv.org/abs/2203.15556
- Pablo Villalobos et al. Will we run out of data? Limits of LLM scaling based on human-generated data. arXiv:2211.04325, 2022. URL https://arxiv.org/abs/2211.04325. https://arxiv.org/abs/2211.04325
- Denain and Barry. Have AI Capabilities Accelerated? https://epoch.ai/publications/have-ai-capabilities-accelerated, 2026. URL https://epoch.ai/publications/have-ai-capabilities-accelerated. https://epoch.ai/publications/have-ai-capabilities-accelerated

</details>

## New ways of framing a problem come from people

People sometimes make new frames of thought, as when relativity recast space and time: new concepts that later prove fruitful far from where they were made.
Models recombine known methods, sometimes across distant fields, and have begun to settle hard open problems this way.
Breadth may look like depth until a case arrives that resembles nothing in the data.
Human discovery is also mostly recombination, so the difference, if there is one, lies in new concepts rather than new proofs.
Whether human abstraction runs deeper than what emerges in models cannot yet be measured.
If it does, models will extend existing fields faster than they found new ones.

**Example.** In 2021 mathematicians working with DeepMind trained a model that found a link between the geometry of knots and an algebraic invariant, their signature, and pointed to the three quantities that mattered.
The mathematicians then defined a new quantity, the “natural slope”, conjectured a relation that turned out to be false, repaired it and proved a theorem.
By the authors’ design the machine guided “the highly tuned intuition of expert mathematicians”, so the case shows people supplying the concept, not that a machine could not ([Davies et al., 2021](https://doi.org/10.1038/s41586-021-04086-x)).

On 20 May 2026 an internal OpenAI model disproved Erdős’s unit-distance conjecture of 1946, that *n* points in the plane have at most *n^1+o(1)* pairs at distance one.
It was a general reasoning model, not one built for mathematics or aimed at this problem; its makers had tried it on a collection of Erdős problems ([OpenAI, 2026b](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)).
The proof used tools from algebraic number theory, infinite class field towers and Golod–Shafarevich theory, that were well known to number theorists but had not been made to work on this geometric problem before.
Nine mathematicians checked and simplified it, and one of them, Thomas Bloom, notes that it “does not introduce any powerful new geometric tools” ([OpenAI, 2026b](https://openai.com/index/model-disproves-discrete-geometry-conjecture/); [Alon et al., 2026](https://arxiv.org/abs/2605.20695); [Kakaes, 2026](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/)).
Ideas crossed fields; the problem, and the choice to try it, came from people.

**Tests: what would show capability continuing**

- **22.2a** · untested · checked 2026-12 — An AI system, without a human choosing the direction, proposes a framework that expert panels judge new (not traceable to prior work in a dependency analysis like Askianakis’s) and that is adopted in at least ten independent papers within two years.
- **22.2b** · untested · checked 2026-12 — Dependency analyses of the five most-cited AI-originated results of 2025–2027 find that 80% or fewer of their steps reuse a complete earlier argument.
- **22.2c** · untested · checked 2026-12 — Depth, operationalised: on problems whose solutions require concepts absent from pre-cut-off literature (dated, held-out), AI success reaches at least 10% where human experts reach more than 30%.

**Research so far.** AI now proves major theorems inside existing frames.
The clearest case is the machine-certified Lean proof of the Riemann hypothesis, found by Levent Alpöge with Claude in November 2026 ([Alpöge, 2026](https://alpo.ge/remark.pdf); [Lean FRO and Mathlib Initiative, 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)).
A dependency analysis of 58 steps, chosen afterwards, found that each uses at least one technique documented earlier, that in 48 an earlier argument performs the complete inference for a comparable purpose, and that in seven of the other ten earlier techniques combine to give the local conclusion; most of the 807,003 formal declarations were not classified ([Askianakis, 2026](https://arxiv.org/abs/2612.00887)).
The analysis also shows where judgement still mattered: finding one auxiliary object that serves two arguments at once.
An end-to-end reconstruction from earlier work remains conditional on one shared estimate, which the earlier sources do not supply at full strength ([Askianakis, 2026](https://arxiv.org/abs/2612.00887)).

Careers also shape which problems get attacked.
Research careers reward a high output of publications over slow, careful work ([Smaldino and McElreath, 2016](https://doi.org/10.1098/rsos.160384)), while funding that tolerates early failure led scientists to explore new topics and to produce more top-cited papers ([Azoulay et al., 2011](https://doi.org/10.1111/j.1756-2171.2011.00140.x)).
An AI has no career.
It can be run on one hard target for as long as someone pays, or on a whole collection of open problems.
The 2026 Lean proof of the Riemann hypothesis was a hybrid: a mathematician who had planned since student days to attack that one problem chose it and set the strategy, and Claude supplied much of the technique over about six weeks ([Alpöge, 2026](https://alpo.ge/remark.pdf)).
The unit-distance disproof of the example came from the other route, a general model tried on a set of problems ([OpenAI, 2026b](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)).
The incentive explanation is partial: some mathematicians did give their working lives to such problems, and mathematics divides unevenly among many hands ([Gowers and Nielsen, 2009](https://doi.org/10.1038/461879a)).
Even there, people chose the problems, people must judge that the formal statement is the right one, and people must come to understand the proof.

Elsewhere, AlphaEvolve matched the best known constructions on about 75% of more than 50 open problems and improved on about 20%.
It also found a way to multiply two 4*×*4 complex-valued matrices with 48 scalar multiplications, the first improvement on Strassen’s 1969 method in this setting in 56 years ([Novikov et al., 2025](https://arxiv.org/abs/2506.13131)).
On 700 Erdős problems marked open, a Gemini agent whose answers were then checked by human mathematicians addressed 13.
Four had apparently new solutions, two of them for only part of a problem; in nine the answer was already in the literature, found there by the agent in five and rediscovered independently in four.
The authors suggest these problems stayed open because they were obscure, not because they were hard ([Feng et al., 2026a](https://arxiv.org/abs/2601.22401)).
The nine mathematicians who checked the unit-distance disproof of the example write that it “relies crucially on ideas that may, at least in retrospect, be attributed to” three earlier lines of work ([Alon et al., 2026](https://arxiv.org/abs/2605.20695)).
DeepMind’s own authors judge that their system’s successes “seem to arise from clever technical manipulations or vast knowledge retrieval, rather than what mathematicians would consider to be genuine creativity” ([Feng et al., 2026b](https://arxiv.org/abs/2602.10177)).

The largest claim came on 4 December 2026, when OpenAI posted six manuscripts, produced, it says, by an unnamed internal model, that claim to disprove the smooth four-dimensional Poincaré conjecture by two routes, one through Khovanov homology and one through nonabelian monopoles.
The Khovanov route works in the skein lasagna modules of Morrison, Walker and Wedrich and identifies a tensor category in annular Khovanov theory with graded representations of the arc group of *PGL\_2* ([OpenAI, 2026a](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026)).
A Lean proof checks that an exotic four-sphere exists, by a monopole argument that differs from the papers; the claims of infinitely many such spheres are not formalised ([OpenAI, 2026a](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026)).
On 7 December no outside mathematician had checked the manuscripts in full; Manolescu, on whose work the proof partly builds, was reported as saying it brings new ideas ([The Next Web, 2026](https://thenextweb.com/news/openai-smooth-4d-poincare-conjecture-disproof)).
If it holds, it settles a central open problem of four-dimensional topology.
No dependency analysis of it exists; whether its tools amount to a new frame is for topologists to judge, and adoption cannot yet be counted.

On dated, held-out research problems, AI now does well where problems resemble the literature.
Aletheia solved 6 of the 10 First Proof problems, one at publication grade ([Feng et al., 2026b](https://arxiv.org/abs/2602.10177)).
In the second batch, seven of ten problems drew at least one passing solution from four AI systems in 24 hours without human input, and the systems did best when a problem was structurally similar to known results ([Simons Institute, 2026](https://simons.berkeley.edu/news/ai-systems-solve-many-not-all-research-level-math-problems-rigorous-new-benchmark)).
AI alone, with the core ideas its own, has solved 8 of 49 FrontierMath open problems ([Epoch AI, 2026](https://epoch.ai/frontiermath/open-problems)).
None of these isolates problems that need new concepts, and none reports human experts on the same problems.

How far from settling: the RH proof and the claimed Poincaré disproof are the hardest test cases so far.
The analysis of the first supports “recombination at scale”, not a new frame; the second had not been checked by December.
The strongest counter is the sheer reach of recombination: the machine-checked proof settled a problem open for 167 years.
If recombination at this scale suffices for the hardest open problems, the distinction may matter less economically than the bet assumes.

<details><summary>References (17)</summary>

- Alex Davies et al. Advancing mathematics by guiding human intuition with AI. Nature, 2021. doi:10.1038/s41586-021-04086-x. https://doi.org/10.1038/s41586-021-04086-x
- OpenAI. An OpenAI model has disproved a central conjecture in discrete geometry. https://openai.com/index/model-disproves-discrete-geometry-conjecture/, 2026b. https://openai.com/index/model-disproves-discrete-geometry-conjecture/
- Noga Alon et al. Remarks on the disproof of the unit distance conjecture. arXiv:2605.20695, 2026. URL https://arxiv.org/abs/2605.20695. https://arxiv.org/abs/2605.20695
- Kakaes. Why the Legendary Erdős Problems Are Falling to AI. https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/, 2026. https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/
- Levent Alpöge. Remark on a proof of the Riemann Hypothesis with Claude. Author's web page, 20 November 2026 (four-page note, untitled), 2026. URL https://alpo.ge/remark.pdf. https://alpo.ge/remark.pdf
- Lean FRO and Mathlib Initiative. Lean verification of the Riemann Hypothesis. Lean community blog, 21 November 2026, 2026. URL https://leanprover-community.github.io/blog/posts/riemann-hypothesis/. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Leonidas Askianakis. Recombining earlier mathematics in an AI-assisted proof: The Alpöge-Claude Lean proof of the Riemann hypothesis. arXiv:2612.00887, 2026. URL https://arxiv.org/abs/2612.00887. https://arxiv.org/abs/2612.00887
- Paul E. Smaldino and Richard L. McElreath. The natural selection of bad science. Royal Society Open Science, 2016. doi:10.1098/rsos.160384. https://doi.org/10.1098/rsos.160384
- Pierre Azoulay, Joshua Graff Zivin, and Gustavo Manso. Incentives and creativity: evidence from the academic life sciences. The RAND Journal of Economics, 2011. doi:10.1111/j.1756-2171.2011.00140.x. https://doi.org/10.1111/j.1756-2171.2011.00140.x
- W. T. Gowers and Michael A. Nielsen. Massively collaborative mathematics. Nature, 2009. doi:10.1038/461879a. https://doi.org/10.1038/461879a
- Alexander Novikov et al. AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv:2506.13131, 2025. URL https://arxiv.org/abs/2506.13131. https://arxiv.org/abs/2506.13131
- Tony Feng et al. Semi-Autonomous Mathematics Discovery with Gemini: A Case Study on the Erdős Problems. arXiv:2601.22401, 2026a. URL https://arxiv.org/abs/2601.22401. https://arxiv.org/abs/2601.22401
- Tony Feng et al. Towards Autonomous Mathematics Research. arXiv:2602.10177, 2026b. URL https://arxiv.org/abs/2602.10177. https://arxiv.org/abs/2602.10177
- OpenAI. Exotic four-spheres detected by Khovanov homology (and five companion manuscripts with Lean formalisation). https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026, 2026a. URL https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026. https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026
- The Next Web. OpenAI says its AI disproved the smooth 4D Poincare conjecture. https://thenextweb.com/news/openai-smooth-4d-poincare-conjecture-disproof, 2026. URL https://thenextweb.com/news/openai-smooth-4d-poincare-conjecture-disproof. https://thenextweb.com/news/openai-smooth-4d-poincare-conjecture-disproof
- Simons Institute. AI Systems Solve Many, But Not All, Research-Level Math Problems in Rigorous New Benchmark. https://simons.berkeley.edu/news/ai-systems-solve-many-not-all-research-level-math-problems-rigorous-new-benchmark, 2026. URL https://simons.berkeley.edu/news/ai-systems-solve-many-not-all-research-level-math-problems-rigorous-new-benchmark. https://simons.berkeley.edu/news/ai-systems-solve-many-not-all-research-level-math-problems-rigorous-new-benchmark
- Epoch AI. FrontierMath: Open Problems. https://epoch.ai/frontiermath/open-problems, 2026. URL https://epoch.ai/frontiermath/open-problems. https://epoch.ai/frontiermath/open-problems

</details>

## AI still needs far more examples than people do

A child learns a new concept from a few examples, helped by evolved priors and years of rich experience.
Models learn in context from a few examples when the concept is close to what they saw in training.
On interactive puzzles built to be far from it, which people solve fully, they scored below one per cent in early 2026, and by the end of the year the best systems solved most of them, some at modest cost.
Whether this transfers to a firm’s own niche, where each example takes weeks to arrive, is open.
If it does, this bet fails.

**Example.** On the Atari game Frostbite, DeepMind’s 2015 DQN system trained on about 924 hours of play, almost 500 times what a professional human tester had, and still reached less than 10% of the tester’s score.
In informal trials, two of the authors, after watching two minutes of expert play on video, matched or beat the tester within 15 to 20 minutes of practice ([Lake et al., 2016](https://doi.org/10.1017/s0140525x16001837)).
Later versions of the system beat the tester, but only after much more play.

Language shows the same gap. By the age of five a child has heard at most about 60 million words, and a child in a home with little talk perhaps 6 million; GPT-3 was trained on 500 billion tokens.
Yet even a child who hears little can learn the rules of a new board game at school, while language models trained on similar amounts of data give at best incoherent autocomplete, with no learning in context ([Frank, 2023](https://doi.org/10.1016/j.tics.2023.08.007)).
Part of the gap may lie in the child’s rich sensory and social input not in language alone.

**Tests: what would show capability continuing**

- **22.3a** · not met · checked 2026-12 — On a fresh, private few-shot benchmark released after the model’s cut-off (ARC-AGI-3-like), a system reaches the human panel’s score at a cost per task below \$1 and without per-task search of more than ten minutes. *Evidence:* On ARC-AGI-3, launched with humans at 100% and frontier systems below 1% ([ARC Prize Foundation, 2026b](https://arxiv.org/abs/2603.24621)), the panel’s 100% is reached only with providers’ memory features at about \$13,000 per evaluation, far above \$1 a task; under the compute limit the best entry scores 72.6% ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)). ARC-AGI-2’s compute-limited winner reached 91.25%, below the panel ([ARC Prize Foundation, 2026c](https://arcprize.org/results)), up from 24% at \$0.20 per task in 2025 ([Chollet et al., 2026](https://arxiv.org/abs/2601.10904)).
- **22.3b** · untested · checked 2026-12 — A deployed model learns a firm-specific concept from fewer than ten examples during use and retains it a month later without retraining or retrieval.
- **22.3c** · met · checked 2026-12 — On each new benchmark generation, frontier scores at the competition’s cost cap reach 50% of the human panel within two years of release. *Evidence:* Met, so capability continues: ARC-AGI-3 launched in March 2026 with frontier systems below 1% ([ARC Prize Foundation, 2026b](https://arxiv.org/abs/2603.24621)); within nine months a compute-limited entry scored 72.6%, above half the human panel’s 100% ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)), and on ARC-AGI-2 four compute-limited teams passed 85%, the winner 91.25% ([ARC Prize Foundation, 2026c](https://arcprize.org/results)).

**Research so far.** ARC-AGI-1 resisted from 2019 to 2024; its successors were approached within one to two years, at first only at high cost per task.
In the 2025 Kaggle competition, the best ARC-AGI-2 entry under the compute limit scored 24% at \$0.20 per task, while every task was solved by at least two non-expert testers ([Chollet et al., 2026](https://arxiv.org/abs/2601.10904)).
A refinement harness lifted Gemini 3 Pro from 31% at \$0.81 per task to 54% at \$31 per task ([Chollet et al., 2026](https://arxiv.org/abs/2601.10904)).
A year later, in the 2026 competition, run offline under Kaggle’s compute limit, four teams passed 85% on the private ARC-AGI-2 set and the first Grand Prize was awarded ([ARC Prize Foundation, 2026c](https://arcprize.org/results)); the winner scored 91.25% at an estimated \$0.28 per task, with its solution open ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)).
The organisers conclude that tasks are reliably automatable when the pretraining data cover the domain and the task gives a verifiable feedback signal ([Chollet et al., 2026](https://arxiv.org/abs/2601.10904)).
ARC-AGI-3, an interactive benchmark scored by action efficiency against human baselines, launched with humans solving 100% of environments and frontier systems below 1% in March 2026 ([ARC Prize Foundation, 2026b](https://arxiv.org/abs/2603.24621)).
By December 2026, the leaderboard lists frontier systems at 93.8–95.8% on ARC-AGI-2 and 62.7–83.0% on ARC-AGI-3 at \$0.25 to \$1.12 per task on ARC-AGI-2 (the human panel scores 100% at \$17 per task), and at a total evaluation cost of \$7,200 to \$29,500 on ARC-AGI-3.
With the providers’ own memory features, two systems score 100% on ARC-AGI-3, the human panel’s score, at a total evaluation cost of about \$13,000, and under the competition’s compute limit the best entry scores 72.6% at \$0.22 per game; on ARC-AGI-1 the best system scores 98.5% at \$0.06 to \$1.02 per task, against 98.0% for the human panel ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)).
Continual learning remains unsolved in a narrower sense: standard deep networks lose plasticity under continual training ([Dohare et al., 2024](https://doi.org/10.1038/s41586-024-07711-7)).

How far from settling: on static puzzles, scores now match people (ARC-AGI-1) or come within about five points of them (ARC-AGI-2) at well under the human panel’s cost per task; on the interactive successor, systems reach the human panel’s score with the providers’ memory features, but at about \$13,000 per evaluation, and the best compute-limited entry scores 72.6%.
On learning in use, nothing is deployed.
The strongest counter-evidence is the ARC-AGI-3 jump from below 1% to the human panel’s score within nine months.
This is the bet most weakened in 2026.

<details><summary>References (7)</summary>

- Brenden M. Lake et al. Building machines that learn and think like people. Behavioral and Brain Sciences, 2016. doi:10.1017/s0140525x16001837. https://doi.org/10.1017/s0140525x16001837
- Michael C. Frank. Bridging the data gap between children and large language models. Trends in Cognitive Sciences, 2023. doi:10.1016/j.tics.2023.08.007. https://doi.org/10.1016/j.tics.2023.08.007
- ARC Prize Foundation. ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence. arXiv:2603.24621, 2026b. URL https://arxiv.org/abs/2603.24621. https://arxiv.org/abs/2603.24621
- ARC Prize Foundation. ARC Prize - Leaderboard. https://arcprize.org/leaderboard, 2026. https://arcprize.org/leaderboard
- ARC Prize Foundation. ARC Prize results: model performance across ARC-AGI benchmarks (accessed 19 December 2026). https://arcprize.org/results, 2026c. https://arcprize.org/results
- François Chollet et al. ARC Prize 2025: Technical Report. arXiv:2601.10904, 2026. URL https://arxiv.org/abs/2601.10904. https://arxiv.org/abs/2601.10904
- Shibhansh Dohare et al. Loss of plasticity in deep continual learning. Nature, 2024. doi:10.1038/s41586-024-07711-7. https://doi.org/10.1038/s41586-024-07711-7

</details>

## The brain is efficient, and its units are rich

The brain runs on about 20 watts, with about 86 billion neurons and on the order of *10^14* synapses; a single neuron behaves like a small deep network, not a single unit.
Frontier models are estimated at one to a few trillion parameters, so by this rough count the brain leads some twenty- to sixtyfold, at a small fraction of the energy.
The brain is also recurrent and keeps changing as it works.
The comparison is loose: it says that matching the brain by scale alone is not yet in sight, not that it is impossible.
Nor is energy per attempt what limits progress: the Riemann hypothesis resisted generations of mathematicians, whatever the machine proof cost.

**Example.** Training GPT-3, a model with 175 billion parameters presented in 2020, used an estimated 1,287 MWh of electricity ([Patterson et al., 2021](https://arxiv.org/abs/2104.10350)).
At the brain’s 20 W, that is enough to run one brain for more than 7,000 years; the comparison sets one training run against one brain, not one capability against another.

A single neuron is a network in itself.
To reproduce the input–output behaviour of a detailed model of one cortical pyramidal neuron at millisecond resolution, a temporally convolutional network of seven layers, with 128 channels each, was needed, where a simple integrate-and-fire neuron was captured by one hidden unit; with the NMDA receptors of its dendrites removed, one hidden layer was enough ([Beniaguev et al., 2021](https://doi.org/10.1016/j.neuron.2021.07.002)).

**Tests: what would show capability continuing**

- **22.4a** · partly met · checked 2026-12 — A model at or below 10*^14* parameters (the synapse count) wins or ties against expert deliverables on at least half of GDPval tasks, using no more than ten times the energy of a brain (about 20 W) over the time the expert needed for the task. *Evidence:* Two of three legs hold: GPT-5.2 Pro beat or tied experts on 74.1% of GDPval comparisons, on the lab’s own grading ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)), at an estimated 639 billion parameters, far below 10*^14* ([Li, 2026](https://arxiv.org/abs/2604.24827)); the energy budget of about 1.35 kWh per task is unmeasured ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)), since the 0.24 Wh of a median Gemini text prompt says nothing of a long tool-using run ([Elsworth et al., 2025](https://arxiv.org/abs/2508.15734)).
- **22.4b** · met · checked 2026-12 — Frontier gains continue without parameter counts and energy both rising by an order of magnitude per generation. *Evidence:* Met, so capability continues: after GPT-4, estimated at 1.8 trillion parameters, frontier models shrank to a few hundred billion ([Erdil, 2024](https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller)) and the GPT-5 series is estimated at about 0.6–5 trillion ([Li, 2026](https://arxiv.org/abs/2604.24827)), while GDPval wins or ties rose from 38.8% to 70.9% ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)). Energy is unmeasured.

**Research so far.** The human brain has about 86 billion neurons ([Herculano-Houzel, 2009](https://doi.org/10.3389/neuro.09.031.2009)).
A single neuron is far more than one weighted sum, as the example shows ([Beniaguev et al., 2021](https://doi.org/10.1016/j.neuron.2021.07.002)).
Frontier parameter counts are not disclosed.
A knowledge-capacity probe calibrated on 93 open models estimates GPT-5.5 at about 4.7 trillion and Claude Opus 4.6 at about 1.6 trillion effective parameters, with 90% intervals of roughly a factor of three ([Li, 2026](https://arxiv.org/abs/2604.24827)).
Against 10*^14* synapses, the brain’s lead in this rough count is about 20- to 60-fold, and 7- to 200-fold across the intervals.
On energy, an estimate of the compute for brain-like competence that Shiller reports from earlier work is 10*^15* FLOP/s (floating-point operations per second) ([Shiller, 2025](https://arxiv.org/abs/2601.11561)), and an H100 is listed at 2*×*10*^15* FLOP/s at 16-bit precision (FP16) at 700 W ([Shiller, 2025](https://arxiv.org/abs/2601.11561)), about half that without sparsity.
At peak, matching that estimate takes about 700 W of accelerator power, against the brain’s 20 W ([Attwell and Laughlin, 2001](https://doi.org/10.1097/00004647-200110000-00001)).
That is a lead of roughly 35-fold, more at realistic utilisation.
Both comparisons are loose by an order of magnitude.

On the tasks themselves the gap has closed fast.
On GDPval, OpenAI reports that GPT-5.2 Thinking beat or tied experts in 70.9% of comparisons and GPT-5.2 Pro in 74.1%, as judged by experts, against 38.8% for GPT-5 ([OpenAI, 2025](https://openai.com/index/introducing-gpt-5-2/)), and the knowledge probe puts GPT-5.2 Pro at about 639 billion parameters (90% interval 200 billion to 2 trillion) ([Li, 2026](https://arxiv.org/abs/2604.24827)).
The test’s energy budget is about 1.35 kWh per task: 200 W over the 404 minutes an expert needed on average ([Patwardhan et al., 2025](https://arxiv.org/abs/2510.04374)).
A median Gemini text prompt uses 0.24 Wh ([Elsworth et al., 2025](https://arxiv.org/abs/2508.15734)), but nobody has measured the energy of a long, tool-using GDPval run.
Parameter counts have not risen tenfold per generation: after GPT-4, estimated at 1.8 trillion, frontier models shrank to a few hundred billion ([Erdil, 2024](https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller)), and the probe puts the GPT-5 series between about 0.6 and 5 trillion ([Li, 2026](https://arxiv.org/abs/2604.24827)), while capability rose steeply.

How far from settling: the first test is met on two of its three legs, on the lab’s own grading and a rough parameter estimate; its energy leg is unmeasured.
The second is met on parameters; its energy part is unmeasured.
The strongest counter is that hardware efficiency improves each generation, and that inference-time compute can trade for size.

<details><summary>References (10)</summary>

- David Patterson et al. Carbon Emissions and Large Neural Network Training. arXiv:2104.10350, 2021. URL https://arxiv.org/abs/2104.10350. https://arxiv.org/abs/2104.10350
- David Beniaguev, Idan Segev, and Michael London. Single cortical neurons as deep artificial neural networks. Neuron, 2021. doi:10.1016/j.neuron.2021.07.002. https://doi.org/10.1016/j.neuron.2021.07.002
- OpenAI. Introducing GPT-5.2. https://openai.com/index/introducing-gpt-5-2/, 2025. URL https://openai.com/index/introducing-gpt-5-2/. https://openai.com/index/introducing-gpt-5-2/
- Bojie Li. Incompressible Knowledge Probes: Estimating Black-Box LLM Parameter Counts via Factual Capacity. arXiv:2604.24827, 2026. URL https://arxiv.org/abs/2604.24827. https://arxiv.org/abs/2604.24827
- Tejal Patwardhan et al. GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks. arXiv:2510.04374, 2025. URL https://arxiv.org/abs/2510.04374. https://arxiv.org/abs/2510.04374
- Cooper Elsworth et al. Measuring the environmental impact of delivering AI at Google Scale. arXiv:2508.15734, 2025. URL https://arxiv.org/abs/2508.15734. https://arxiv.org/abs/2508.15734
- Erdil. Frontier language models have become much smaller. https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller, 2024. URL https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller. https://epoch.ai/gradient-updates/frontier-language-models-have-become-much-smaller
- Suzana Herculano-Houzel. The human brain in numbers: a linearly scaled-up primate brain. Frontiers in Human Neuroscience, 2009. doi:10.3389/neuro.09.031.2009. https://doi.org/10.3389/neuro.09.031.2009
- Derek Shiller. Estimating the Scale of Digital Minds. arXiv:2601.11561, 2025. URL https://arxiv.org/abs/2601.11561. https://arxiv.org/abs/2601.11561
- David Attwell and Simon Barry Laughlin. An Energy Budget for Signaling in the Grey Matter of the Brain. Journal of Cerebral Blood Flow & Metabolism, 2001. doi:10.1097/00004647-200110000-00001. https://doi.org/10.1097/00004647-200110000-00001

</details>

## A model is not a brain

The takeover scenarios assume that whatever a person’s brain does at work, a model can be made to do with enough compute.
That is an assumption that the two can do the same things, and nothing guarantees it.
They are built differently.
A model learns once, mostly from text, and is then fixed; a brain keeps changing as it works.
A child learns language from thousands of times less input than a model needs.
Much of what animals do is innate, built by evolution into a brain that then learns fast.
A brain learns in a body, driven by needs.
And whether the brain’s physics does more than its wiring is still open.
A different mechanism does not by itself mean a missing capability: aircraft fly without flapping, and chess engines win without playing like people.
But it removes any presumption that every capability carries over.
Each has to be shown, and so far they arrive unevenly: models beat experts at some tasks and fail at neighbouring ones that people find easy.
Where the work needs a capability that has not carried over, a person stays in the work for it.

**Example.** In a preregistered experiment with 758 consultants of the Boston Consulting Group, run in 2023 with GPT-4, consultants with the model completed 12.2% more tasks, 25.1% more quickly, on a set of creative product tasks, and their work was rated markedly better.
On a business problem of similar appearance that lay outside what the model could do, consultants without it were correct about 84.5% of the time, and those with it 60% and 70.6% of the time, depending on the condition ([Dell'Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.21838)).
The task that the model failed did not look harder to the people doing it; nothing on the surface showed where the frontier ran.

**Tests: what would show capability continuing**

- **22.5a** · partly met · checked 2026-12 — A model’s internal activity predicts brain responses at the noise ceiling both for language comprehension and for at least one function outside the language network, such as reasoning, social inference or planning. *Evidence:* Met for language comprehension: the best transformer models predict nearly 100% of the explainable variance in brain responses to sentences ([Schrimpf et al., 2021](https://doi.org/10.1073/pnas.2105646118)). Not measured beyond it in the works read; on the same kind of data, brain similarity rises with word prediction and then falls for the best models ([Caucheteux and King, 2022](https://doi.org/10.1038/s42003-022-03036-1)), and in the brain, language and thought run on separate networks ([Mahowald et al., 2024](https://doi.org/10.1016/j.tics.2024.01.011)).
- **22.5b** · untested · checked 2026-12 — On a battery built to cover the functions that benchmarks rarely measure (cognitive flexibility, metacognition, lifelong learning, theory of mind, emotional intelligence), a frontier model reaches the median adult on every function.
- **22.5c** · untested · checked 2026-12 — A preregistered, multi-site replication of the xenon nuclear-spin experiment, with mass-matched comparisons and blinded gas coding, finds no difference in potency between isotopes with and without nuclear spin.
- **22.5d** · untested · checked 2026-12 — Experiments rule out objective reduction of the kind that orchestrated objective reduction (Orch OR) needs in the brain.

**Research so far.** The differences are well documented.
Language models get about four to five orders of magnitude more language than children, and at least three more than the most literate adults ([Frank, 2023](https://doi.org/10.1016/j.tics.2023.08.007)).
The genome holds no more than about a gigabyte, far too little to specify the brain’s roughly *10^14* connections, so evolution must pass on compressed wiring rules, and with them much innate behaviour: a colt walks within hours of birth ([Zador, 2019](https://doi.org/10.1038/s41467-019-11786-6)).
Networks trained on one task after another forget the earlier ones ([Kirkpatrick et al., 2017](https://doi.org/10.1073/pnas.1611835114)), and with continued training standard deep learning loses the ability to learn at all, until it does no better than a shallow network; reinitialising a small share of rarely used units restores it, on image and control tasks ([Dohare et al., 2024](https://doi.org/10.1038/s41586-024-07711-7)).
Language skill and thought come apart: people who have lost language can still play chess, do arithmetic and reason about cause and effect, and models are near human level on the form of language and patchy on its use in the world ([Mahowald et al., 2024](https://doi.org/10.1016/j.tics.2024.01.011)).
One account of the uneven profile is that the brain functions hardest to infer from behaviour, such as metacognition, cognitive flexibility, lifelong learning and emotional intelligence, leave little trace in training data and benchmarks, so progress gathers where data and metrics are rich ([Mineault et al., 2026](https://arxiv.org/abs/2603.03414)).
A formal model shows how scaling can raise average quality without removing the unevenness, so that users meet a model’s weaknesses more often than averages suggest ([Gans, 2026](https://arxiv.org/abs/2601.07573)).

The strongest counter is convergence.
The best language models predict nearly all of the explainable variance in the brain’s responses to sentences, and how well a model fits the brain tracks how well it predicts the next word ([Schrimpf et al., 2021](https://doi.org/10.1073/pnas.2105646118)).
The match is partial: it is measured for reading and listening, not for reasoning, and on one large data set the best models fit the brain less well than slightly weaker ones ([Caucheteux and King, 2022](https://doi.org/10.1038/s42003-022-03036-1)).
A second counter is speed.
On an interactive benchmark of new games, built so that people can solve every one, frontier models scored 0.51% at its release in March 2026 and up to 81.2% by November with the organisers’ standard interface, and 100% with the providers’ own memory features ([Lehmann et al., 2026](https://arxiv.org/abs/2607.28287)).
Capabilities that looked tied to how brains learn have arrived, unevenly but fast.

Whether brains use physics that computers do not is the most speculative layer of the difference.
The question for automation is narrower than it looks: a universal quantum computer can compute nothing that a classical computer cannot, only some things faster ([Deutsch, 1985](https://doi.org/10.1098/rspa.1985.0070)), so a brain that used quantum effects could in principle be matched by a quantum machine.
Only a process that cannot be computed at all would put a capability out of reach in principle.
That is Penrose’s claim: understanding, on the theory of orchestrated objective reduction, needs a non-computable process beyond mere quantum computation, located in the microtubules of neurons ([Hameroff and Penrose, 2013](https://doi.org/10.1016/j.plrev.2013.08.002)).
It is a minority view: a leading critic finds no theoretical or empirical reason to think that physics lets any system, brain or computer, solve uncomputable problems ([Aaronson, 2013](https://arxiv.org/abs/1306.0159)).
The biology is contested on its own terms.
Superpositions in the brain are estimated to decohere in *10^-13* to *10^-20* seconds, against the milliseconds on which neurons work ([Tegmark, 2000](https://doi.org/10.1103/physreve.61.4194)), though the figure is disputed ([Hagan et al., 2002](https://doi.org/10.1103/physreve.65.061901)); the coherence the theory requires is six to nine orders of magnitude longer than any observed in chemistry or biology ([McKemmish et al., 2009](https://doi.org/10.1103/physreve.80.021912)), and the revised theory no longer names a specific quantum system to test ([Reimers et al., 2013](https://doi.org/10.1016/j.plrev.2013.11.003)).
Mainstream accounts of anaesthesia and consciousness need none of it ([Koch and Hepp, 2006](https://doi.org/10.1038/440611a); [Mashour, 2024](https://doi.org/10.1016/j.neuron.2024.03.002)), and a 2026 review finds that no quantum approach to consciousness yet convincingly meets the tests of physical feasibility, philosophical sufficiency and empirical testability ([Ma and Wang, 2026](https://doi.org/10.3389/fpsyg.2026.1730965)).

On the other side are a few measurements that ordinary chemistry does not yet explain.
In 80 mice, xenon isotopes that carry nuclear spin were weaker anaesthetics than those that do not, at identical polarizability: the xenon dose for loss of the righting reflex, alongside 0.5% isoflurane, was 22% and 23% for the spin-carrying isotopes against 15% and 16% for the others ([Li et al., 2018](https://doi.org/10.1097/aln.0000000000002226)).
The isotopes also differ in mass, the result comes from one laboratory and has not been replicated, and a radical-pair model can account for it ([Smith et al., 2021](https://doi.org/10.1038/s41598-021-85673-w)).
Nuclear spins avoid the decoherence objection because they couple weakly to a warm, wet environment, which is the basis of a proposal for long-lived spin coherence in calcium phosphate molecules ([Fisher, 2015](https://doi.org/10.1016/j.aop.2015.08.020)), though later estimates cut it to minutes at most ([Player and Hore, 2018](https://doi.org/10.1098/rsif.2018.0494); [Agarwal et al., 2023](https://doi.org/10.1021/acs.jpclett.2c03945)).
Microtubules show collective optical behaviour as superradiance predicts, and excitation in them travels farther than classical theory allows, less far under anaesthetics ([Babcock et al., 2024](https://doi.org/10.1021/acs.jpcb.3c07936); [Kalra et al., 2023](https://doi.org/10.1021/acscentsci.2c01114)); whether this carries information or affects firing is untested ([Patwa et al., 2024](https://doi.org/10.3389/fphy.2024.1387271)).
A microtubule-stabilising drug delayed anaesthesia in rats ([Khan et al., 2024](https://doi.org/10.1523/eneuro.0291-24.2024)), while a related drug made mice more sensitive ([Li et al., 2025](https://doi.org/10.1186/s12871-025-02956-9)).
An MRI study of 40 people reported heartbeat-linked signals that its authors read as entanglement tied to consciousness ([Kerskens and Pérez, 2022](https://doi.org/10.1088/2399-6528/ac94be)); a critic shows that such signals arise classically and are no witness to entanglement, since nuclear spins at body temperature are far too close to equilibrium to be entangled ([Warren, 2023](https://doi.org/10.1088/2399-6528/acc4a8)).
The case for a quantum substrate is made in full by [Wiest (2025)](https://doi.org/10.1093/nc/niaf011).

How far from settling: the convergence test is met for language and open beyond it; the battery of rarely measured functions does not exist; the physics tests are open, with the xenon replication the one most within reach of existing laboratories.
The strongest counter is the pace of the record: a different mechanism has not stopped models from reaching, one after another, capabilities once thought to need a brain.

<details><summary>References (34)</summary>

- Fabrizio Dell'Acqua et al. Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality. Organization Science, 2026. doi:10.1287/orsc.2025.21838. https://doi.org/10.1287/orsc.2025.21838
- Martin Schrimpf et al. The neural architecture of language: Integrative modeling converges on predictive processing. Proceedings of the National Academy of Sciences, 2021. doi:10.1073/pnas.2105646118. https://doi.org/10.1073/pnas.2105646118
- Charlotte Caucheteux and Jean-Rémi King. Brains and algorithms partially converge in natural language processing. Communications Biology, 2022. doi:10.1038/s42003-022-03036-1. https://doi.org/10.1038/s42003-022-03036-1
- Kyle Mahowald et al. Dissociating language and thought in large language models. Trends in Cognitive Sciences, 2024. doi:10.1016/j.tics.2024.01.011. https://doi.org/10.1016/j.tics.2024.01.011
- Michael C. Frank. Bridging the data gap between children and large language models. Trends in Cognitive Sciences, 2023. doi:10.1016/j.tics.2023.08.007. https://doi.org/10.1016/j.tics.2023.08.007
- Anthony M. Zador. A critique of pure learning and what artificial neural networks can learn from animal brains. Nature Communications, 2019. doi:10.1038/s41467-019-11786-6. https://doi.org/10.1038/s41467-019-11786-6
- James Kirkpatrick et al. Overcoming catastrophic forgetting in neural networks. Proceedings of the National Academy of Sciences, 2017. doi:10.1073/pnas.1611835114. https://doi.org/10.1073/pnas.1611835114
- Shibhansh Dohare et al. Loss of plasticity in deep continual learning. Nature, 2024. doi:10.1038/s41586-024-07711-7. https://doi.org/10.1038/s41586-024-07711-7
- Patrick J. Mineault, Thomas L. Griffiths, and Sean Escola. Cognitive Dark Matter: Measuring What AI Misses. arXiv:2603.03414, 2026. URL https://arxiv.org/abs/2603.03414. https://arxiv.org/abs/2603.03414
- Joshua Gans. A Model of Artificial Jagged Intelligence. arXiv:2601.07573, 2026. URL https://arxiv.org/abs/2601.07573. https://arxiv.org/abs/2601.07573
- Jens Lehmann, Andrei Aioanei, and Sahar Vahdati. Tycho: Active Abstraction with Programmatic World Models for ARC-AGI-3. arXiv:2607.28287, 2026. URL https://arxiv.org/abs/2607.28287. https://arxiv.org/abs/2607.28287
- David Elieser Deutsch. Quantum theory, the Church–Turing principle and the universal quantum computer. Proceedings of the Royal Society of London A Mathematical and Physical Sciences, 1985. doi:10.1098/rspa.1985.0070. https://doi.org/10.1098/rspa.1985.0070
- Stuart R. Hameroff and Roger Penrose. Consciousness in the universe: A review of the 'Orch OR' theory. Physics of Life Reviews, 2013. doi:10.1016/j.plrev.2013.08.002. https://doi.org/10.1016/j.plrev.2013.08.002
- Scott Aaronson. The Ghost in the Quantum Turing Machine. arXiv:1306.0159, 2013. URL https://arxiv.org/abs/1306.0159. https://arxiv.org/abs/1306.0159
- Max Tegmark. Importance of quantum decoherence in brain processes. Physical review. E, Statistical physics, plasmas, fluids, and related interdisciplinary topics, 2000. doi:10.1103/physreve.61.4194. https://doi.org/10.1103/physreve.61.4194
- S. Hagan, Stuart R. Hameroff, and Jack A. Tuszyński. Quantum computation in brain microtubules: Decoherence and biological feasibility. Physical review. E, Statistical physics, plasmas, fluids, and related interdisciplinary topics, 2002. doi:10.1103/physreve.65.061901. https://doi.org/10.1103/physreve.65.061901
- L. K. McKemmish et al. Penrose-Hameroff orchestrated objective-reduction proposal for human consciousness is not biologically feasible. Physical Review E, 2009. doi:10.1103/physreve.80.021912. https://doi.org/10.1103/physreve.80.021912
- Jeffrey R. Reimers et al. The revised Penrose–Hameroff orchestrated objective-reduction proposal for human consciousness is not scientifically justified: Comment on "Consciousness in the universe: a review of the 'Orch OR' theory" by Hameroff and Penrose. Physics of Life Reviews, 2013. doi:10.1016/j.plrev.2013.11.003. https://doi.org/10.1016/j.plrev.2013.11.003
- Christof Koch and Klaus Hepp. Quantum mechanics in the brain. Nature, 2006. doi:10.1038/440611a. https://doi.org/10.1038/440611a
- George A. Mashour. Anesthesia and the neurobiology of consciousness. Neuron, 2024. doi:10.1016/j.neuron.2024.03.002. https://doi.org/10.1016/j.neuron.2024.03.002
- Xun Ma and Aoping Wang. Quantum theories of consciousness: a critical review of feasibility, philosophical sufficiency, and empirical testability. Frontiers in Psychology, 2026. doi:10.3389/fpsyg.2026.1730965. https://doi.org/10.3389/fpsyg.2026.1730965
- Na Li et al. Nuclear Spin Attenuates the Anesthetic Potency of Xenon Isotopes in Mice: Implications for the Mechanisms of Anesthesia and Consciousness. Anesthesiology, 2018. doi:10.1097/aln.0000000000002226. https://doi.org/10.1097/aln.0000000000002226
- Jordan Smith et al. Radical pairs may play a role in xenon-induced general anesthesia. Scientific Reports, 2021. doi:10.1038/s41598-021-85673-w. https://doi.org/10.1038/s41598-021-85673-w
- Matthew P. A. Fisher. Quantum cognition: The possibility of processing with nuclear spins in the brain. Annals of Physics, 2015. doi:10.1016/j.aop.2015.08.020. https://doi.org/10.1016/j.aop.2015.08.020
- Thomas C. Player and Peter J. Hore. Posner qubits: spin dynamics of entangled Ca 9 (PO 4) 6 molecules and their role in neural processing. Journal of The Royal Society Interface, 2018. doi:10.1098/rsif.2018.0494. https://doi.org/10.1098/rsif.2018.0494
- Shivang Agarwal et al. The Biological Qubit: Calcium Phosphate Dimers, Not Trimers. The Journal of Physical Chemistry Letters, 2023. doi:10.1021/acs.jpclett.2c03945. https://doi.org/10.1021/acs.jpclett.2c03945
- Nathan S. Babcock et al. Ultraviolet Superradiance from Mega-Networks of Tryptophan in Biological Architectures. The Journal of Physical Chemistry B, 2024. doi:10.1021/acs.jpcb.3c07936. https://doi.org/10.1021/acs.jpcb.3c07936
- Aarat P. Kalra et al. Electronic Energy Migration in Microtubules. ACS Central Science, 2023. doi:10.1021/acscentsci.2c01114. https://doi.org/10.1021/acscentsci.2c01114
- Hamza Patwa, Nathan S. Babcock, and Philip Kurian. Quantum-enhanced photoprotection in neuroprotein architectures emerges from collective light-matter interactions. Frontiers in Physics, 2024. doi:10.3389/fphy.2024.1387271. https://doi.org/10.3389/fphy.2024.1387271
- Sana Farooq Khan et al. Microtubule-Stabilizer Epothilone B Delays Anesthetic-Induced Unconsciousness in Rats. eNeuro, 2024. doi:10.1523/eneuro.0291-24.2024. https://doi.org/10.1523/eneuro.0291-24.2024
- Na Li et al. Microtubule-modulating drugs alter sensitivity to isoflurane in mice. BMC Anesthesiology, 2025. doi:10.1186/s12871-025-02956-9. https://doi.org/10.1186/s12871-025-02956-9
- Christian Matthias Kerskens and David López Pérez. Experimental indications of non-classical brain functions. Journal of Physics Communications, 2022. doi:10.1088/2399-6528/ac94be. https://doi.org/10.1088/2399-6528/ac94be
- Warren S. Warren. Comment on: `Experimental indications of non-classical brain function' 2022 Journal of Physics Communications 6 105001. Journal of Physics Communications, 2023. doi:10.1088/2399-6528/acc4a8. https://doi.org/10.1088/2399-6528/acc4a8
- Michael C Wiest. A quantum microtubule substrate of consciousness is experimentally supported and solves the binding and epiphenomenalism problems. Neuroscience of Consciousness, 2025. doi:10.1093/nc/niaf011. https://doi.org/10.1093/nc/niaf011

</details>

## The providers’ business may not last

*Source of the limit: market.*

Serving a model to paying customers now earns a high margin over the cost of the chips that run it, but the margin is spent again on the next model, because a model’s revenue falls quickly once newer rivals arrive.
Compute is bought for years, often before it arrives, and must be paid for whether or not it is used, while most revenue is paid by the token or by the month and can stop at short notice.
Much of the money for the build-out comes from the firms that sell the providers chips and cloud capacity, and increasingly from debt.
The business works only if use keeps growing about as fast as the commitments and leads last long enough to earn back each model.
If it does not, investors lose first; the buildings and chips mostly survive, as railway lines survived the mania of the 1840s, and compute may then become cheaper.
But the firms, their models and their terms need not survive, and a firm that relies on one provider then faces a change it cannot control.
The bet does not require that AI replace most work: it requires very large use.
Where revenue is under long contracts and a provider serves models that are good enough, the limit is small.

**Example.** Anthropic’s prospectus, filed when it went public in November 2026, gives the first audited annual accounts of a frontier lab (2023–2025), with unaudited figures for 2026.
In the first nine months of 2026 its revenue was \$33.2 billion and the cost of serving it about \$4.8 billion, but research and development took \$19.2 billion, 58% of revenue, and the operating result was a loss of \$1.3 billion.
It had committed about \$901 billion to compute and infrastructure, against a revenue run rate, by its own measure, of about \$81 billion a year ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).

An outside estimate for OpenAI shows the same race within one model’s life.
The bundle of models around GPT-5 brought in about \$6 billion in its four months as OpenAI’s lead model, from August to December 2025, at a gross margin of about 30%; the gross profit of about \$2 billion fell short of the roughly \$5 billion spent on research in the four months before its launch ([Sevilla et al., 2026](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)).

**Tests: what would show the limit giving way**

- **22.6a** · not met · checked 2026-12 — A frontier provider earns back what it spends to stay at the frontier: it reports an operating profit, after research and training, for four consecutive quarters while it keeps a model among the top three on an independent capability index; or its research and training spending falls below 30% of revenue; or outside estimates find that a frontier model recovers its development cost before it loses the lead. *Evidence:* Anthropic reported an operating profit of \$974 million in the second quarter of 2026 but a loss of \$567 million in the third, which included \$2.0 billion of non-cash charges, and research and development took 58% of its revenue, against 30% ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)); the one outside estimate finds that the OpenAI models around GPT-5 did not recover their research costs while they led ([Sevilla et al., 2026](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)).
- **22.6b** · not met · checked 2026-12 — Compute commitments are matched to revenue: a frontier provider’s contracted revenue backlog covers at least half of its compute commitments falling due in the next three years; or commitments fall below three years of revenue at the main providers; or a quarter in which demand grows more slowly than expected passes without charges for idle capacity, and a quarter of fast growth without buying compute at a premium. *Evidence:* Anthropic’s remaining performance obligations are \$13.8 billion, against \$70.7 billion of compute commitments due within 12 months alone, its \$901 billion of commitments is about eleven years of its \$81 billion run rate, and in a quarter of fast growth it bought \$5.0 billion of short-term compute at a premium ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)); OpenAI plans about \$600 billion of compute through 2030 on annualised revenue of about \$50 billion ([CNBC, 2026](https://www.cnbc.com/2026/02/20/openai-resets-spend-expectations-targets-around-600-billion-by-2030.html); [Gupta, 2026](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)).
- **22.6c** · not met · checked 2026-12 — The main providers fund their compute from operating cash flow, rather than from supplier equity, vendor financing or debt, for two years. *Evidence:* Hyperscaler capital spending was expected to exceed operating cash flow for the first time in 2026 ([Van Nieuwerburgh, 2026](https://www.nber.org/papers/w35865)), and by November had turned it negative at Alphabet, Meta and Amazon ([Bloomberg News, 2026](https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html)). Seven suppliers bought \$26 billion of Anthropic’s shares ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)); 55% of AI firms’ 2021–2025 investment came from other AI firms ([Frost et al., 2026](https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms)); build-out debt exceeded \$680 billion by October 2026 ([Board of Governors of the Federal Reserve System, 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)); AI borrowers owed about \$1.5 trillion by mid-2026 ([Lewrick et al., 2026](https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf)), increasingly off the balance sheet ([Aldasoro et al., 2026](https://www.bis.org/publ/bisbull120.htm)).
- **22.6d** · untested · checked 2026-12 — A fall of 30% or more in AI equity values, measured by the Nasdaq 100 from its peak, passes without a provider failing, withdrawing models or changing its terms materially, and with the providers’ credit spreads stable.
- **22.6e** · untested · checked 2026-12 — End-user spending on AI reaches the roughly \$2 trillion a year that sizing exercises say the build-out needs by 2030.

**Research so far.** Margins: The serving margin implied by Anthropic’s filed accounts rose from negative in 2024 to about 40% in 2025 and about 85% in the first nine months of 2026; this overstates it, because compute for free users and fees paid to channel partners are booked under sales and marketing, while the 44% of revenue sold through cloud marketplaces is booked gross.
Its net loss of about \$104 billion in the first nine months of 2026 is mostly a non-cash revaluation of convertible instruments, and its operating cash flow was positive ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).
The outside estimate for OpenAI in the example still judges profitability “very possible” ([Sevilla et al., 2026](https://epoch.ai/gradient-updates/can-ai-companies-become-profitable)).
On one inference marketplace, a frontier model’s share of revenue halves in about twelve weeks ([Zhang et al., 2026](https://arxiv.org/abs/2601.12339)), and open-weight models trailed the closed frontier by about four months in 2026 ([Edwards and Emberson, 2026](https://epoch.ai/data-insights/open-closed-eci-gap)).
On the first criterion, the four-quarter leg came closest: Anthropic reported an operating profit of \$974 million in the second quarter of 2026, followed by a loss of \$567 million in the third, which included \$2.0 billion of non-cash charges ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).
So the miss turns on non-cash items: without those charges, the third quarter would have shown an operating profit.

Commitments: of the \$901 billion, \$452 billion falls due before the end of 2030 and \$70.7 billion within a year, not counting payments of \$150–175 billion with no fixed amount, and Anthropic describes its revenue as primarily consumption-based, much of it not subject to long-term contractual commitments ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).
In the third quarter of 2026 Anthropic bought \$5.0 billion of short-term compute at a premium, and its revenue per dollar of compute and infrastructure expense, computed here from its quarterly accounts, fell from 2.08 in the second quarter to 1.72 ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).
OpenAI cut its compute plan to about \$600 billion through 2030, against a revenue target for 2030 of about \$280 billion ([CNBC, 2026](https://www.cnbc.com/2026/02/20/openai-resets-spend-expectations-targets-around-600-billion-by-2030.html)); by December 2026 its annualised revenue was reported at about \$50 billion at the end of November, roughly unchanged since September and nearly 20% below its internal target ([Gupta, 2026](https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html)).

Financing: seven chip and cloud suppliers bought \$26 billion of Anthropic’s shares at its offering, at the same price as the public.
Broadcom leases it equipment for about \$125 billion over five years, part of which Anthropic may, if needed, finance with convertible notes, and further share purchases by Amazon and AMD depend on milestones for compute capacity and GPU delivery ([Anthropic, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)).
The telecom equipment makers of the late 1990s lent to the operators who bought their equipment in the same way, and lost both the loans and the sales.
Between 2021 and 2025, 55% of the investment received by AI firms came from other AI firms ([Frost et al., 2026](https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms)).
Capital spending by the largest United States cloud providers was expected to exceed their operating cash flow in 2026 for the first time ([Van Nieuwerburgh, 2026](https://www.nber.org/papers/w35865)), and by November spending had turned cash flow negative at Alphabet, Meta and Amazon ([Bloomberg News, 2026](https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html)); debt issuance linked to the build-out exceeded \$680 billion by October 2026 ([Board of Governors of the Federal Reserve System, 2026](https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf)), and AI borrowers owed about \$1.5 trillion by mid-2026, and more than a sixth of their debt at the end of 2025 could not be traced to a holder ([Lewrick et al., 2026](https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf)).
Sizing exercises of the revenue AI must earn range from \$600 billion a year ([Cahn, 2024](https://sequoiacap.com/article/ais-600b-question/)) to \$2 trillion by 2030 ([Bain & Company, 2025](https://www.bain.com/about/media-center/press-releases/20252/$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend---bain--companys-6th-annual-global-technology-report/)) and \$6 trillion by 2031 ([Bain & Company, 2026](https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/)).
By a rough count, \$2 trillion is a few per cent of what knowledge workers earn, so the financing needs very large use, not the replacement of most work.
The 2026 record cuts both ways.
Anthropic’s offering raised about \$79 billion in new money and its shares closed 17% above the offer on the first day ([Fortune, 2026](https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/)), while OpenAI’s next round was reported cut in size and valuation ([CoinDesk, 2026](https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation)) and the Nasdaq 100 fell about 13% from its October peak ([Bank of England Financial Policy Committee, 2026](https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026)).
The fall then deepened.
By 25 November 2026 the Nasdaq 100 was 20% below its early-October record, more than \$8.5 trillion of value had been erased, and Anthropic’s shares had fallen below their \$83 offer price ([Bloomberg News, 2026](https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html)); Nvidia closed on 21 November 47.5% below its October record, and CoreWeave and Oracle were about 80% and 70% below their highs ([Lanz, 2026](https://decrypt.co/383754/ai-bubble-finally-popping-nvidia-crashes-48-wall-street-alarm)).
No provider had failed or withdrawn a model by mid-December; OpenAI told subscribers they would reach usage limits 25% to 40% faster on its newest models, which it put down to correcting a billing mistake ([TechCrunch, 2026](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/)).

None of the five criteria is met.
Three are not met.
The test of a correction names the Nasdaq 100 so that it can be checked: that index fell 20%, not 30%, so the test has not been triggered, though single AI shares fell much further and no provider had failed.
The test of spending by 2030 is not yet due, though spending is far below its path.

<details><summary>References (20)</summary>

- Anthropic. Anthropic, PBC: Prospectus (Form 424B4). https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm, 2026. https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- Sevilla, Petrovic, and Ho. Can AI companies become profitable? https://epoch.ai/gradient-updates/can-ai-companies-become-profitable, 2026. https://epoch.ai/gradient-updates/can-ai-companies-become-profitable
- CNBC. OpenAI resets spending expectations, tells investors compute target is around \$600 billion by 2030. https://www.cnbc.com/2026/02/20/openai-resets-spend-expectations-targets-around-600-billion-by-2030.html, 2026. https://www.cnbc.com/2026/02/20/openai-resets-spend-expectations-targets-around-600-billion-by-2030.html
- Gupta. Neoclouds, chip stocks plunge as WSJ reports OpenAI fourth-quarter revenue weakness. https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html, 2026. https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html
- Stijn Van Nieuwerburgh. Financing the AI Buildout. NBER Working Paper w35865, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35865. https://www.nber.org/papers/w35865
- Bloomberg News. Nasdaq 100 Set For Bear Market As AI Trade Unravels At The Seams. https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html, 2026. URL https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html. https://www.fa-mag.com/news/nasdaq-100-set-for-bear-market-as-ai-trade-unravels-at-the-seams-89357.html
- Jon Frost et al. Circular relationships among AI firms (BIS Bulletin 137). https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms, 2026. https://www.bis.org/publications/bulletin-137-circular-relationships-among-ai-firms
- Board of Governors of the Federal Reserve System. Financial Stability Report, November 2026. https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf, 2026. https://www.federalreserve.gov/publications/files/financial-stability-report-20261113.pdf
- Ulf Lewrick, Christian Schmieder, and Tomas Stastny. Who is funding the AI build-out and who bears the risk? (BIS Bulletin 143). https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf, 2026. https://www.bis.org/publications/bulletin-143-who-funding-ai-build-out-and-who-bears-risk.pdf
- Iñaki Aldasoro, Sebastian Doerr, and Daniel Rees. Financing the AI boom: from cash flows to debt (BIS Bulletin 120). https://www.bis.org/publ/bisbull120.htm, 2026. https://www.bis.org/publ/bisbull120.htm
- Yukun Zhang, Tianyang Zhang, and Qiqi Xu. The Economic Depreciation of Artificial Intelligence Capital. arXiv:2601.12339, 2026. URL https://arxiv.org/abs/2601.12339. https://arxiv.org/abs/2601.12339
- Edwards and Emberson. Open models lag state-of-the-art closed models by 4 months. https://epoch.ai/data-insights/open-closed-eci-gap, 2026. https://epoch.ai/data-insights/open-closed-eci-gap
- Cahn. AI's \$600B Question. https://sequoiacap.com/article/ais-600b-question/, 2024. https://sequoiacap.com/article/ais-600b-question/
- Bain & Company. \$2 trillion in new revenue needed to fund AI's scaling trend (Global Technology Report 2025). https://www.bain.com/about/media-center/press-releases/20252/\$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend—bain–companys-6th-annual-global-technology-report/, 2025. https://www.bain.com/about/media-center/press-releases/20252/$2-trillion-in-new-revenue-needed-to-fund-ais-scaling-trend---bain--companys-6th-annual-global-technology-report/
- Bain & Company. New Innovation Is Required to Fund AI's \$6 Trillion Buildout (Technology Report 2026). https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/, 2026. https://www.bain.com/insights/new-innovation-is-required-to-fund-ais-6-trillion-buildout-technology-report-2026/
- Fortune. Anthropic IPO first day of trading on Nasdaq at record valuation. https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/, 2026. https://fortune.com/2026/11/19/anthropic-ipo-first-day-trading-nasdaq-record-valuation/
- CoinDesk. OpenAI cuts funding target and delays IPO after Anthropic's debut. https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation, 2026. https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation
- Bank of England Financial Policy Committee. Financial Stability Report, November 2026. https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026, 2026. https://www.bankofengland.co.uk/financial-stability-report/2026/november-2026
- Lanz. Is the AI Bubble Finally Popping? Nvidia Crashes 48% as Wall Street Experts Sound the Alarm. https://decrypt.co/383754/ai-bubble-finally-popping-nvidia-crashes-48-wall-street-alarm, 2026. URL https://decrypt.co/383754/ai-bubble-finally-popping-nvidia-crashes-48-wall-street-alarm. https://decrypt.co/383754/ai-bubble-finally-popping-nvidia-crashes-48-wall-street-alarm
- TechCrunch. OpenAI's annualized revenue reportedly hovers at \$50B. https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/, 2026. URL https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/. https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/

</details>

## Where the chapter stands

The 2026 evidence moved against the bets.
Time horizons kept doubling fast: every 3.6 months overall, as in 2024–25, and every 1.65 months on the verifiable tasks, a noisy estimate.
ARC-AGI-2 fell at well under the human panel’s cost per task, and an open entry under the competition’s compute limit won the Grand Prize; on the interactive ARC-AGI-3, systems reached the human panel’s score, though at about \$13,000 per evaluation.
The frame bet now has its best test case.
The Lean proof of RH recombines documented techniques in every step examined (58 steps, chosen afterwards), which supports “recombination, not new frames”.
But it also shows that recombination at scale can settle the hardest open problems.
OpenAI’s claimed disproof of the smooth four-dimensional Poincaré conjecture, if it is confirmed, is a still harder case; it was unchecked in December.

The brain’s lead in parameter count is about 20- to 60-fold.
Yet a model estimated at about 640 billion parameters (90% interval 0.2 to 2 trillion) now beats or ties experts on most GDPval comparisons, by its maker’s grading, and frontier parameter counts have not risen tenfold per generation, so both branches of the efficiency bet now lean against it.
Continual learning in deployment remains unsolved, which keeps the entry on learning on the job (Chapter [2](02-the-world-keeps-moving.md)) alive.
Whether brains and models can do the same things is measured only in part: model activity matches the brain’s responses to language, and nothing beyond it in the works read; the physical tests of a quantum role in the brain are all open.

## Where the ideas come from

Scaling laws give smooth but diminishing returns to compute ([Kaplan et al., 2020](https://arxiv.org/abs/2001.08361); [Hoffmann et al., 2022](https://arxiv.org/abs/2203.15556)), and human text may run out within years ([Villalobos et al., 2022](https://arxiv.org/abs/2211.04325)).
New curves have been stacked on top: reinforcement learning on checkable rewards ([Guo et al., 2025](https://doi.org/10.1038/s41586-025-09422-z)) and compute spent at inference ([Snell et al., 2024](https://arxiv.org/abs/2408.03314)).
One order of magnitude more inference compute is worth about half to one order of magnitude of pre-training, and some tasks plateau ([Ord, 2025b](https://arxiv.org/abs/2503.05705)), and reinforcement learning may need far more compute per gain, a point under dispute ([Ord, 2025a](https://www.tobyord.com/writing/how-well-does-rl-scale)).
The length of tasks that agents complete has kept doubling, recently about every 3.6 months ([Kinniment et al., 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)), and general methods that scale with compute have repeatedly beaten built-in human knowledge ([Sutton, 2019](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)); this is the strongest case against the section.

Normal science works inside a paradigm, and new frames arrive in revolutions that the old frame cannot justify ([Kuhn, 1962](https://openlibrary.org/isbn/9780226458083)).
High-impact science mixes conventional prior work with a few atypical combinations ([Uzzi et al., 2013](https://doi.org/10.1126/science.1240474)), and growth theory models new ideas as recombined old ones ([Weitzman, 1998](https://doi.org/10.1162/003355398555595)).
The step analysis of the Riemann proof found an earlier argument behind most steps ([Askianakis, 2026](https://arxiv.org/abs/2612.00887)), while the Lean community’s statement speaks of “the new ideas in this proof” ([Lean FRO and Mathlib Initiative, 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)); without a comparison with human proofs, which also reuse earlier arguments, this does not decide the frame claim.
The unit-distance disproof of *New ways of framing a problem come from people* brought algebraic number theory to a geometric problem ([OpenAI, 2026b](https://openai.com/index/model-disproves-discrete-geometry-conjecture/); [Alon et al., 2026](https://arxiv.org/abs/2605.20695); [Kakaes, 2026](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/)): transfer across fields, short of a new frame.
Search over programs with language models has found new constructions in combinatorics ([Romera-Paredes et al., 2023](https://doi.org/10.1038/s41586-023-06924-6)).

Models degrade when familiar rules change slightly ([Wu et al., 2023](https://arxiv.org/abs/2307.02477)), and people learn concepts from few examples, arguably by building causal models ([Lake et al., 2016](https://doi.org/10.1017/s0140525x16001837)).
Models also learn from a few examples in context ([Brown et al., 2020](https://arxiv.org/abs/2005.14165)), a few gradient steps at test time made a small model competitive on abstract puzzles ([Akyürek et al., 2024](https://arxiv.org/abs/2411.07279)), and a network trained by meta-learning matched human few-shot generalisation ([Lake and Baroni, 2023](https://doi.org/10.1038/s41586-023-06668-3)).
Children learn language from far less input than models, though with rich sensory and social input (the example of *AI still needs far more examples than people do*) ([Frank, 2023](https://doi.org/10.1016/j.tics.2023.08.007)).
Puzzles that need only the knowledge people are born with, which most people can solve and the machine learning of 2019 could not ([Chollet, 2019](https://arxiv.org/abs/1911.01547)), were first approached only at very large cost per task ([Chollet, 2024](https://arcprize.org/blog/oai-o3-pub-breakthrough); [Chollet et al., 2026](https://arxiv.org/abs/2601.10904); [ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)); on the interactive successor, which people solve fully, frontier systems scored below one per cent in March 2026 ([ARC Prize Foundation, 2026b](https://arxiv.org/abs/2603.24621)) and up to about 83% by December, 100% with the providers’ memory features, with a compute-limited entry at about 73% on the private set, which does not count towards the ranking ([ARC Prize Foundation, 2026](https://arcprize.org/leaderboard)).

On the brain, the energy budget ([Raichle and Gusnard, 2002](https://doi.org/10.1073/pnas.172399499)), neuron counts ([Herculano-Houzel, 2009](https://doi.org/10.3389/neuro.09.031.2009)) and synapse counts ([Tang et al., 2001](https://doi.org/10.1002/syn.1083)) are measured.
A single cortical neuron’s input–output behaviour needs a deep network of several layers to reproduce ([Beniaguev et al., 2021](https://doi.org/10.1016/j.neuron.2021.07.002)), and neurons are slow enough that a fast recognition allows only about a hundred serial steps ([Feldman and Ballard, 1982](https://doi.org/10.1207/s15516709cog0603_1)).
Parameter counts of frontier models are not disclosed; estimates from what they know put them at about 0.6 to 5 trillion ([Li, 2026](https://arxiv.org/abs/2604.24827)).
Each bet is open.
The first is the central disagreement about AI today; the frame claim has test cases but no decisive one; the evidence on few-shot puzzles has turned against the third bet within a year.

<details><summary>References (35)</summary>

- Jared Kaplan et al. Scaling Laws for Neural Language Models. arXiv:2001.08361, 2020. URL https://arxiv.org/abs/2001.08361. https://arxiv.org/abs/2001.08361
- Jordan Hoffmann et al. Training Compute-Optimal Large Language Models. arXiv:2203.15556, 2022. URL https://arxiv.org/abs/2203.15556. https://arxiv.org/abs/2203.15556
- Pablo Villalobos et al. Will we run out of data? Limits of LLM scaling based on human-generated data. arXiv:2211.04325, 2022. URL https://arxiv.org/abs/2211.04325. https://arxiv.org/abs/2211.04325
- Daya Guo et al. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 2025. doi:10.1038/s41586-025-09422-z. https://doi.org/10.1038/s41586-025-09422-z
- Charlie Snell et al. Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters. arXiv:2408.03314, 2024. URL https://arxiv.org/abs/2408.03314. https://arxiv.org/abs/2408.03314
- Toby Ord. Inference Scaling Reshapes AI Governance. arXiv:2503.05705, 2025b. URL https://arxiv.org/abs/2503.05705. https://arxiv.org/abs/2503.05705
- Ord. How Well Does RL Scale? https://www.tobyord.com/writing/how-well-does-rl-scale, 2025a. https://www.tobyord.com/writing/how-well-does-rl-scale
- Kinniment et al. AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure (Q4 2026 capability update). https://metr.org/blog/2026-11-20-q4-2026-capability-update/, 2026. https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- Richard S. Sutton. The Bitter Lesson. Essay, 2019. URL http://www.incompleteideas.net/IncIdeas/BitterLesson.html. http://www.incompleteideas.net/IncIdeas/BitterLesson.html
- Thomas S. Kuhn. The Structure of Scientific Revolutions. University of Chicago Press, 1962. URL https://openlibrary.org/isbn/9780226458083. https://openlibrary.org/isbn/9780226458083
- Brian Uzzi et al. Atypical Combinations and Scientific Impact. Science, 2013. doi:10.1126/science.1240474. https://doi.org/10.1126/science.1240474
- Martin L. Weitzman. Recombinant Growth. The Quarterly Journal of Economics, 1998. doi:10.1162/003355398555595. https://doi.org/10.1162/003355398555595
- Leonidas Askianakis. Recombining earlier mathematics in an AI-assisted proof: The Alpöge-Claude Lean proof of the Riemann hypothesis. arXiv:2612.00887, 2026. URL https://arxiv.org/abs/2612.00887. https://arxiv.org/abs/2612.00887
- Lean FRO and Mathlib Initiative. Lean verification of the Riemann Hypothesis. Lean community blog, 21 November 2026, 2026. URL https://leanprover-community.github.io/blog/posts/riemann-hypothesis/. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- OpenAI. An OpenAI model has disproved a central conjecture in discrete geometry. https://openai.com/index/model-disproves-discrete-geometry-conjecture/, 2026b. https://openai.com/index/model-disproves-discrete-geometry-conjecture/
- Noga Alon et al. Remarks on the disproof of the unit distance conjecture. arXiv:2605.20695, 2026. URL https://arxiv.org/abs/2605.20695. https://arxiv.org/abs/2605.20695
- Kakaes. Why the Legendary Erdős Problems Are Falling to AI. https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/, 2026. https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/
- Bernardino Romera-Paredes et al. Mathematical discoveries from program search with large language models. Nature, 2023. doi:10.1038/s41586-023-06924-6. https://doi.org/10.1038/s41586-023-06924-6
- Zhaofeng Wu et al. Reasoning or Reciting? Exploring the Capabilities and Limitations of Language Models Through Counterfactual Tasks. arXiv:2307.02477, 2023. URL https://arxiv.org/abs/2307.02477. https://arxiv.org/abs/2307.02477
- Brenden M. Lake et al. Building machines that learn and think like people. Behavioral and Brain Sciences, 2016. doi:10.1017/s0140525x16001837. https://doi.org/10.1017/s0140525x16001837
- Tom B. Brown et al. Language Models are Few-Shot Learners. arXiv:2005.14165, 2020. URL https://arxiv.org/abs/2005.14165. https://arxiv.org/abs/2005.14165
- Ekin Akyürek et al. The Surprising Effectiveness of Test-Time Training for Few-Shot Learning. arXiv:2411.07279, 2024. URL https://arxiv.org/abs/2411.07279. https://arxiv.org/abs/2411.07279
- Brenden M. Lake and Marco Baroni. Human-like systematic generalization through a meta-learning neural network. Nature, 2023. doi:10.1038/s41586-023-06668-3. https://doi.org/10.1038/s41586-023-06668-3
- Michael C. Frank. Bridging the data gap between children and large language models. Trends in Cognitive Sciences, 2023. doi:10.1016/j.tics.2023.08.007. https://doi.org/10.1016/j.tics.2023.08.007
- François Chollet. On the Measure of Intelligence. arXiv:1911.01547, 2019. URL https://arxiv.org/abs/1911.01547. https://arxiv.org/abs/1911.01547
- François Chollet. OpenAI o3 Breakthrough High Score on ARC-AGI-Pub. ARC Prize blog, 20 December 2024, 2024. URL https://arcprize.org/blog/oai-o3-pub-breakthrough. https://arcprize.org/blog/oai-o3-pub-breakthrough
- François Chollet et al. ARC Prize 2025: Technical Report. arXiv:2601.10904, 2026. URL https://arxiv.org/abs/2601.10904. https://arxiv.org/abs/2601.10904
- ARC Prize Foundation. ARC Prize - Leaderboard. https://arcprize.org/leaderboard, 2026. https://arcprize.org/leaderboard
- ARC Prize Foundation. ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence. arXiv:2603.24621, 2026b. URL https://arxiv.org/abs/2603.24621. https://arxiv.org/abs/2603.24621
- Marcus E. Raichle and Debra A. Gusnard. Appraising the brain's energy budget. Proceedings of the National Academy of Sciences, 2002. doi:10.1073/pnas.172399499. https://doi.org/10.1073/pnas.172399499
- Suzana Herculano-Houzel. The human brain in numbers: a linearly scaled-up primate brain. Frontiers in Human Neuroscience, 2009. doi:10.3389/neuro.09.031.2009. https://doi.org/10.3389/neuro.09.031.2009
- Yong Cheng Tang et al. Total regional and global number of synapses in the human brain neocortex. Synapse, 2001. doi:10.1002/syn.1083. https://doi.org/10.1002/syn.1083
- David Beniaguev, Idan Segev, and Michael London. Single cortical neurons as deep artificial neural networks. Neuron, 2021. doi:10.1016/j.neuron.2021.07.002. https://doi.org/10.1016/j.neuron.2021.07.002
- Jerome A. Feldman and Dana H. Ballard. Connectionist Models and Their Properties. Cognitive Science, 1982. doi:10.1207/s15516709cog0603\_1. https://doi.org/10.1207/s15516709cog0603_1
- Bojie Li. Incompressible Knowledge Probes: Estimating Black-Box LLM Parameter Counts via Factual Capacity. arXiv:2604.24827, 2026. URL https://arxiv.org/abs/2604.24827. https://arxiv.org/abs/2604.24827

</details>

---

[← 21. What being needed is worth](21-what-being-needed-is-worth.md) · [Contents](../README.md#contents) · [Where this leads →](23-where-this-leads.md)
