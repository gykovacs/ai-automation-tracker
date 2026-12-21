# Novelty check: candidates (screened 2026-12-12)

Targets: T1 = derived escalation fraction / human attention from a model of principal-private, changing intent; T2 = effective number of independent verifiers under correlated errors and the floor on human auditing; T3 = formal minimum human headcount/attention of an AI-agent-run firm as a function of scale.

Verdict: **nothing pre-empts.** Nothing found derives human attention from principal-private drifting intent per matter, or proves a floor on human auditing from a bound on effective verifier independence. Several papers are close on parts of this.

| identifier | title | year | target | threat | reason (from abstract/text read) |
|---|---|---|---|---|---|
| arXiv:2603.27438 | The Novelty Bottleneck: A Framework for Understanding Human Effort Scaling in AI-Assisted Work | 2026 | T1, T3 | close | Human effort H=(ν+c_v+c_c+c_d)E is linear in task size. One part comes from a random-walk trajectory-divergence argument: checkpoint every δ²/σ² steps. But the novelty fraction ν is assumed, not derived from changing principal intent. |
| arXiv:2610.41682 | The Ineliminable Anchor: Human Judgment as a Structural Requirement of Autonomous AI Systems | 2026 | T1 | close | Proves that goal drift cannot be certified from the system's internal record, so an external (human) reference is needed. Checkpoint spacing L*=ln τ/ln p comes from a per-unit reliability model. There is no rate or attention quantity tied to a drifting principal. |
| arXiv:2611.08781 | Aligning, Fast and Slow: A Control-Theoretic Oversight Framework for Long-Horizon Trajectories and Maintained Deployments | 2026 | T1 | close | Departure bound grows like M·σ between checks (staleness-like). Theorem A.5 gives an information-theoretic *necessary review capacity*. Here the drift is the AI deployment's, against a fixed intent, not principal preference change. |
| arXiv:2607.28317 | One Human, N Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence | 2026 | T2 | close | One human audits B≪N agents with Gaussian-copula correlated errors. It finds the miscalibration threshold δ*(B/N) and gives a numerical "vacuous oversight" criterion. There is no effective-independence bound and no derived minimum audit floor. |
| arXiv:2607.23931 | State-dependent error correlations shape voting thresholds in committees of AI agents | 2026 | T2 | close | Proves a Vasicek-limit positive asymptotic error floor for arbitrarily large majority committees of correlated AI agents, plus optimal thresholds. It does not derive what the floor implies for human auditing. |
| arXiv:2609.18272 | Who Audits Whom, on What Substrate, with What Evidence? An Independence-Graded Audit Protocol for Agentic AI | 2026 | T2 | close | Prop. 4.2 (beta-factor common-cause model): escape probability → γ_D for any number of same-substrate auditors, and one cross-substrate auditor dominates. This is a floor from correlation, but not a human-audit floor or an effective-number bound. |
| arXiv:2605.29800 | Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels | 2026 | T2 | close | Measures the Kish n_eff of LLM judge panels (≈2 out of 9). This is empirical and uses the standard design-effect formula. There is no theorem and no human-audit floor. |
| arXiv:2610.07359 | Evaluate the Stack, Not the Layer: Do Deterministic and LLM Gates for Agent Actions Fail Independently? | 2026 | T2 | close | Defines n_mult, "multiplication-equivalent layers", and its floor under perfect coupling. Two LLM judges come to ≈1.2–1.4 layers. Empirical, and no human floor derived. |
| arXiv:2610.41129 | When Should AI Agents Ask? Clarification Requests Under Limited Human Attention | 2026 | T1 | related | A dynamic program (DP) for when agents sharing one attention-limited human should ask. The need for information is given per task, and preferences do not drift. |
| arXiv:2606.08919 | Oversight Has a Capacity: Calibrating Agent Guards to a Subjective, Fatiguing Human | 2026 | T1 | related | Safety is an inverted U in the escalation rate when the reviewer fatigues. The escalation rate is a policy choice, not derived from intent. |
| arXiv:2602.16078 | AI as Coordination-Compressing Capital | 2026 | T3 | related | Positive residual coordination "floors" for consequential decisions bound spans of control. The floors are assumed. |
| arXiv:2609.32520 | When Users Change Their Minds: Measuring and Repairing Intent Drift in LLM Agents | 2026 | T1 | related | An empirical benchmark of intent changes within a dialogue. No oversight-rate theory. |
| arXiv:2604.09871 | The Division of Understanding | 2026 | T3 | related | A lemma on minimum human labor in a hierarchy. The focus is political, not scaling of AI oversight. |
| arXiv:2611.04805 | Dependence-Aware Belief Propagation for Unsupervised Truth Discovery | 2026 | T2 | related | Decorrelation weights so that agents sharing a base model count as about one vote. |
| 10.68050/jams.2026.489 | Five AI Agents, One Hidden Source: The Independence Illusion | 2026 | T2 | related | A common-shock model of how diagnostic unanimity is among n correlated agents. |
| 10.1111/risa.70418 | Epistemic Monoculture in Risk Assessment | 2026 | T2 | related | N AI-assisted assessors and the systemic miss probability under shared AI advice. |
| 10.3390/electronics15235588 | Beyond Consensus: Dependency-Aware Verification under Correlated Reports | 2026 | T2 | related | A source-induced consensus error floor and verification-budget allocation. |
| arXiv:2608.16190 / arXiv:2605.15377 | Decorrelation Is Not Complementarity / Ensemble Monitoring for AI Control | 2026 | T2 | related | Empirical work on monitor-ensemble diversity in AI control. |
| arXiv:2507.15886 | Combining Cost Constrained Runtime Monitors for AI Safety | 2025 | T2 | related | Neyman–Pearson allocation of monitors and interventions under a budget. No independence bound. |
| arXiv:2610.29178 | Correlated Failures of AI Approval Monitors | 2026 | T2 | related | Fail-prone sets of monitors (from distributed computing); count sources, not votes. Empirical. |
| arXiv:2609.38459 | Maintaining Human Verification Capacity under Automation | 2026 | T1/T2 | related | Keeping a reserve of human checking skill. No derived attention requirement. |
| arXiv:2609.32083 | When Should a Human Take Back Control? Optimal Delegation under Turbulent AI Risk | 2026 | T1 | related | Hawkes-process incident risk with switching between human and AI control. Learned with RL, no closed-form attention bound. |
| arXiv:2607.00155 | A Contextual-Bandit Oversight Game with Two-Sided Informational Asymmetry | 2026 | T1 | related | The human privately knows her reward (static). Characterizes oversight in one shot. |
| arXiv:2607.16640 / arXiv:2609.35244 | Organization Design for Complex Worlds / Horizontal or Vertical? Managerial Attention | 2026 | T3 | related | HQ attention to Gaussian-process local states, and an attention-limited decision-maker. Organization economics without AI agents. |

Unresolved (SSRN, no abstract retrievable via OpenAlex or web; worth a manual look): "Boundary Design in Agentic Organizations" (10.2139/ssrn.7409119), "Agentic Payments and the Scarcity of Human Attention" (10.2139/ssrn.7745099), "The Cognitive Firm" (10.2139/ssrn.6543019), "Above-the-Loop Governance" (10.2139/ssrn.6981538), "Optimal Human AI Coordination in Decision Workflows" (10.2139/ssrn.6417798), "The Division of Verification" (10.2139/ssrn.7086002), "External Selection Under Correlated Error: Two Bounds" (10.2139/ssrn.6044795), "Shared generative-AI assistance and the independence of four-eyes review controls" (10.2139/ssrn.7665904), "The Reflective Institution: Translation Drift…" (10.2139/ssrn.6816799).

## Close items: what is proved, and how it differs from ours

Our result: required human attention ≥ τ_c Σ_i σ_i²/(2 d_i), from staleness. With principal-private random-walk intent per matter i, the AI's error grows with the time since the human last attended to matter i.

**arXiv:2603.27438 (Novelty Bottleneck).** This is the closest. Its §2.4 "trajectory divergence model" takes the agent trajectory as x_t = x*_t + Σε_i with ε_i ~ N(0,σ²). Deviation grows like σ√t, so to keep deviation ≤ δ the human must checkpoint every O(δ²/σ²) steps, giving H_correct = O(E). This is the same diffusion-to-checkpoint-rate structure as ours (rate ∝ σ²/tolerance). The differences:
- The random walk is the agent's accumulated *execution error* against a fixed, known intended path, not the principal's private intent drifting.
- There is a single task of length E, not a sum over independently changing matters in continuous time with per-matter tolerance d_i. The paper sketches no explicit Σ_i σ_i²/d_i.
- It is presented as a scaling heuristic (O-notation), and the authors say linearity is "assumed into the model". Prop. 1 (no sublinear regime) is bookkeeping.
- The specification term H_spec ≈ νE takes the novelty fraction ν as given rather than deriving it.

Its T3 claims (optimal team size falls with agent capability; wall-clock O(√E)) are heuristic.

**arXiv:2610.41682 (Ineliminable Anchor).** Prop. 1: if two admissible runs share the same internal record but differ on whether drift occurred, no monitor reading only that record certifies correctly, so an external reference is needed. Suppl. Thm 1 is a halting-problem reduction: there is no uniform prospective certification of goal preservation. Checkpoint spacing comes from L* = ln τ / ln p, with per-unit correctness p and a segment target τ, plus a cumulative risk bound R_k ≤ 1−[p^L+(1−p^L)q]^k. This motivates why a human anchor is needed, and its spacing is a reliability calculation on AI error. It has no model of the principal's intent changing over time, no attention or rate quantity, and no sum over matters.

**arXiv:2611.08781 (Aligning, Fast and Slow).** Thm 5.1: with drift ≤ σ per step between checks, the departure bound is η/γ + Δ + Mσ_L + mσ_s. The error grows linearly in the check gap, which is a worst-case deterministic analogue of staleness. Thm A.5 gives a necessary review capacity f_h ι ω ≥ 8 f_i (r̄p − q*)_+², proved through Pinsker and data processing on the information about corruption labels. It is a necessary information rate for *review*. However, what drifts is the AI system (memory or configuration ratchet) against fixed intent, the bound is linear worst-case rather than σ²/d variance-based, and there is no principal-private preference process.

**arXiv:2607.28317 (One Human, N Agents).** A budgeted noisy-inspection model: per round, a human audits B of N agents whose errors are correlated through a two-level Gaussian copula, guided by miscalibrated confidence. Results are simulation-located thresholds: δ*(B/N), beyond which confidence-ranked auditing is worse than random, and a "vacuous oversight" criterion (best policy reduces residual risk by less than τ). These are found numerically, not proved. The budget B is exogenous. It gives no bound on the effective number of independent verifiers and no derived floor on human audits.

**arXiv:2607.23931 (State-dependent error correlations).** It proves several things:
- Thm S6: fixed-threshold rules collapse to single-agent behavior at perfect correlation.
- Thm S7 / Cor. S8: a Vasicek limit, so infinite majority committees with latent correlation ρ have an irreducible positive error floor.
- Prop. S10: the Bayes-risk floor among rules that use only votes.

This is the cleanest formal "correlated committee floor" for AI agents. It does not translate the floor into an effective count of independent verifiers or into a minimum rate of human auditing.

**arXiv:2609.18272 (Independence-graded audit).** Prop. 4.2 (beta-factor common-cause model): with k same-substrate auditors, Pr[escape] = γ_D + (1−γ_D)q^k → γ_D. No panel size goes below the common-mode mass, and one cross-substrate auditor dominates whenever p_A p_B < γ_D. This is close to the "automated verifiers cannot remove the residual" part of T2. It does not turn that into a required human audit rate or effective count, and it is framed as an audit-governance protocol.

**arXiv:2605.29800 (Nine Judges) and arXiv:2610.07359 (Evaluate the Stack).** Both are empirical. The first uses Kish n_eff = n/(1+(n−1)ρ̄) to find n_eff ≈ 2 out of 9 LLM judges. The second defines n_mult (multiplication-equivalent layers) with a floor under perfect coupling and measures ≈1.2–1.4 layers for two LLM judges. They are useful as empirical calibration for T2, but neither proves a bound or derives a human-audit floor.

## Screening counts
- OpenAlex forward citations (from 2024-01-01): Ide & Talamàs JPE 115, Ide & Talamàs arXiv 19, Dessein–Galeotti–Santos 44, Agrawal–Gans–Goldfarb 309, Athey–Bryan–Gans 87, AI Control 447, Kim et al. 178, Off-Switch 193. That is 1,392 records (1,341 unique). Titles of all were screened, 416 passed a keyword filter for manual title review, and about 70 abstracts were read.
- arXiv API: about 25 keyword queries, about 230 hits by title, about 25 abstracts read.
- WebSearch: 7 queries (standard mode).
