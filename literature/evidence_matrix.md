# Evidence matrix — Phase 0 prior-art review

**Programme:** The Limits of Agentic Organizations (see `../agentic_organizations_research_plan.md`)
**Date:** 11–12 December 2026 · **Status:** two rounds; 93 papers read in depth out of 143 on file

## How this was produced

The papers closest to the plan were split into twelve groups (G1a–G7 in round 1, 64 papers; G8–G11 in round 2, 29 papers; listed at the end). Each was read from the PDF against a fixed schema: question, information structure, authority, constrained resources, main results with theorem numbers, driving assumptions, stated limits, relation to plan items, and what we can use. The remaining PDFs (mostly LLM-agent frameworks, surveys and alignment classics) have not been read for the matrix.

**Reliability.** The entries were written by AI readers from extracted PDF text. Where formulas were garbled (JSTOR scans, image-only PDFs), readers checked against page images or OCR and say so in the entry. Before citing a theorem number or a numerical effect in a manuscript, check it against the PDF. The rate-distortion numbers in §3 were recomputed independently.

---

## 1. Verdict: what is open and what is not

| Plan item | Closest prior work | Overlap | Verdict |
|---|---|---|---|
| **C2** executive-capacity bound $C_HT \ge H(A^*\mid Z)-Kh_2(\varepsilon)$ | Conditional rate-distortion (Gray 1972; Wyner–Ziv 1976 eq. 3); Ruiz-Serra et al. 2026 Thm 4.1 (Fano → directed information → capacity) | Technique: high. Organizational statement: none | **Classical converse.** Present it as an application, not a contribution (the plan already anticipates this). Ruiz-Serra et al. already handle the interactive case via Massey's directed information. |
| **C3** conditional rate-distortion governance $R_H(D)$ | Gray 1972; Wyner–Ziv; Dominguez 2026 Thm 4 (low quality, learning setting); Dessein–Galeotti–Santos 2016 App. D (Gaussian capacity-constrained attention) | Medium | Definition needs repair (§3). DGS 2016 is the closest economics precedent: a fixed Shannon-capacity attention budget leads to *focus*, with only $k^*$ tasks informed. |
| **C4** conditions under which $R_{H,T}(D)/T$ grows with activity | None proves it. Banerjee et al. 2026 §5.8 names "oversight costs increase with organizational complexity" as future work. Garicano 2000 and Xu et al. 2025 *assume* the escalation fraction ($q=1$ in Xu). | **None** | **Genuinely open.** This is the contribution Paper II must make. Round 2 gives a concrete route: sequential rate-distortion over principal-private drifting modes (G9; theorem target in `archive/modelling/theory/conjectures.md`). |
| **D1** queueing load $N\lambda q\tau\le H$ | Garicano 2000 (solver-time constraint, algebraically identical); Xu et al. 2025; Raghu et al. 2019 (fixed human budget, endogenous $q$) | Medium (modelling) | The load condition itself is standard. Novelty only from deriving $q(N)\tau(N)$. |
| **D2** audit bound $k\ge n(1-\delta)$ | Standard randomized query bound for unordered search; Greenblatt et al. 2023 (adversarial version, empirical); Cho & Sun 2026 Thm 4 (population-level evaluation bound $\Theta((\log 1/\delta+\log 1/\eta)/\Delta_e^2)$, independent of volume) | High for the bound itself | **Not novel as a theorem.** Its value is as the clean contrast with Cho & Sun: per-output certification scales with $n$, population assurance does not. Debate (Irving et al. 2018; Brown-Cohen et al. 2023) is its stated boundary: with an informed adversarial debater, decomposable tasks, a reliable judge and no collusion, human checks per output are polylog. This breaks D2's "no informative certificate" assumption rather than refuting it (G10). |
| **D3** correlated verifiers | Kim et al. 2025 (errors agree 0.42 vs 0.13 baseline across 349 LLMs); Goel et al. 2025 (similarity rises with capability; judge bias $r=0.84$); Kleinberg–Raghavan 2021 | Empirical inputs exist; no formal bound | **Open and promising.** An "effective number of independent verifiers" bound under measured correlation $\rho$ would combine with Greenblatt's adversarial auditing. |
| **A1** serial degradation, $N^{-\alpha}$ | Polyanskiy–Wu 2017 Thm 5/Cor. 7 (SDPI on DAGs, percolation bound); Evans–Schulman 1999 Thm 2 ($b\eta\le1$ threshold); Mohamed et al. 2025 (empirical) | High (math) | The math exists and the plan's version needs fixes (§3). The open part is empirical: are LLM handovers noisy channels (contractive) or deterministic compressors (not contractive)? Mohamed et al. find factuality *stabilises* after about 2 hops at near-zero temperature. Chain-of-Agents (G11) is a counterexample when the query is known: a serial chain of 8K-context agents beats a 200K single model. A1 must be restricted to query-unknown handovers. |
| **A2** one-way summary vs unknown query | Binary rate-distortion converse; Kremer–Nisan–Ron 1999 Thm 3.7 ($\Theta(n)$ one-way vs $\Theta(\log n)$ with interaction); Chu & Shen 2026 (LLM INDEX experiments) | High | Classical. Chu & Shen have already run X2 empirically at 64/256/1024-token budgets. The plan's X2 must extend it (ε–rate curve, multiple or adaptive queries, depth, deadlines) or be dropped. |
| **B** context, rounds, deadline | Van Zandt 1999 (real-time aggregation: at most $2^{L-1}$ observations of lag $\le L$; Thm 1 decentralization threshold $\lvert\gamma\rvert>\sqrt{1/2}$); Radner 1993 (delay $\ge 1+\lceil\log_2 N\rceil$); Braverman et al. 2016 (interaction cannot beat SDPI for diffuse evidence); Chu & Shen (utilization failures with all information present) | Medium | Van Zandt is a direct classical ancestor of the B2 target $D\ge f(B,R,r,T)$ and must be cited. His §5.2 shows that channel delay alone does not bound aggregation, so an LLM bound has to put the constraint in reading or working memory. Round 2 (G11): effective context is a small fraction of nominal (RULER median about 25%, 1M-token models 0.4–6.4%; BABILong 10–20%; 2023–2024 snapshots). Model context as a soft degradation curve, not a hard budget. Summary of a Haystack already uses an oracle-retrieval control; crossing it with budget and agent count (X3) is open. |
| **E** coordination complexity | DCOP survey (Fioretto et al. 2018: DPOP messages $O(d^{w^*})$ in induced width, algorithm cost only); Vempala–Wang–Woodruff 2019 (protocol-independent bounds $\tilde\Omega(d^2L+sd)$ in the coordinator model); Kuhn–Moscibroda–Wattenhofer (LOCAL round lower bounds); Mount–Reiter 1974 (message-space dimension $n(\ell-1)$) | Medium | **Open.** No paper gives a treewidth/separator *lower* bound valid for all protocols. Candidate descriptor (G8 derivation; reduction checked by the coordinator): if each side can realize an arbitrary 0/1 function of the separator assignment $x_S$ (unrestricted factors, width $w$, domain $d$), then deciding $\max_{x_S}[f_A(x_S)+f_B(x_S)]\ge2$ is set-intersection on $d^w$ elements, giving $\Omega(d^w)$ bits for any randomized protocol. Linear or additive factors cost only $\mathrm{poly}(w)L$. So: separator width × factor-class richness. Human relevance reduces to C2 unless a human node must output the joint decision. |
| **X9** scaling with agent count | Kim et al. 2026 (NMI): 260 configurations under a *total*-compute-matched budget; $n\le9$; coordination gains vanish above about a 45% single-agent baseline; error amplification 17.2× independent vs 4.4× centralized | Medium | Their design has no per-agent-matched arm and few $n$. The plan's dual-budget, large-$n$ design remains distinct. |
| **9.1 / 9.2** fixed human capacity; one-person company | Garicano–Rossi-Hansberg 2015 (a non-replicable top person caps scale at a given number of layers); Korinek–Suh 2024 (bounded vs thick-tailed task complexity); Imas et al. 2026 (machine-only firms when AI dominates the human capability hull); Ide–Talamàs 2025 | Framing: medium. Lower bound: none | Open. The economics literature gives the template and the counterexamples, not the bound. |

## 2. Lessons that change the plan

1. **Fixed human capacity usually causes graceful loss of control, not infeasibility.** Aghion–Tirole (overload is optimal), Dessein–Galeotti–Santos (focus on $k^*$ tasks) and Agrawal–Gans–Goldfarb (Prop. 3: ceding real authority on low-value environments) all show that the distortion $D$ rises when the principal's capacity is fixed. Every impossibility statement in §9.1 must therefore hold $D$ (and $\delta$) fixed explicitly, and the paper should report the $D$–scale frontier, not only $H^*$.

2. **Raw bits will rarely bind; per-decision cost will.** Zheng & Meister estimate human throughput at about 5 bits/s (Hick choice reaction) to 10 bits/s (typing), good to about a factor of 2. Most of these tasks are transcription or perception, so the figures are an *upper* bound on generating new preference information. Even at the ceiling (about $2.9\times10^5$ bits per person per day), C2 is numerically weak for realistic $K$. The binding constraint is time per decision or per review, plus reading AI-to-human messages, which C2 does not count. The human resource model needs a time-per-decision term, not only a bit rate, or it should state C2 only as a qualitative necessity.

3. **Ready-made counterexamples to universal impossibility (H0 side), which the paper should state as theorems:**
   - *Delegation* (Dessein 2002, Props. 2–3): if the tolerated distortion exceeds the loss from agent bias, $R_H(D)=0$ and human input is $O(1)$.
   - *Ide–Talamàs*: the human span over AI workers is $n=1/[h(1-z_{AI})]\to\infty$ as AI knowledge $z_{AI}\to1$.
   - *Prat 1997, Prop. 1*: if capacity can be bought at non-increasing marginal cost, one processor is optimal. §9.1 therefore needs a *hard* cap on per-human capacity, which the plan already assumes; make it explicit.
   - *Alonso–Dessein–Matouschek; Dessein–Santos*: coordination without a central node, and coordination by fixed plan with zero information.
   - *Raghu et al.*: triage automates 35–44% of cases with no errors at a fixed human budget.

4. **The most promising route to C4 (corrected in round 2).** *Round 1 proposed Tatikonda–Mitter's data-rate theorem, $R\ge\sum\log\lvert\lambda_i\rvert$; this is vacuous (zero) for random-walk preferences, $|a|=1$. The correct tool is sequential rate-distortion: $\max\{0,\tfrac12\log_2(a^2+w/d)\}$ bits per step per Gauss–Markov mode (Tanaka et al. eq. (28)), summed with water-filling over independent modes (G9). See `archive/modelling/theory/conjectures.md`.* Model the principal's preferences or obligations as latent processes that drift *independently* and *unpredictably*, one or more modes per client, product or contract. The required human rate is then at least the sum of their entropy rates. It grows with activity $s$ exactly when the number of independently drifting modes grows with $s$, and it vanishes when modes are shared, predictable or learnable, which recovers the H0 counterexamples. This derives growth from the process rather than assuming an escalation fraction, which is what C4 asks for. Pair it with two "price of causality" results:
   - Decisions made one at a time cost $K(1-2\varepsilon)$ rather than $K(1-h_2(\varepsilon))$ (Neuhoff–Gilbert 1982 Thm 3).
   - A human who does not see the AI's side information pays the Wyner–Ziv rate, strictly more than the conditional rate-distortion: about 0.23 vs 0.18 bits per decision at $p_0=0.1$, $D=0.05$.

5. **Verification is where human-only effort is most likely to stay linear.** Greenblatt et al. show that, against an adaptive attacker and without an informative monitor, safety depends only on the audited *fraction*. Correlated failures (Kim et al., Goel et al.) limit how many automated verifiers count as independent. A formal result combining these is open and complements Cho & Sun's volume-independent population bound.

6. **A2/X2 is not novel as planned.** Chu & Shen 2026 already ran the experiment, including a compact encoding that removes the interaction advantage for $K\le64$, and utilization failures with the full table in context. The plan should cite it as the baseline and extend only along axes it leaves open.

7. **The rate structure is linear, but the numbers depend on an unmeasured constant.** At perceptual rates (5 bits/s), one person-day could track about $3\times10^5$ random-walk mode-updates. The C4 bound bites only if the deliberative judgment rate $C_J$ is far lower, or if per-interaction overhead under deadlines is the resource. No source measures $C_J$; estimating it is a prerequisite for §9.2.

8. **Endogenous escalation via cost-aware deferral (G10).** In the off-switch game, deferring is optimal iff the AI's belief puts mass on both signs of the action's value (Thm 1). Adding a human-time cost $c$ gives $q=\Pr[\Delta>c]$: $q\to0$ for static, learnable intent, and $q$ stays bounded away from 0 when each decision carries fresh preference variance. This is the D1 escalation fraction derived rather than assumed.

9. **Automation baselines (G11, dated):** TheAgentCompany v3 (2025): at most 30.3% of 175 office tasks completed autonomously; multi-agent (4.0%) below single-agent (8.6%) on the same model. METR (v4, July 2026): 50% time horizon about 110 min (o3); doubling every 207 days (95% CI 166–240). Neither measures the share of work that is automatable at business-grade reliability.

## 3. Corrections to the plan's mathematics

The full list is in G7, "Corrections to the plan's math". In brief:

- **A1.**
  - Specify $\eta=\eta_{KL}$ and the Markov hypothesis.
  - **Any deterministic, non-constant summariser has $\eta_{KL}=1$**, so it gives no contraction. Restrict $N^{-\alpha}$ to noisy handovers, and for compressive deterministic summaries use Xu–Raginsky Thm 4: $I(W;M)\le\eta\cdot\min(H(X),b)$.
  - For a BSC, $\eta_{KL}=(1-2p)^2$ while accuracy decays as $\eta_{TV}=\lvert1-2p\rvert$, so $\alpha$ differs by a factor of 2 between bits and accuracy.
  - Replace "parallel paths invalidate the bound" with the Polyanskiy–Wu percolation bound. In a $b$-ary tree a leaf-private fact still obeys $N^{-\alpha}$, but a common cause seen by all leaves obeys only $\min\{1,N^{1-\alpha}\}$, which decays only if $b\eta<1$ (cf. Evans–Schulman).
- **A2.**
  - The proof is correct, but the sharp constant is *not* in Kremer–Nisan–Ron, who prove $\Theta(n)$ for $\varepsilon\le1/8$.
  - Attribute it to the binary rate-distortion converse and the random-access-code bound (Ambainis–Nayak–Ta-Shma–Vazirani 1999/2002; Nayak 1999, now on file; check the attribution). Cite KNR Thm 3.7 for the one-way vs interactive asymmetry.
- **C2.**
  - The converse is valid if all AI-side randomness is in $Z$. State this for AI transcript turns too.
  - It is tight only if the human also sees $Z$; otherwise the rate is Wyner–Ziv.
  - It is not achievable by streaming (causal) protocols (Neuhoff–Gilbert).
  - It counts human output bits but not human reading of AI messages.
- **C3.**
  - The definition holds only if the loss depends on $(A^*,\hat A,Z)$; the plan's $L$ also depends on $X,\Theta$. Use $\bar d(a,\hat a,z)=\mathbb E[L\mid a,\hat a,z]$ or a remote-source formulation.
  - Name the decoder-only case as Wyner–Ziv. $R_H$ remains a valid lower bound there, but achievability needs $R_{WZ}$.
  - The multi-human bound $H\ge R_{H,T}/(C_HT)$ is a valid cut-set converse, but it is not achievable in general.
- **D2.** Correct. Cite it as the randomized query lower bound for unordered search. The escape-hatch remark on group testing needs conditions (Aldridge et al.): pooling helps for sparse defects with reliable tests, but not for dense defects (β ≳ 0.38 adaptive), for nonadaptive zero-error certification, or with noisy tests (rate ≤ $1-h(\rho)$). Kirchner et al. also show that human checks themselves become unreliable against "sneaky" producers.

## 4. Still to read or obtain

- **Not yet in the matrix:**
  - Brown-Cohen et al. 2023 (doubly-efficient debate) and Kostina & Hassibi 2019 (rate-cost tradeoffs in control), both on file;
  - Dechter 1999 and Tsitsiklis–Luo 1987 (not on file).
- **Optional:** Nisan & Segal 2006 `10.1016/j.jet.2004.10.007`; Segal 2007 `10.1016/j.jet.2006.09.011` (communication requirements of allocation and social choice).
- **PDFs to obtain** (needed for the §3 corrections and the C4 route):
  - Tatikonda, Sahai & Mitter 2004, `10.1109/TAC.2004.834430`;
  - Nair & Evans 2004, `10.1137/S0363012902402116`;
  - Gray 1972 *Conditional Rate-Distortion Theory*, DTIC `10.21236/AD0753260`.
- **Not yet on file:** Tatikonda's thesis (sequential rate-distortion); Van Zandt & Radner 1998 (real-time aggregation and firm size).

## 5. Group index

| Group | Theme | Papers |
|---|---|---|
| G1a | Knowledge hierarchies | Radner 1993; Garicano 2000; Ide–Talamàs 2025; Garicano–Rossi-Hansberg 2015 |
| G1b | Information-processing organizations | Bolton–Dewatripont 1994; Van Zandt 1999; Geanakoplos–Milgrom 1991; Prat 1997; Galbraith 1974 |
| G2 | Authority, delegation, communication | Dessein 2002; Aghion–Tirole 1997; Crémer–Garicano–Prat 2007; Dessein–Santos 2006; Alonso–Dessein–Matouschek 2008; Dessein–Galeotti–Santos 2016; Athey–Bryan–Gans 2020; Agrawal–Gans–Goldfarb 2019 |
| G3 | Formal oversight limits | Cho–Sun 2026; Nayebi 2025; Tibebu–Shemtaga 2026; Dominguez 2026; Ruiz-Serra et al. 2026; Azevedo 2026; Hadfield-Menell–Hadfield 2018; Engels et al. 2025 |
| G4 | LLM multi-agent communication | Chu–Shen 2026; Kim et al. 2025/2026; Li et al. 2026; Shen et al. 2025; Sander et al. 2026; Guan et al. 2026; Mohamed et al. 2025; Cemri et al. 2025 |
| G5 | AI organizations, governance, human capacity | Imas et al. 2026; Banerjee et al. 2026; Xu et al. 2025; Tomašev et al. 2025; Kolt 2025; Korinek–Suh 2024; Green 2022; Zheng–Meister 2024 |
| G6 | Verification and correlated errors | Kim et al. 2025 (correlated errors); Goel et al. 2025; Kleinberg–Raghavan 2021; Song et al. 2024; Raghu et al. 2019; Greenblatt et al. 2023; Kirchner et al. 2024; Aldridge et al. |
| G7 | Information-theory tools | Polyanskiy–Wu; Raginsky; Evans–Schulman; Braverman et al.; Xu–Raginsky; Kremer–Nisan–Ron; Wyner–Ziv; Tatikonda–Mitter; Neuhoff–Gilbert; Witsenhausen |
| G8 | Coordination complexity (round 2) | Mount–Reiter 1974; Kuhn–Moscibroda–Wattenhofer; Fioretto et al. 2018; Kearns–Littman–Singh 2001; Vempala–Wang–Woodruff 2019; Bernstein et al. 2000/2002 |
| G9 | C4 route tools (round 2) | Tanaka et al. 2017; Besbes–Gur–Zeevi 2014, 2015; Matějka–McKay 2015; Maćkowiak–Matějka–Wiederholt 2023; Conitzer 2009; Zhu–Jordan–Jiao 2023 |
| G10 | Scalable oversight (round 2) | Irving et al. 2018; Christiano et al. 2018; Leike et al. 2018; Bowman et al. 2022; Burns et al. 2023; Kenton et al. 2024; Hadfield-Menell et al. 2016 (CIRL; off-switch) |
| G11 | Context and agent benchmarks (round 2) | Liu et al. 2023; RULER; BABILong; Summary of a Haystack; Chain-of-Agents; Kwa et al. (METR); TheAgentCompany; Hammond et al. 2025 |

---

# Paper entries

## G1a — Core organizational-economics hierarchy models

Reader notes: text extracted with pdftotext into `txt_G1a/`. Page numbers are journal pagination where available. Garbled math in the JSTOR scans was reconstructed from the surrounding text and cross-checked (e.g., Garicano eqs. 11–13 against eq. 15 and footnote 8). Where I could not verify something, I say so.

---

### Radner (1993) — The Organization of Decentralized Information Processing
- **File:** Radner_1993_Organization_Decentralized_Information_Processing.pdf · **Venue/ID:** Econometrica 61(5), 1109–1146 (JSTOR scan, complete incl. appendix)
- **Type:** formal theory (parallel-computation model of the managerial hierarchy)
- **Question:** If managers are information processors of limited capacity, what network architectures compute an organizational decision (an associative function of N data items) efficiently? What is the "production function" between the number of processors P and the delay C, and what are the returns to scale in N?
- **Agents & information structure:** P identical processors, each with an in-box, a register and a clock. In one cycle a processor takes one item from its in-box and applies the associative operation (sum, min/max) to its register. Sending a register to a linked processor is free and instantaneous ("I do not consider the cost of communication", p.1112). Raw data items enter at the bottom. Networks can be arbitrary one-way graphs; hierarchies (ranked trees) are a special case. There are two regimes: **one-shot** (a single cohort of N items) and **systolic** (a new cohort of N items every T cycles). The protocol is a fixed program, non-strategic, and non-interactive in any query sense. Computation is exact: aggregation loses no information.
- **Authority / human role:** No principal or incentives. "Processors (persons?)" are interpreted as managers (p.1111). Radner warns that efficient processing trees need not coincide with the authority hierarchy (pp.1113, 1116, §7). The efficient one-shot trees have "skip-level reporting" (p.1121).
- **Resources constrained:** processor count P (capacity of 1 item per cycle), delay C (cycles), cohort size N and inter-arrival time T. Communication is free. The amount of data is exogenous.
- **Main results:**
  - **Theorem 1 (§3, p.1118):** for N ≥ P ≥ 1, the minimum delay of *any* network is C = ⌊N/P⌋ + ⌈log₂(P + N mod P)⌉, attainable by a tree. Proof in App. A2; Radner says the result was "more or less familiar" in CS.
  - **Corollary 1 (p.1121):** min C = 1 + ⌈log₂N⌉, attained for every P ≥ N/2. This is the irreducible delay: **even with unlimited processors, delay grows like log N**. (Radner does not use the word "irreducible"; the content is Corollary 1 and (1.5)/(5.10).)
  - The frontier is approx. C ≈ N/P + log₂P (3.3). Minimising γC + δP gives P ≈ (αN)^{1/2}, C ≈ (N/α)^{1/2}·(approx.) and min L ∝ N^{1/2} (3.5–3.6, α = δ/γ). The efficient frontier is approximately PC ≈ N (1.1).
  - **Balanced preprocessing/tree (PPT) hierarchies (§4):** optimal first-level load k₁ ~ (αN)^{1/2}, fan-in K ~ (4αN)^{1/2}/ln N (4.6/4.12). C, P and L are all O(√N). The relative loss vs. optimal unbalanced trees → 0 as N → ∞ (Table II).
  - **Theorem 2 (§5.2, systolic mode, p.1126–27; claimed new):** for any steady network with average Q processors used per cohort, C ≥ f_N(Q) = N/Q + log₂Q, and P ≥ (N − 1 + Q)/T. Consequences: **P ≥ N/T**, so processors must grow at least linearly in the data arrival rate N/T. C ≥ 1 + log₂N still holds (5.10).
  - **Proposition 1 (Van Zandt 1990, p.1129):** the lower bound of Theorem 2 is asymptotically tight for stationary networks under stated conditions.
  - **Preprocessing/overhead (PPO) networks (§5.4):** optimal fan-in K = T. Delay ~ √N at fixed relative prices. The delay is within a constant factor (≤2 for T=2, → 1 as T grows) of the lower bound at equal P (5.29). The fastest PPO has C ≈ 1.89 log₂N (5.30).
  - **Returns to scale (§7, pp.1137–38):** with linear delay cost there are increasing returns, asymptotically constant. If the delay cost scales with N (L = NγC + δP), the cost per item increases in N. If benefit is βN e^{−γC} (information decays with delay), then because C ≥ 1 + log₂N, gross benefit ≤ βN·N^{−γ/ln2}. For γ > ln 2 (as I read the garbled expression) this goes to 0, so for large N it is optimal to use **no** data. Radner reads the log-delay bound as "strongly decreasing returns to scale" in the quality dimension (p.1114).
  - **Applications (§6):** linear accounting rules, project selection (best-of-N is isomorphic to addition), nearest-neighbour classification. In project selection, "one processor cannot simply accept another processor's evaluation" (p.1134), so each hop re-evaluates. Lossy upward filtering (sending m_r < M projects) creates a positive probability of not finding the true top-M. This is noted but not analysed.
- **Driving assumptions:** the operation is associative; processors are identical with unit capacity; communication is free and instantaneous; the data volume is exogenous; there is no noise or error; delay is the only cost of serial work. Radner conjectures (§7.3) that associative operations are the *most* parallelisable, so the bounds would be lower bounds for all operations. He gives no proof ("I am not aware of any precise result").
- **Limits / counterexamples stated by author:** communication cost is ignored. The data amount should be endogenous (deferred). Stochastic cohort sizes lead to queueing (deferred). Results are not a justification of authority hierarchies. Non-associative operations are not treated. Returns-to-scale conclusions depend heavily on the delay-cost functional form.
- **Relation to plan:** B (deadline/rounds vs. processors), A1 (hierarchy depth ~ log N as the path length for summaries), E (aggregation as the easy, decomposable case), 9 (scaling regimes), D (the re-evaluation remark), C4/9.1 (resource lower bound that grows with scale) · overlap = **medium** · Radner already proves a scale-dependent lower bound on *processor* count (P ≥ N/T, linear) and delay (≥ 1+log₂N), and gives a returns-to-scale story. These are computation-capacity bounds for exact, lossless aggregation. They say nothing about humans as opposed to machines, information loss, or decision entropy.
- **Usable for us:**
  1. **Theorem 1, Corollary 1 and Theorem 2** are directly importable as the baseline "machine-processing" bounds: an Ω(log N) latency floor and an Ω(N/T) capacity floor for any architecture.
  2. **A sharp contrast for 9.1.** P ≥ N/T is linear in activity only because *every item must be touched by a unit-capacity processor*. If processors are AI, this bounds compute, not humans. The plan must show which items require *human* processing; Radner gives no such mechanism. This is exactly the C4 gap.
  3. The §7 example of decaying benefit (βN e^{−γC} combined with C ≥ log N) is a ready template for "delay floors can make scale unprofitable". It is a model for a 9.2-style economic argument.
  4. Cite as the origin of "skip-level" efficient trees and of the delay/processor frontier. Radner & Van Zandt (1992) and Van Zandt (1990/1999) hold the full characterisations and are worth fetching if needed.

---

### Garicano (2000) — Hierarchies and the Organization of Knowledge in Production
- **File:** Garicano_2000_Hierarchies_Organization_Knowledge_Production.pdf · **Venue/ID:** Journal of Political Economy 108(5), 874–904; doi:10.1086/317671 (JSTOR scan)
- **Type:** formal theory
- **Question:** When matching problems to the people who can solve them is costly (tacit knowledge), how should an organization allocate knowledge acquisition and help requests? What determines layers, span of control, and worker discretion? How do communication cost (h), knowledge-acquisition cost (c) and predictability (λ) change the design?
- **Agents & information structure:** a continuum (mass 1) of ex-ante identical workers, each with 1 unit of time. A production worker draws a problem Z ~ F (density f nonincreasing, so common problems come first) and produces iff Z is in her knowledge set. Learning an interval costs c × (length). Problems cannot be labelled, so a worker who fails must *ask* someone. Each request costs the *asked* person h units of time **whether or not she knows the answer** ("helping cost", p.879). Requests escalate sequentially down a list until solved or abandoned. The solution flows back down. Problems recur with probability 0, so there is no learning from communication. A law of large numbers makes helping time deterministic.
- **Authority / human role:** No incentives. "Hierarchy" means knowledge and referral structure, not authority (§VI, Alchian–Demsetz). Supervisors "transmit knowledge about exceptional problems in the form of directions". No principal or oversight; every role is human.
- **Resources constrained:** each problem solver's time (1 unit, fully used helping), learning cost c, communication cost h per request. Firm size is normalised to 1 (output per capita); integer constraints are ignored.
- **Main results:**
  - **Prop. 1 (Specialization, p.880–81):** workers specialise in production or problem solving. Only one class produces.
  - **Prop. 2 (Non-overlapping knowledge):** no solution is known by two classes.
  - **Prop. 3 (Organization by frequency / management by exception, p.881):** production workers learn the most common problems. Solvers higher in the list learn increasingly rare ones. Information flows one way. Proof is by interval swapping, which keeps learning cost fixed and lowers communication.
  - **Prop. 4 (Pyramid):** layer sizes satisfy b_{i} = h b₀[1 − F(Z_{i−1})], so b_{i+1} < b_i. **This is the exception-handling mechanic:** the solver mass at each layer equals (communication cost) × (mass of production) × (probability the problem is still unsolved).
  - **Exponential case (§III.A, eqs. 11–14):**
    - z_s* = (1/λ) ln(λ/c − ln h)
    - z_w* = z_s* + (1/λ) ln h
    - **span of control s = b_i/b_{i+1} = λ/c − ln h, constant across layers** (13)
    - output y* = 1 − (c/λ)[1 + ln(hλ/c − h ln h)] (14)
    - The marginal value of an extra layer is independent of depth (memorylessness, fn.6), so layers are unbounded absent integer constraints.
  - Escalation probability 1 − F(z_w) = {h[(λ/c) − ln h]}^{−1}. Expected delay (layers consulted) Ed = {h[(λ/c) − ln h − 1]}^{−1}.
  - Layers needed to solve a fraction 1 − δ: L̄ = ⌈−ln(δh)/ln(λ/c − ln h)⌉ (15), i.e. **logarithmic in 1/δ**.
  - **Props. 5–7 (comparative statics):**
    - Lower h raises span s, narrows worker discretion z_w, raises solver intervention frequency, and has ambiguous effects on delay and layers.
    - Lower c (e.g. "expert systems") raises z_w and z_s and span, lowers escalation frequency, delay and layers.
    - Lower predictability λ lowers span, raises escalation frequency and delay, and weakly raises layers.
  - **Prop. 8 (§IV):** with cumulative (overlapping) knowledge, the qualitative structure persists. There is a second-order recursion (20–23) for spans; solved numerically.
  - **§V.C (scale, p.899):** with P production workers, layer n has P/sⁿ members, so **the number of layers with ≥ 1 member is n̄ ≈ ln P / ln s (logarithmic in scale)**. The unsolved or outsourced fraction is O ≈ 1/(shP). Total problem-solver mass ≈ P/(s−1): **linear in P at fixed parameters** (this follows from the pyramid; it is not stated as a proposition).
- **Driving assumptions:** tacit, unlabelable knowledge (so you must ask to find out); per-request cost borne by the receiver even on failure; homogeneous workers; observable problem flow (no incentive issues); constant returns; continuum firm (no integer constraints except in §V.C); nonincreasing density, exponential for closed forms.
- **Limits / counterexamples stated by author:** homogeneous workers, observable problems (so no over- or under-referral incentives), no integer constraints, aggregation of communication cost at the receiver. Critiques Radner/Van Zandt as aggregation metaphors with unrealistic skip-level and unbalanced trees (pp.876–77).
- **Relation to plan:**
  - C1–C4 and 9.1: escalation of exceptions to scarce experts with time budgets.
  - D1: the solver time constraint h·n·(1−F) ≤ 1 is algebraically *the same* as the plan's Nλqτ ≤ H, with q = 1 − F(z_w) and τ = h.
  - E: layers and spans.
  - 9.2: firm scale.
  - Overlap = **medium**. Garicano already has the plan's D1 workload-balance form, a constant span of control, and log-in-scale layer counts. But the escalation fraction 1 − F(z_w) is *exogenous given (c, h, λ)*. That is exactly the "fixed positive escalation fraction" the plan's C4 says must not be assumed. There is no information-theoretic or decision-entropy content and no lower bound valid "for every architecture"; optimality is within the referral-hierarchy class.
- **Usable for us:**
  1. **Cite as the canonical form of D1:** human (solver) time = h × N × Pr(escalation). Our contribution would have to *derive* Pr(escalation) or its information-theoretic analogue from task primitives instead of positing F and c.
  2. The closed forms s = λ/c − ln h and L̄ ∝ ln(1/δ)/ln s give a ready **upper-bound/achievability benchmark**. With constant span, human headcount at the top grows like P/sⁿ, so with fixed parameters the total solver mass is Θ(P) while depth is Θ(log P). This maps onto the plan's Θ(s) and Θ(log s) rows of the §9 table.
  3. The comparative static "lower c raises worker discretion and span, and lowers escalation" is the classical analogue of "AI knowledge lowers human escalation load". It is a counterexample-generator for C4: as c/λ → 0 the escalation fraction → 0 and the human requirement can become o(P).
  4. The receiver-pays-even-on-failure assumption is a clean modelling choice to import for the human review cost τ.

---

### Ide & Talamàs (2025) — Artificial Intelligence in the Knowledge Economy
- **File:** Ide-Talamas_2025_Artificial_Intelligence_Knowledge_Economy.pdf (JPE published version). Also consulted the arXiv file Ide-Talamas_2023_...pdf, which is actually **arXiv:2312.05481v12 (17 May 2025)**, nearly identical text. · **Venue/ID:** Journal of Political Economy 133(12), 3762–3800; doi:10.1086/737233. **The online appendix (proofs, multi-layer generalisation, limited-compute and excess-compute cases, firm-size distribution) is NOT on file**, so claims about it are as reported in the main text only.
- **Type:** formal theory (competitive general equilibrium with assortative matching)
- **Question:** How does AI, modelled as compute converted into agents with tacit knowledge z_AI, change occupational choice, worker–solver matching, firm structure and the labour-income distribution in a Garicano-style knowledge economy? How does this depend on AI knowledge and **autonomy**?
- **Agents & information structure:**
  - Humans: unit mass, each with 1 unit of time and exogenous, perfectly observable knowledge z ∈ [0,1] ~ G (g > 0 continuous).
  - Problems: difficulty x ~ U[0,1], so knowledge z is the fraction solvable.
  - Firms have **at most two layers** (§III.A; the appendix reportedly generalises some insights to arbitrary layers).
  - Single-layer firm: one independent producer.
  - Two-layer firm: one solver and n(z) identical workers. A failed worker asks the solver once. **Each request costs the solver h ∈ (0,1) units of time whether or not she knows the answer.**
  - Team size: h·n(z)·(1−z) = 1, so **n(z) = 1/[h(1−z)]** (p.3773).
  - Escalation happens only once, with no further layers.
- **AI autonomy (exact definitions):**
  - **Autonomous AI:** 1 unit of compute = 1 AI agent with knowledge z_AI ∈ [0,1). It is a *perfect substitute for a human with knowledge z_AI* and can be an independent producer ("coworker"), a worker in a human-solver firm ("bottom-automated", bA), or a solver/copilot for human workers ("top-automated", tA). A firm never uses AI in both layers.
  - **Nonautonomous AI (§VI):** AI can only be a solver/copilot. Single-layer automated and bA firms produce nothing.
  - These two cases are presented as extremes; real AI lies between (p.3778).
  - AI agents are homogeneous. With compute rented to the most advanced model, only one AI technology is used (§III.B; appendix).
- **Human time scarcity (exact assumption):** "We assume that compute is abundant relative to human time, making humans the binding constraint in human-AI interactions" (p.3765). Formally, compute m is large enough that *some AI agents must be independent producers* (sufficient condition in fn.14). Production opportunities exceed combined human + AI capacity, so there is no unemployment (pp.3773, 3778). An appendix extension with compute exceeding opportunities reportedly yields technological unemployment of all humans with z < z_AI. Even then, the hierarchy keeps the most knowledgeable humans on problems AI cannot solve.
- **Firm structure:** five post-AI firm types: human independent producer, AI independent producer, human-human two-layer (nA), bA (human solver + n(z_AI) AI workers), tA (AI solver + human workers). In a bA firm one human solver supports **n(z_AI) = 1/[h(1−z_AI)] AI workers**: the human span over AI is fixed by the same time constraint as over humans.
- **Authority / human role:** Humans are solvers for AI workers' exceptions only when the solver knows more than z_AI. There is no oversight, verification, error or principal-preference content. Humans are never *required* for AI output: **single-layer automated firms (AI independent producers) produce z_AI per unit compute with zero human time.**
- **Resources constrained:** human time (1 unit each), solver helping cost h, compute m (abundant), production opportunities (abundant but finite).
- **Main results:**
  - **Prop. 1 (pre-AI, from Fuchs–Garicano–Rayo 2015):** unique, efficient equilibrium. Occupational stratification W ⪯ I ⪯ S. Strict positive assortative matching. Independent producers exist iff h > h₀. Wages are continuous, increasing and convex. The paper restricts to h < h₀.
  - **Prop. 2 (autonomous AI):**
    - Unique, efficient equilibrium with W* ⪯ {z_AI} ⪯ S* and PAM.
    - AI is always used for independent production. If z_AI ∈ W it is used as a worker; if z_AI ∈ S, as a solver.
    - r* = z_AI.
    - Wages: w*(z) = z_AI(1 − 1/n(z)) on W_a*; w*(z) = n(z_AI)(z − z_AI) on S_a*.
  - **Prop. 3 (occupational displacement):**
    - "Basic" AI (z_AI ∈ int W) moves humans from routine work to problem-solving: W* ⊂ W, S* ⊃ S.
    - "Advanced" AI (z_AI ∈ int S) moves them the opposite way.
  - **Prop. 4 (matches and spans):**
    - Basic AI lowers the productivity of remaining human workers, since the best solvers shift to supervising AI. It raises the span of solvers with e(z) < z_AI and lowers it for e(z) > z_AI.
    - Advanced AI raises all remaining solvers' spans.
  - **Prop. 5 (income):** total output and labour income rise. Winners exist only at the extremes. Winners at the top always exist (for z_AI < 1 and h < h₀). Winners at the bottom exist iff z_AI exceeds a threshold. The person with knowledge z_AI always loses.
  - **Prop. 6 (nonautonomous AI):**
    - Unique, efficient equilibrium with r = 0. AI is unused if z_AI ≤ w(0).
    - (1) Output is strictly higher with autonomous AI.
    - (2) Nonautonomous AI creates losers.
    - (3) The least knowledgeable prefer nonautonomous AI.
    - (4) The most knowledgeable prefer autonomous AI.
  - fn.19: if z_AI = 1 ("superintelligent"), the most knowledgeable humans lose.
  - Policy: regulating autonomy trades output against inequality (§VII).
- **Driving assumptions:** Garicano tacit-knowledge escalation with receiver-borne cost h; single escalation (≤ 2 layers); AI is a perfect substitute for a human of equal knowledge (autonomous case); a single homogeneous AI; compute abundant relative to human time but opportunities more abundant still; knowledge perfectly observable; no AI errors, no verification, no misalignment; competitive markets.
- **Limits / counterexamples stated by authors:** the two-layer restriction (they say it adds an implicit escalation cost, fn.21–22, p.3793); extreme autonomy cases only; one AI; limitations "discussed in the appendix" (not on file). Not stated by them but important for us: **there is no oversight requirement at all.**
- **Lower bound on human time growing with scale?** **No.**
  - Human time enters only as (a) the solver constraint h·n·(1−z) = 1 and (b) the economy-wide unit mass of humans.
  - AI independent producers scale output linearly in compute with **zero** human input. Total output is ∫_I z dG + z_AI·m_i + …, so the AI-only term grows with m without bound until opportunities bind.
  - For AI workers that *do* escalate, human solver time per AI agent is h(1 − z_AI). This is a fixed per-unit escalation fraction, exactly what plan C4 warns against treating as fundamental.
  - The model therefore implies that human time is a bottleneck only for *the share of problems harder than z_AI*. The economy can scale AI-only production without humans. It is consistent with, rather than a refutation of, unbounded one-"person" (indeed zero-person) firm output, subject to z_AI < 1 output loss per problem.
- **Relation to plan:** 9.1, 9.2, C4, D1, §11.1 positioning · overlap = **medium** (economic framing), **low** (formal content) · It is the closest economics prior art on "AI agents + scarce human time + hierarchy". But human time is scarce only for exception-solving knowledge above z_AI, never for authorisation, preference input or verification. It derives no growing lower bound on human input and in fact permits human-free AI production.
- **Usable for us:**
  1. **Must cite and position against.** Our C/D theory supplies the missing reason humans stay necessary when z_AI → 1 (private principal preferences and decision entropy, verification), which their model lacks. In their model, at z_AI = 1 humans are simply displaced.
  2. Their bA-firm span n(z_AI) = 1/[h(1 − z_AI)] is a clean "humans supervise AI workers" achievability formula. Human time per unit of AI activity is h(1 − z_AI), which → 0 as z_AI → 1. This is a direct **counterexample family for C4/9.1**: if the only reason for escalation is AI ignorance, the human requirement vanishes with capability.
  3. The autonomy dichotomy (coworker vs. copilot) and the output-vs-inequality result are useful for 9.2 economic discussion.
  4. The compute-abundant / human-time-binding assumption is the same regime the plan targets. Adopt their wording and condition (fn.14) as the regime definition.

---

### Garicano & Rossi-Hansberg (2015) — Knowledge-Based Hierarchies: Using Organizations to Understand the Economy
- **File:** Garicano-RossiHansberg_2015_Knowledge_Based_Hierarchies_Using_Organizations_Understand.pdf · **Venue/ID:** the file is **CEP Occasional Paper 43 (LSE), October 2014**, the working version of *Annual Review of Economics* 7 (2015): 1–30. Text and section numbers may differ slightly from the published version.
- **Type:** survey (of knowledge-hierarchy theory and empirics)
- **Question:** How does embedding the organization of knowledge (who learns what, who asks whom, how many at each layer) into equilibrium models explain wage polarisation ("shadow of superstars"), firm size and growth, layers, trade/offshoring and ICT effects?
- **Agents & information structure:** the Garicano (2000) technology as in the entry above. The survey extends it to:
  - Caliendo & Rossi-Hansberg (2012) cost minimisation
  - Garicano & Rossi-Hansberg (2004) two layers with heterogeneous exogenous skill and team size n = 1/[h(1 − z_p)]
  - Garicano & Rossi-Hansberg (2006) multiple layers, heterogeneous ability, endogenous knowledge
  - Fuchs–Garicano–Rayo (two-sided adverse selection)
  - Garicano & Rossi-Hansberg (2012) dynamics (exploitation vs. radical innovation)
  - Antràs–Garicano–Rossi-Hansberg (offshoring)
- **Authority / human role:** managers/solvers handle exceptions; CEOs/entrepreneurs are top solvers. No oversight or verification.
- **Resources constrained:** individual time (the binding reason for hierarchy: "knowledge is embedded in individuals who have limited time", p.2); learning cost c (or ability-dependent t^{−α}); communication cost h.
- **Main results (as surveyed):**
  - **Caliendo–Rossi-Hansberg cost function (§3.2, eqs. 3–7):** min Σ_l n_l(c z_l + w) s.t. F(Z_L) n₀ ≥ q and n_l = h[1 − F(Z_{l−1})] n₀.
    - **Without a top-layer constraint the cost is linear in q:** the optimal organization is simply replicated, a "corner shop uses a few minutes of Walmart's organization" (p.19).
    - **With the integer constraint n_L = 1 (one non-replicable CEO, because tacit knowledge cannot be cloned)** the cost function is U-shaped. Minimum efficient scale rises with layers, and growth beyond it requires adding layers.
    - When firms add a layer they *lower* the knowledge and wages of all pre-existing layers.
  - GRH (2004): positive one-to-many sorting. Lower h raises inequality at the top and lowers it among workers ("shadow of superstars").
  - GRH (2006): unique equilibrium with positive sorting, increasing convex wages, stratification. Communication technology vs. information technology have opposite effects on inequality, layers and firm size. Lower knowledge cost unambiguously decreases firm size and layers and empowers workers.
  - Empirics (§6):
    - Caliendo–Monte–Rossi-Hansberg on French firms (553k firm-years): more layers go with larger firms; adding a layer lowers wages in the pre-existing layers.
    - Garicano–Hubbard on US law firms: more associates per partner goes with higher earnings, plus stratification.
    - Bloom et al. (2014): network/communication technology centralises; ERP/CAD (information technology) decentralises.
- **Driving assumptions:** as in Garicano (2000), plus competitive assignment markets. The firm boundary is set by the n_L = 1 top constraint.
- **Limits / counterexamples stated by authors:** needs dynamics, career paths, policy evaluation and causal evidence (§7). Firm boundary is only a modelling device ("nothing … requires the exchange of knowledge in a hierarchy to take place within a firm").
- **Relation to plan:** 9.2 (firm-scale economics), 9.1, C4, §11.1 · overlap = **low–medium** · The survey makes explicit the mechanism by which a *single non-replicable top human* bounds a firm's scale at a given number of layers. That is the closest classical analogue of "one-person firm" limits. But the bound is relaxed by adding layers (more humans), with no information-theoretic floor, and it disappears if the top's knowledge is replicable. AI is exactly such replication (cf. Ide–Talamàs).
- **Usable for us:**
  1. The **n_L = 1 top-layer constraint plus layer addition** is the economics template for 9.2: with a single human at the top and fixed (c, h, λ), output at L layers is bounded by the top's time, 1 = h[1 − F(Z_{L−1})] n₀. Scaling requires either more layers (more humans) or lowering escalation 1 − F(Z_{L−1}). Our C/D results could be framed as showing when 1 − F cannot be driven down, because some decisions are irreducibly the principal's.
  2. The "linear cost without top constraint" remark is a crisp statement that **replicability of top knowledge removes scale limits**. Cite it as the counterexample regime the plan must rule out.
  3. The survey is a good pointer list for the remaining knowledge-hierarchy literature: Caliendo & Rossi-Hansberg 2012; GRH 2004/2006/2012; Fuchs–Garicano–Rayo 2015; Garicano & Van Zandt 2013 review; Bloom et al. 2014. GRH 2006 is already on file.

---

#### Cross-paper answer to the special focus (C4 / 9.1 / 9.2)
- **Radner** derives scale-growing *processor* lower bounds valid for every network: P ≥ N/T (linear) and C ≥ 1 + log₂N (log). These are architecture-free, which is the form 9.1 wants. But they bound generic unit-capacity processors computing an exact associative function, not humans. They transfer to humans only if every item must pass through a human.
- **Garicano**, **GRH** and **Ide–Talamàs** have human-time constraints of the form h × (escalated volume) ≤ human time. The escalation fraction is a model primitive ((c, h, λ), or z_AI). It is optimal within the referral-hierarchy class, not a lower bound over all architectures. As AI knowledge or cheap knowledge drives escalation down, the human requirement per unit of activity → 0. Ide–Talamàs explicitly allow AI independent producers with zero human time.
- **None of the four derives a lower bound on human time or attention that grows with organizational scale from informational primitives.** That gap is the plan's C4/9.1 contribution and remains open in this group.

## G1b — Information-processing models of organizations and hierarchies

Reader notes: All five PDFs are the correct papers. Galbraith (1974) is an image-only scan (pdftotext gives only the INFORMS cover page). I OCR'd it with tesseract (pages 2–11); the OCR text is clean and complete. Geanakoplos–Milgrom is an OCR'd 2003 scan. Its displayed equations are partly garbled in the text layer, so I checked eqs. (18)–(20) against page images. In Prat (1997), inequality symbols are lost in the text layer. I reconstructed them from context and the proof logic, and flag this where it matters.

---

### Geanakoplos & Milgrom (1991) — A Theory of Hierarchies Based on Limited Managerial Attention
- **File:** Geanakoplos-Milgrom_1991_theory_hierarchies_based_limited_managerial_attention.pdf · **Venue/ID:** J. Japanese and International Economies 5(3):205–225 (also Cowles Foundation DP 775)
- **Type:** formal theory (team theory with costly attention)
- **Question:** Why do multi-manager hierarchies exist? What limits their depth and size, and which managers belong at the top, when the binding constraint is each manager's limited time to absorb information (Simon's "attention is the chief bottleneck… narrower… at the tops of organizations")?
- **Agents & information structure:** Team with a common objective and no incentive conflict. Manager with ability vector α and time τ: allocating time τ_i to source i yields partition I_i(α_i τ_i), which gets finer in α_i τ_i. Acquiring information is the only time-consuming activity. Section III: only the *surface* content of messages is free. Inferring a superior's information from an order (e.g., a production target) costs attention, which gives "commands" and idiosyncratic subgoals a role. Section IV is a quadratic resource-allocation tree. Each non-chief manager receives one target x_M from its boss and splits it among subordinates. Every manager samples a "database" in which attention τ_t to shop t yields a normal signal of γ_t with precision ∝ α τ_t (Brownian-motion sampling, footnote 1). Communication is one-way and top-down (targets/resources). There is no upward summarization except through the manager's own sampling.
- **Authority / human role:** The chief executive allocates targets and resources down a tree, and each manager decides for its own unit. There is no separate human principal; everyone is a human manager. An organization designer chooses the hierarchy, managers, and attention allocation.
- **Resources constrained:** Managerial attention/time (τ̄ per manager), ability α (processing speed), managerial wage w(α,τ), and decision deadlines t_i. Communication itself is free, but interpreting subtle content is costly.
- **Main results:**
  - Prop 1 (Necessity of asymmetric information): every hired manager must make some decision at a time when no other manager is better informed.
  - Prop 2 (Superadditive returns to ability/time): w(α,τ)+w(β,τ) ≤ w(α+β,τ) and w(α,τ)+w(α,τ′) ≤ w(α,τ+τ′). One full-time manager is worth more than two half-time ones.
  - Prop 3: with 1-D ability, convex wage, and *serial* processing (decision i must precede the start of processing for its successors), the optimum has α_i ≥ α_j whenever i precedes j, so the ablest managers go at the top. In serial processing, the marginal value of time (net of wages) "at least doubles with each step up the hierarchy" when each manager has ≥2 subordinates (p. 210).
  - Prop 4 / Cor 1 / Prop 5: these decompose savings. Under the sufficiency condition (each manager's information is sufficient for its superior's, e.g. "executive summaries" of lower-level reports, p. 217), total expected cost equals the zero-information cost minus a sum over managers of savings that depend only on that manager's own information.
  - Prop 6: attention is allocated by a Lagrangian "target precision" rule (17).
  - Cor 2 (symmetric case): savings of a manager over n shops = (n−1)Bβ/[r(n+β)], where β = ατ̄/r (attention relative to prior precision). These have increasing returns to scale in (n, τ̄).
  - Prop 7: optimal span of control N(κ,β) = β(1+κ)/(β−κ)·(1+√(1+(β−κ)/(1+κ))) with κ = wr/B. The span is increasing in κ and U-shaped in β, and no managers are hired if w ≥ Bβ/r.
  - Props 8–9: the marginal value of ability falls with prior precision and with information-system quality. Better information systems give wider spans.
  - **Cor 3 (top-of-hierarchy bound), eq. (20):** savings attributable to a manager M with N_M direct subordinates over n_M shops (no aggregates available) = Bβ(N_M − 1)/[r(n_M + β)]. This tends to 0 as unit size n_M/N_M → ∞. So "for any positive wage w, there is a limit to the size of the units that can be profitably incorporated into a larger organization." The result survives aggregates that only raise the top manager's processing rate by a fixed factor (p. 222).
  - Conclusion (p. 224): with serial processing "the costs of management rise exponentially up the hierarchy… so it is unlikely that top-level management can profitably participate in serial decisions."
- **Driving assumptions:** Team objective (no incentives). Quadratic costs, independent normal shop parameters, and sampling precision linear in attention. A strict tree with one boss each. Attention is the only time cost. The sufficiency condition is needed for Prop 5's decomposition, and managers minimize their own unit cost (no designed subgoals) in Section IV.
- **Limits / counterexamples stated by authors:** No general rule puts the ablest manager at the top: comparative advantage can favor lower jobs, and allocating research funds can need less ability than research. The form of (20) depends on the absence of reliable aggregates, and "good aggregates" (e.g., prices; Milgrom–Weber) could remove the limit. Markets or multi-boss structures are not compared, and incentives are ignored. Subgoal manipulation is acknowledged as possibly better but complex.
- **Relation to plan:** A1, A3, C2/C4, 9.1, (B) · overlap = low–medium. It is the classical economic statement that a fixed-attention top manager's contribution vanishes as the organization scales: Cor 3 is a "bounded executive" result. But the measure is cost savings in a Gaussian sampling model, not decision information, and there is no human principal whose intent must be transmitted.
- **Usable for us:** (i) Cite as the canonical attention-limited-executive model. Cor 3 / eq. (20) is a concrete scaling law: with no sufficient aggregates, the top manager's value goes to 0 as span grows. That is the *opposite direction* from our C-claim (human input required grows) and motivates H0/H2. Executives become irrelevant rather than overloaded, unless they must supply non-aggregatable information. (ii) The "aggregates not too good" caveat is exactly our A2/C3 question: when do compact sufficient statistics exist? (iii) Section III (costly inference of subtle content in orders, need for explicit subgoals) is a precursor to reusable-policy and instruction compression (C4 counterexamples). (iv) The serial-processing result (top delays propagate, marginal value of top time doubles per level) can feed a D1-style queueing/delay argument for executive bottlenecks.

---

### Bolton & Dewatripont (1994) — The Firm as a Communication Network
- **File:** Bolton-Dewatripont_1994_Firm_Communication_Network.pdf · **Venue/ID:** Quarterly Journal of Economics 109(4):809–839, doi:10.2307/2118349
- **Type:** formal theory (network design under processing and communication costs)
- **Question:** Which fixed communication network minimizes labor time per processed unit of information, when specialization lowers processing cost but communication (reading) is costly?
- **Agents & information structure:** Identical agents from a large pool. Continuous time, with a stationary flow of "cohorts" of M items each, value R per cohort. All items of a cohort must be processed, and the cohort is processed only when one agent has absorbed all M items (after processing and report aggregation). Communication: if agent i sends a report of m_i processed items to j, *reading time* is C(m_i) = τ(λ + a m_i), with λ + a < 1. Condensed reports give increasing returns, and Radner/Van Zandt is the special case a = 0. Returns to specialization: unit processing time τ(x) falls with frequency x. The network is fixed once and for all (no rotation), one-shot per cohort, and acyclic. Agents are paid only for time worked.
- **Authority / human role:** None in the authority sense: "there is no relation of authority between agents" (p. 820). The receiver is interpreted as the superior. The top agent is the one who absorbs everything, and there is no principal.
- **Resources constrained:** Agent time per cohort (workload ≤ T*), processing time τ(x), fixed per-link cost λ, and variable per-item reading cost a. Delay is discussed (II.2) but deliberately de-emphasized in favor of throughput.
- **Main results:**
  - Workload: v(x)[y_i + n_i λ + a M_i], where y_i are raw items, n_i reports read, and M_i the total content read.
  - Prop 1: in any efficient network, an agent in layer h ≥ 2 has workload ≥ T* − λ, and an agent in layer h ≥ 1 has workload ≥ T* − 1 + a. *Delegation occurs only under overload.*
  - Prop 2: under Property (U) (reports are not disaggregated), nonpyramidal networks are (weakly, and strictly if h > 1) dominated by pyramidal ones, so each agent reports to one superior.
  - Prop 3: no group of n agents with a common superior can be merged into n−1.
  - Prop 4: in an efficient pyramid, the smallest report received by any agent exceeds the largest received by any of its subordinates. Higher layers read more aggregated reports, and spans of control shrink going up (footnote 17).
  - Prop 5: if bottom agents have equal load, skip-level reporting is at most one layer.
  - Prop 6: gives the condition under which a conveyor belt (comm. cost (M−1)λ) beats a regular pyramid (comm. cost (M + n^{H−1}+…+n)λ) under full specialization with a = 0.
  - Prop 7: regular pyramids with >3 layers and full workloads do not exist when a > 0 (integer problems).
  - Prop 8: when they exist (bottom agents process one item, full workloads), regular pyramids strictly dominate all networks with the same throughput.
  - Organizing principles (Section IV): minimize communication links, and minimize the average number of transits per item to the top.
- **Driving assumptions:** Information overload (the flow can never be fully processed). A single agent must absorb the whole cohort (full centralization of information is required). Linear reading cost per item. Stationary environment, fixed network, no incentives, and pay only for hours worked.
- **Limits / counterexamples stated by authors:** Ignores delay (acknowledged as relevant), rotation of tasks, incentives, and motivation. Integer constraints are endemic, so very regular pyramids are unlikely to be efficient. They cannot determine whether integer problems ever arise in Prop 2 without Property (U). Real organizations reflect many other factors.
- **Relation to plan:** A1, A3, B, E, 9.1 · overlap = low–medium. It formalizes the pyramid as a communication-cost-minimizing aggregation tree with reading cost per item, which is relevant to our hierarchy and summary model. But it assumes lossless, perfectly aggregatable reports, and the required information at the top is fixed by assumption ("one agent must absorb all items"). It derives no information-theoretic bound.
- **Usable for us:** (i) The reading-cost function τ(λ + a m) is a ready-made "executive load" primitive. **Inference (mine, not stated as a theorem in the paper):** because the top agent must read reports containing the whole cohort, its per-cohort workload is ≥ λ·(#reports) + a·(M − y_top). With a > 0, top load grows linearly in M unless reports are condensed (a → 0). So a > 0 is exactly a "non-compressible summary" assumption, and the paper's own Prop 7 shows a > 0 breaks regular scaling. This maps onto our A2 (when summaries can't compress) versus H0 (a = 0 aggregatable sums). (ii) Prop 4 (higher layers read larger, more condensed reports; narrower spans at the top) gives a structural prediction for agentic hierarchies. (iii) Property (U) (no disaggregation of summaries: "if the message is the sum of n numbers, it is not possible to recover exactly all n numbers") is the deterministic analogue of our A1/A2 irrecoverability, which we can cite as precedent. (iv) The gap it leaves: no distortion or noise, no unknown future queries, no human principal.

---

### Prat (1997) — Hierarchies of Processors with Endogenous Capacity
- **File:** Prat_1997_Hierarchies_Processors_Endogenous_Capacity.pdf · **Venue/ID:** Journal of Economic Theory 77(1):214–222 (Note), article ET972330
- **Type:** formal theory (short note)
- **Question:** In Radner's (1993) one-shot associative-aggregation hierarchy, how should processor capacities (abilities) be distributed across levels when capacity is a choice variable with an increasing wage w(k)?
- **Agents & information structure:** A batch of N real numbers arrives at time 0, and the hierarchy must compute their sum (any associative binary operation). A processor of capacity k takes k items at t and outputs 1 item at t+1. The levels are time steps, so delay = number of levels L, and revenue is R(L), strictly decreasing. The hierarchy is a tree, and skip-level reporting is modeled as capacity-1 dummy processors (w(1) = 0). Aggregation is lossless.
- **Authority / human role:** None; these are information processors. The designer chooses L, n_l, and k_{i,l}.
- **Resources constrained:** Processor capacity (items per time unit), wages w(k), and delay L. Profit = R(L) − Σ_l Σ_i w(k_{i,l}), with dynamics N_{l+1} = N_l − Σ_i (k_{i,l} − 1), N_1 = N, N_{L+1} = 1.
- **Main results:**
  - Prop 1: if w has non-increasing differences (w(k+1) − w(k) ≤ w(k) − w(k−1); inequality sign lost in the text layer and reconstructed from the proof), the optimal hierarchy is a single processor of capacity N. This is because Σ w(k_i) ≥ w(N) for any tree, since total capacity K(n,N) = N + n − 1.
  - Prop 2: if w has increasing differences (convex), then for every (R, w, N) some optimal hierarchy satisfies three conditions. (i) Within a level, at most two contiguous capacities are used. (ii) Capacity is nondecreasing in level: min_i k_{i,l} ≥ max_j k_{j,l−1}. (iii) There is no skip-level reporting above level 1. Abler processors go higher.
- **Driving assumptions:** Lossless associative aggregation. One-shot batch. Pay only for active time. Wage depends only on capacity. Integer capacities.
- **Limits / counterexamples stated by authors:** The optimal set can contain several hierarchies, so the properties hold for *some* optimal hierarchy (generic w). The swap argument in (ii) is one-directional (footnote 3). Radner's non-tree networks are not treated.
- **Relation to plan:** 9.1, C2 (weakly), E · overlap = none–low. The executive gets the *highest capacity*, which is consistent with an executive-load bottleneck. But there is no bound on executive load as N grows: with convex wages the top capacity is endogenous and simply bought, and with concave wages a single capacity-N processor is optimal. Nothing information-theoretic is lost.
- **Usable for us:** (i) Prop 1 is a clean statement that *if capacity can be scaled at non-increasing marginal cost, one processor of capacity N is optimal*. This is the H0 / "one-person company" regime in miniature. Our 9.1 argument must therefore assume a hard cap c on human capacity (convex or infinite marginal cost beyond c), and Prat makes that assumption explicit. (ii) Prop 2(ii) ("capacity nondecreasing up the hierarchy") is a formal precedent for placing the highest-capacity node (e.g., the strongest model or human) at the top. Cite alongside Geanakoplos–Milgrom Prop 3. (iii) No delay–quality or distortion results.

---

### Van Zandt (1999) — Real-Time Decentralized Information Processing as a Model of Organizations with Boundedly Rational Agents
- **File:** VanZandt_1999_Real_Time_Decentralized_Information_Processing_Model.pdf · **Venue/ID:** Review of Economic Studies 66(3):633–658
- **Type:** formal theory (with methodological discussion)
- **Question:** How does real-time (on-line) decentralized computation of decision rules differ from batch processing? In particular, can decentralization *increase* the effective staleness of decisions, so that it carries a decision-theoretic cost even when managers are free?
- **Agents & information structure:** Each period t, forecast X_t = Σ_{i∈I} X_{it} (N sales offices) with loss ψ(X_t − A_t). Managers follow Radner-style associative computation. The in-box is an unbounded addressed buffer, and the register (the "brain") holds one value. One operation per cycle reads one report x and computes α0 + α1 x + α2 y. Communication is instantaneous and free at cycle boundaries, but a message must be *read* (one cycle) like any datum. This is the implicit communication cost. Decision procedures are synchronous instruction lists, data arrive continuously, and forecasts can mix data of heterogeneous lags. Section 5 gives an abstract version with "chunks" in a space 𝒳, a binary aggregation ⊕, and unary summarization/discounting maps, explicitly as a proxy for soft-information summaries. It also gives Model B (only reading is constrained, unbounded memory) and Model C (only calculation is constrained, PRAM).
- **Authority / human role:** Managers compute and one sends the forecast to the production office. There is no principal–agent element. Ω is an objective ranking: decreasing in expected loss and in operations or managers, e.g. E[ψ] + pW_t.
- **Resources constrained:** Manager time (cycles), number of operations W_t, number of managers, and computational delay (lags of the data used). Memory is one register in Model A.
- **Main results:**
  - Batch benchmark (Section 3.1, footnote 12, from Radner 1993): with Q managers per forecast, min delay L*(Q) = ⌊N/Q⌋ + ⌈log2(Q + N mod Q)⌉ and min operations W*(Q) = N + Q − 1. Delay falls and cost rises in Q, and with p = 0 maximal decentralization (⌊N/2⌋ managers, log2 N + 1 periods) is optimal.
  - Real-time cost of decentralization (Section 3.2, Examples 3–4): "When a manager listens to a subordinate… the manager forgoes processing raw data that are more recent than any data upon which the subordinate's report is based." Lags {4,3,2,1} (serial) and {3,2,3,2} (parallel) are not ranked.
  - **Theorem 1** (quadratic loss, independent AR(1) processes X_it = γX_{i,t−1} + W_it, cycle = period, managerial costs lexicographic). An optimal procedure exists. (1) If 0 < |γ| ≤ √(1/2), *one manager computes each forecast for any N*. (2) If √(1/2) < |γ| < 1, the number of managers per forecast is O(N). Proof: a bound K(γ) on the reports any manager processes, with unbounded growth relying on the lexicographic cost (footnote 17). The number of managers per forecast is weakly increasing in γ (footnote 18).
  - Prop 1: the optimal computation of each A_t is an "MS network", a tree with the N offices as leaves. Each manager sends one message, messages are processed immediately, and no raw data are processed after any message is.
  - **Section 4.2 aggregation-speed bound:** aggregating k items takes ≥ ⌈log2 k⌉ + 1 cycles, so a decision rule "can use no more than 2^{L−1} observations with a lag of L or less". This holds in Model B as well (footnote 20: the same bound). Consequence (citing Van Zandt & Radner 1998): a large firm cannot replicate several small firms' procedures because re-aggregation adds delay, so "firm size is bounded in the computation problem" whereas returns to scale can be constant or increasing in the sampling problem.
  - Section 4.1: constrained-optimal procedures need not be statistically optimal given the data they use.
  - Section 5.2: results hold as long as reading *or* calculating takes time. With unboundedly rational managers plus transmission delay (N/3 wires), any number of items can be aggregated in constant time, so the bottleneck must sit in the agent's reading or computation, not the channel.
- **Driving assumptions:** Linear decision rules and associative aggregation. Synchronous scheduling with no coordination cost. Free and instant transmission. A one-chunk working memory (Model A). For Theorem 1: independent AR(1) processes, quadratic loss, lexicographic managerial cost, cycle = decision period, and stationarity.
- **Limits / counterexamples stated by authors:** The analysis is mostly by example. Tractable statistics require real-number data, and Theorem 1 cannot be stated for the abstract version. Unbounded growth in managers depends on lexicographic costs. The model is a proxy for soft-information processing, not literal arithmetic, and is not isomorphic to costly sampling or transmission models.
- **Relation to plan:** B, A3, D1, 9.1, (A1) · overlap = medium for B and A3 ("one-shot vs multi-round under deadlines", "joint trade-off among message size, query latency, distortion and workspace"). It already gives a rigorous delay/staleness–decentralization trade-off and a log-depth aggregation bound in a real-time setting. That is not our plan's contribution, but it is prior art we must cite, and our B2 target D ≥ f(B, R, r, T) has a direct classical ancestor here. Overlap with A1 is low: summaries lose *timeliness*, not information (aggregation is lossless).
- **Usable for us:** (i) **Import the aggregation bound**: with one-item-per-cycle reading, at most 2^{L−1} items of lag ≤ L can enter a decision. This is the cleanest classical statement that a top-level decision maker's *timely* information is bounded independent of N, i.e. a deadline-indexed executive capacity. It supports B2 and 9.1 and mirrors our C2 C_H T. (ii) Theorem 1's threshold |γ| = √(1/2) gives an explicit regime split: in fast-changing environments it is optimal *not* to delegate or summarize at all, even with free agents. This is a ready counterpoint to "more agents always help" and fits H2. (iii) Model B versus "unboundedly rational + wires" (Section 5.2) tells us any bound for LLM hierarchies must put the constraint in reading or working memory (context), not in channels. That matches our B framing (context versus retrieval). (iv) Gap: no noise or lossy summarization, no unknown future queries, no human principal or intent fidelity, and no verification.

---

### Galbraith (1974) — Organization Design: An Information Processing View
- **File:** Galbraith_1974_Organization_Design_Information_Processing_View.pdf · **Venue/ID:** Interfaces 4(3):28–36, doi:10.1287/inte.4.3.28 — **image-only scan; read via OCR**
- **Type:** position / conceptual framework (management science), with one small empirical table borrowed from Lawrence & Lorsch (1967)
- **Question:** Why are task uncertainty and organizational form related? What design strategies keep information-processing requirements within capacity?
- **Agents & information structure:** Specialist subunits with interdependent subtasks. Coordination runs through (1) rules/programs, (2) hierarchical referral of *exceptions* to the level with a global perspective, and (3) goals/targets. Lateral channels (direct contact, liaison, task forces, teams, integrators, linking roles, matrix) bypass the hierarchy. The central proposition: "the greater the task uncertainty, the greater the amount of information that must be processed among decision makers during task execution in order to achieve a given level of performance."
- **Authority / human role:** The hierarchy handles exceptions. Upward referral means the top's load is the exception rate, and "as uncertainty increases the number of exceptions increases until the hierarchy becomes overloaded."
- **Resources constrained:** Hierarchical information-processing capacity (exception handling), slack (budget, lead time, inventory), managerial intensity (e.g., 22% of managers in integrating roles in the plastics firm), and symbols transmitted ("information processing resources are consumed in proportion to the number of symbols transmitted").
- **Main results (conceptual, no theorems):** Four design strategies form a hypothesized *exhaustive* set (Fig. 1). Two reduce the need for information processing: (1) slack resources and (2) self-contained tasks. Two increase capacity: (3) vertical information systems (formalized language, replanning frequency, decision-maker support, "assistants-to", computers) and (4) lateral relations. "The task information requirements and the capacity of the organization to process information are always matched. If the organization does not consciously match them, reduced performance… will occur." "Not to decide is to decide": the default strategy is slack, i.e. lower performance. A possible fifth strategy is to shape the environment. Lawrence–Lorsch table: the share of new products (35% / 20% / 0%) tracks the use of lateral devices and the share of integrators (22% / 17% / 0%).
- **Driving assumptions:** Simon/March cognitive limits. The critical limiting factor is the ability to handle "non-routine, consequential events that cannot be anticipated". Exceptions are routed upward. Processing cost is proportional to symbols.
- **Limits / counterexamples stated by authors:** The strategies are hypothesized, not proven, to be exhaustive. Vertical information systems work if data are formalized and quantifiable, but for qualitative or ambiguous data "it may prove easier to bring the decisions down to where the information exists." Every strategy has costs (slack lowers performance, self-containment loses specialization and scale, lateral relations raise managerial intensity).
- **Relation to plan:** C1–C4, D1, 9.1, H0/H1/H2 · overlap = low (conceptual ancestor, no formal results). Galbraith's "exception rate × hierarchy capacity" is the informal version of our D1 (Nλqτ ≤ H) and C2 (C_H T ≥ H(A*|Z)). His four strategies map one-to-one onto the plan's counter-mechanisms. Rules and goals = reusable policies (C4 counterexamples / H0). Slack = relaxing D or δ. Self-containment = decomposition (E). Vertical information systems = side information Z and decision support. Lateral relations = escalation that bypasses the top.
- **Usable for us:** (i) Cite as the origin of the "information-processing demand must equal capacity, else performance degrades" principle. The trade-off "reduced performance standards happen automatically" is exactly the distortion-for-capacity trade in R_H(D) ≤ H C_H T. (ii) The claim that exceptions grow with uncertainty and overload the hierarchy is the informal H1 claim our C4 must prove rather than assume. The plan already warns against assuming a fixed escalation fraction, and Galbraith is the canonical example of that assumption. (iii) The exhaustive-strategies list can serve as a checklist of mechanisms our counterexamples (H0) must cover.

## G2 — Authority, delegation, communication, and how economists allocate decisions between humans and AI

Reader notes. All 8 PDFs were extracted with `pdftotext -layout` (text in `txt_G2/`). I read the abstract, introduction, model, every proposition statement and the discussion/conclusion of each paper. Page numbers are journal pages where the PDF has them: Dessein 2002, Aghion–Tirole 1997, Crémer–Garicano–Prat 2007, Dessein–Santos 2006. Otherwise they are manuscript pages.

Notation bridge used throughout. The plan's Θ is private information on the human side (preferences, judgment). Z is the AI-side information. H(A*|Z) is the residual decision entropy and C_H T is the human input budget.

A recurring point: in the classic delegation papers (Dessein 2002, Aghion–Tirole 1997, ADM 2008) the *principal is the uninformed party* and the *agent holds the local state*. That is the reverse of the plan's C-package, where the human principal holds Θ. These papers therefore speak mainly to the *upward* channel (the agent reports to the human: escalation, summaries, review). They speak to the downward Θ channel only through the "loss of control" or bias term.

---

### Dessein (2002) — Authority and Communication in Organizations
- **File:** Dessein_2002_Authority_Communication_Organizations.pdf · **Venue/ID:** Review of Economic Studies 69(4), 811–838
- **Type:** formal theory
- **Question:** Should an uninformed principal keep authority and consult a better-informed but biased agent (cheap talk), or delegate the decision outright? Delegation is studied as an *alternative to communication*.
- **Agents & information structure:** The agent privately observes state m ∈ [−L, L] with prior F. The agent's information is soft and unverifiable. Projects are non-contractible. Communication is one-shot Crawford–Sobel cheap talk. Every equilibrium is a partition of [−L, L] with N ≤ N(b) cells (Prop. 1, p. 818).
- **Authority / human role:** The principal holds formal authority over the critical resources and can delegate it unconditionally ex ante. The paper also studies delegation to an intermediary with bias between the two parties (Sec. 6) and delegation with a principal veto, the "closed rule" (Sec. 7).
- **Resources constrained:** The binding constraint is *incentive-limited information transmission*. There is no bandwidth or attention constraint. The agent's bias b > 0 (y = m + b under delegation) is constant.
- **Main results:**
  - Lemma 1 (p. 820): with a uniform prior, each partition cell is 4b longer than the one before it: a_{i+1} − a_i = a_1 − a_0 + 4ib. Average cell size satisfies Ā(b) ≥ 2[N(b) − 1]b (eq. 6).
  - Our derivation, not stated in the paper: summing the cells gives N(N−1) ≤ L/b. The number of distinguishable messages is therefore about √(L/b), so per-decision upward information is at most about ½ log₂(L/b) bits.
  - Prop. 2 (p. 821): with a uniform prior, the principal prefers delegation to communication *whenever informative communication is feasible*.
  - Cor. 1 (p. 821): she delegates iff b ≤ b₀, where ℓ(b₀) = (1/L)∫₀^L ℓ(m) dm. The threshold b₀ rises with the agent's informational advantage σ_m² and goes to infinity as σ_m² does.
  - Prop. 3 (p. 822): for any F, lim_{b→0} E|y* − m| / b = ∞. As the bias vanishes, keeping control and communicating is infinitely worse than delegating.
  - Prop. 4 and Cor. 2 (pp. 823–4): with a symmetric F, communication beats delegation if ∫ℓ(|m|)dF ≤ ℓ(b). Under quadratic loss this holds when σ(m) < b, i.e. when the principal's prior is already tight.
  - Simulation with truncated normal priors and quadratic loss (p. 824): delegate iff b < 0.955σ. Communication wins only when it is nearly uninformative (the same recommendation in over 98% of states, p. 813).
  - Prop. 5 (Sec. 6): uniform [0, 1] prior and quadratic loss.
    - b ≤ 1/6: delegate to the agent.
    - b ∈ (1/6, √2/4): delegate to an intermediary with bias b_I* ∈ (0, b).
    - b > √2/4: neither delegate nor communicate.
  - Props. 6–7 (pp. 828–9): keeping a veto (the closed rule) is strictly worse than pure delegation iff b ≤ (L − y₀)/3. In the leading example it is worse iff b < 1/4. A veto adds variance without reducing the mean bias.
- **Driving assumptions:**
  - The bias is known, constant and systematic.
  - Information is soft.
  - Actions and transfers are non-contractible.
  - Delegation is unconditional.
  - There is a single decision and a single agent.
- **Limits / counterexamples stated by authors:**
  - Sec. 8.1: profit sharing lowers the bias and so complements delegation.
  - Sec. 8.2: if the bias is random and symmetric (unbiased in expectation), keeping control with rubber-stamping can beat delegation (citing de Garidel-Thoron & Ottaviani). Repeated interaction and reputation can discipline a delegated agent.
  - Sec. 8.3: with *hard* (certifiable) information the trade-off can tilt sharply toward communication (citing Seidmann–Winter).
- **Relation to plan:** C2, C4, H0, D1, A2 · overlap = **medium** (a mechanism for C4 counterexamples; nothing in the plan is pre-empted).
  - Dessein shows formally that the principal can drive her *incoming* information to zero by delegating. The price is a fixed per-decision distortion ℓ(b), not a growing information requirement.
  - In the plan's terms: if the misalignment loss ℓ(b) ≤ D, then R_H(D) = 0 for that decision class and the human requirement is O(1) regardless of how large H(A*|Z) is.
  - The plan's C2 bound only bites when D is below the distortion attainable from (Z, AI bias) alone.
- **Usable for us:**
  1. A clean C4 counterexample class: "delegable decisions" whose total loss is K·ℓ(b), feasible under a per-decision normalised distortion target D ≥ ℓ(b) with zero human bits. The plan should formalise the condition D ≥ D_deleg := min over AI-only policies of E[L].
  2. The cheap-talk partition bound (about √(L/b) cells) is an *incentive-limited channel capacity* for AI→human escalation. If AI agents are misaligned, more channel capacity does not help (relevant to D and A2).
  3. "Veto is worse than delegation for small bias" (Props. 6–7) is a direct economic argument against approval-gate oversight. It bears on the plan's distinction between approval of actions and outcome fidelity (§3.2).
  4. Gap: there are no many-decision or capacity-limited principal results. Dessein never bounds the principal's time.

---

### Aghion & Tirole (1997) — Formal and Real Authority in Organizations
- **File:** Aghion-Tirole_1997_Formal_Real_Authority_Organizations.pdf · **Venue/ID:** Journal of Political Economy 105(1), 1–29 (Harvard DASH copy; journal pagination is preserved)
- **Type:** formal theory
- **Question:** How does formal authority (the right to decide) relate to real authority (effective control), and when should formal authority be delegated?
- **Agents & information structure:**
  - There are n ≥ 3 projects with payoffs unknown to both parties.
  - The agent learns all payoffs with probability e at cost g_A(e); the principal does so with probability E at cost g_P(E). The default timing is simultaneous search.
  - Congruence parameters: α is the probability that the agent's preferred project is also good for the principal; β is the reverse.
  - Communication is a recommendation, with hard or soft information. It is one-shot.
- **Authority / human role:**
  - Under P-formal authority, an *uninformed* principal optimally rubber-stamps the agent's proposal. The agent then has real authority.
  - Under A-formal authority (delegation), the principal cannot overrule.
  - Intermediate forms: contingent delegation (ex-post validation at cost c) and delegation to an intermediary (Sec. IV.D).
- **Resources constrained:** Principal attention/effort is modelled as a convex cost g_P(·). In Sec. V.A it is shared across m subordinates as g_P(Σ_i E_i). There is no hard capacity.
- **Main results:**
  - Eqs. (5)–(8), pp. 10–11: the two reaction curves give a trade-off between initiative and loss of control. The principal's monitoring E crowds out the agent's initiative e.
  - Delegation gives E^d < E and e^d > e (p. 11).
  - Remark, p. 12: delegated activities use less of the scarce, unpriced principal attention, so internal activities should face a higher hurdle rate.
  - Participation view, eq. (9), p. 13: decision k is delegated iff b_k(1 − β_k)/[B_k(1 − α_k)] exceeds a multiplier threshold. Delegate decisions that matter little to the principal, where the agent is trustworthy, or that matter a lot to the agent.
  - Span of control (Sec. V.A, pp. 19–20):
    - With m identical subordinates, the principal's attention per subordinate E(m) solves (1 − αe)B = g_P′(mE).
    - The optimal m satisfies eq. (17). It is "always optimal for the firm to be in a situation of overload" (p. 20), because overload credibly commits the principal not to interfere and so encourages initiative.
    - Dynamic remark: fast growth means overload and loss of control; slow growth stifles initiative.
  - Sec. IV.E: formal authority affects how much the agent communicates. With low congruence (β < e), a subordinate withholds information, while an independent agent communicates more.
  - Summary (Sec. VI): real authority for subordinates is favoured by large span of control, urgency, a reputation for moderate interventionism, performance measurement, and multiple principals.
- **Driving assumptions:**
  - Information acquisition is binary: an agent is fully informed or not at all.
  - The agent is infinitely risk-averse, so there are no monetary incentives (relaxed in Sec. V.B).
  - Contracts are incomplete.
  - The "relevant projects" payoff structure means the uninformed principal always rubber-stamps.
- **Limits / counterexamples stated by authors:**
  - The paper calls itself "only a first step" (Sec. VI).
  - Rubber-stamping by an uninformed principal follows from the particular payoff structure. With a third relevant project that harms the principal, she can use formal authority to extract information (fn. 8).
  - The timing (simultaneous vs sequential search) is left for future work.
- **Relation to plan:** 3.2 (definitions of control), 9.1, D1, C2 · overlap = **medium**.
  - The formal-vs-real authority distinction is the economic forerunner of the plan's caution that "approval of specified actions" is not "outcome fidelity" (§3.2). An overloaded principal keeps formal approval rights but has real control only with probability E(m), and E(m) falls as m grows.
  - Sec. V.A is a fixed-capacity-principal scaling model. Growing m does *not* make the organisation infeasible. It shifts real authority downward, so loss of control (distortion) rises.
  - This is exactly the alternative to the 9.1 "impossibility" framing: with a fixed human capacity, D rises with s instead of the human requirement H* rising.
- **Usable for us:**
  1. Must be cited for the formal/real authority split. The plan's governance condition 𝒢 should state whether control means formal approval or real (informed) control.
  2. The span-of-control model is a ready template for "fixed human, growing m" in which the outcome is graceful degradation, not infeasibility. Our 9.1 theorem must hold D fixed to get a capacity lower bound; AT show what happens when D is free.
  3. "Overload is optimal" is a direct counterpoint to treating a saturated human as a failure.
  4. Gap: no information-theoretic quantity. The informedness probability E is not tied to bits, and there is no lower bound.

---

### Crémer, Garicano & Prat (2007) — Language and the Theory of the Firm
- **File:** Cremer-etal_2007_Language_Theory_Firm.pdf · **Venue/ID:** Quarterly Journal of Economics 122(1), 373–407
- **Type:** formal theory
- **Question:** What do efficient technical languages ("codes") look like, and how do they interact with organisational scope (integration, separation, or hierarchy with a translator)?
- **Agents & information structure:**
  - A salesman observes an event x ∈ X with frequency f_x. The salesman and the engineer share a code: a partition {W_1, …, W_K} of X.
  - The salesman sends one word, and the engineer pays a diagnosis cost d(n_k) that increases in the word's breadth n_k = |W_k|.
  - Communication is one-shot. Codes are fixed ex ante.
- **Authority / human role:** None. The model is team-theoretic with common payoffs. Hierarchy appears only as a *translator* (Sec. III.C).
- **Resources constrained:** Bounded rationality is a *cardinality* cap: each agent can learn at most K words. The cost is the expected diagnosis cost D(C; f) = Σ_k p_k d(n_k).
  - **This is not an entropy or Shannon-capacity constraint.** Footnote 7 explicitly contrasts the model with Shannon: "the transmission cost is given, but the sender is prevented from transmitting all the information."
  - Our observation, not the authors': if d(n) = log n and f is uniform within words, D(C) equals H(X | word). The K-word cap is a fixed-rate (log₂ K bits) quantiser.
- **Main results:**
  - Prop. 1 (p. 380): in an optimal code, broader words describe less frequent events.
  - Prop. 2 (p. 381): if d is convex, broader words are used less often.
  - Def. 1 and Prop. 3 (p. 382): define "more complex" by a majorization-like ordering of the event distribution. The minimal diagnosis cost is weakly increasing in complexity, and is highest for the uniform distribution.
  - Prop. 4 (p. 383): going from 1 to K words helps simple environments more. Going from K words to perfect communication helps complex environments more.
  - Prop. 5 and Cor. 1 (pp. 384–5): an engineer speaking with two salesmen uses one common code (no dialects), optimal for the mixture distribution.
  - Lemma 1 (p. 389): D* is concave in the distribution, D*(αf_A + (1−α)f_B) ≥ αD*(f_A) + (1−α)D*(f_B). Merging units with different event distributions therefore worsens within-unit communication.
  - Prop. 6 (p. 390): integration becomes relatively more profitable as the diagnosis cost λ falls, synergy q_C/q_NC rises, or the units become more homogeneous.
  - Prop. 7 (p. 392): for a translator cost μ ∈ (0, μ*), the optimal form is integrated for λ < λ_IH(μ), hierarchical (translator) for intermediate λ, and separated for λ > λ_HS(μ).
  - Sec. IV: falling diagnosis/search costs (IT) mean common codes replace hierarchies, giving delayering and horizontal integration.
- **Driving assumptions:**
  - Common interests.
  - Codes are partitions.
  - The translator searches without error and has zero diagnosis cost, so there is no translation loss.
  - The setting is static, with exogenous f.
- **Limits / counterexamples stated by authors:**
  - Sec. V: dynamics (a conjectured U-shape between environmental persistence and code persistence), strategic code adoption, and labour-market portability are open.
  - The paper proposes a hard/soft information interpretation: a word is hard information, while the event within the word is soft and costly to recover "along a chain of command or across a long distance."
- **Relation to plan:** A1, A2, E, B · overlap = **low–medium**.
  - It gives a coarse-code (fixed codebook) model of inter-unit communication and a "translator layer" view of hierarchy.
  - Because translators are assumed lossless, it does *not* model serial degradation (A1) and contains no SDPI or contraction.
  - Lemma 1 (concavity of D* in the distribution) is a useful formal reason why a single shared summary language across heterogeneous units is costly. This is relevant to A2 and to E's integration vs separation question.
- **Usable for us:**
  1. Cite as the canonical economics model of organisational codes. It explicitly disclaims Shannon theory, which leaves room for an actual rate-distortion treatment (our A2).
  2. The hard/soft remark (Sec. V) is a qualitative statement of A1: residual within-word information is lost along chains. We can formalise it.
  3. Prop. 7 (translator vs common code) is a structural comparison our E package could reproduce with communication-complexity costs.
  4. The paper does **not** contain the "entropy/capacity attention constraint" the brief anticipated. That role is played by Dessein–Galeotti–Santos (2016, App. D).

---

### Dessein & Santos (2006) — Adaptive Organizations
- **File:** Dessein-Santos_2006_Adaptive_Organizations.pdf · **Venue/ID:** Journal of Political Economy 114(5), 956–995 (JSTOR copy)
- **Type:** formal theory
- **Question:** How do specialisation (task bundling t), adaptation to local information, and ex-post communication interact?
- **Agents & information structure:**
  - There are n tasks. The worker on task i privately observes v_i, with variance σ_v² and independence across tasks.
  - Each task has a primary action a_ii (target v_i) and complementary actions a_ji (target a_ii).
  - Losses are φ(a_ii − v_i)² + β Σ_{j∉T(i)} (a_ji − a_ii)² + h(t, α).
  - Communication across unbundled tasks succeeds with probability p, otherwise it is pure noise. It is one round, and senders do not observe whether it succeeded.
- **Authority / human role:** None. The setting is team-theoretic with a designer, and there is no principal–agent conflict.
- **Resources constrained:** Communication quality p, exogenous in Sec. IV and endogenous with cost g(t, p, d) in Sec. V. Specialisation costs h(t, α).
- **Main results:**
  - Prop. 1 (pp. 965–6): a_ii = v̂_i + [φ / (φ + β(n−t)(1−p))](v_i − v̂_i). Flexibility is σ_av = φσ_v² / (φ + β(n−t)(1−p)).
  - Prop. 2 (p. 967): profit is P(t) = nφ[σ_av(t) − σ_v²] − nh(t, α).
  - Prop. 3 (p. 968): specialisation falls with φ and σ_v² and rises with the returns to specialisation α.
  - Prop. 4 (p. 969): as β → ∞, t* → n if φ > φ̂ and t* → 1 if φ < φ̂. In the second case t* *decreases* in interdependence for β ≥ β̂: more interdependence can mean more specialisation and "coordination by plan."
  - Prop. 5: an analogous non-monotonicity in p.
  - Prop. 6 (p. 977): with endogenous p, t* and p* are complements and both increase in σ_v² and φ.
  - Organisations are bimodal (profit is convex in t): either rigid (specialised, little communication, ignore local information) or adaptive (broad jobs, intensive communication).
- **Driving assumptions:**
  - Common interests, quadratic losses, independent local shocks, and symmetric organisations.
  - Binary success/failure communication.
- **Limits / counterexamples stated by authors:** Sec. VI says incentive conflicts are left out. Paternalistic agents may over-adapt, and privately costly communication leads to under-investment.
- **Relation to plan:** C4, E, 9.1 · overlap = **low–medium**.
  - The key concept is "coordination by plan": an organisation can make actions predictable, so H(action | plan) = 0, and then *no communication is needed at all*, at the cost of maladaptation.
  - This is a structural H0/C4 counterexample family: if the governance target tolerates the maladaptation loss φσ_v², the information requirement collapses.
  - Our observation: in the plan's terms, the AI can stick to a reusable policy, and human input is needed only to the extent that adaptation to Θ-shocks is valued.
- **Usable for us:**
  1. Cite for the plan-vs-feedback dichotomy and the convexity result. It predicts a *bimodal* frontier (rigid vs adaptive regimes), which is a testable prediction for our E/C experiments.
  2. The quadratic adaptation–coordination loss is a tractable template for a Gaussian conditional rate-distortion version of C3.

---

### Alonso, Dessein & Matouschek (2008) — When Does Coordination Require Centralization?
- **File:** Alonso-etal_2008_When_Does_Coordination_Require_Centralization.pdf · **Venue/ID:** American Economic Review 98(1), 145–179 (LSE accepted manuscript; page refs are manuscript pages)
- **Type:** formal theory
- **Question:** When managers are privately informed and communicate by cheap talk, is coordination better achieved by centralisation (vertical communication to headquarters) or decentralisation (horizontal communication)?
- **Agents & information structure:**
  - Two divisions. Manager j privately observes θ_j ~ U[−s_j, s_j], independent across divisions.
  - Profit is π_j = K_j − (d_j − θ_j)² − δ(d_1 − d_2)².
  - Manager j maximises λπ_j + (1−λ)π_{−j} with λ ∈ [½, 1]. Headquarters is unbiased and uninformed.
  - Communication is one simultaneous round of cheap talk.
- **Authority / human role:** The only formal instrument is the ex-ante allocation of decision rights: centralisation (headquarters decides both) or decentralisation (each manager decides his own).
- **Resources constrained:** The constraint is incentive-limited communication. There is no bandwidth or attention limit.
- **Main results:**
  - Prop. 1: equilibria have infinitely many intervals.
  - Prop. 2: the limiting equilibrium is efficient.
  - Lemma 1 (p. 18): residual variance is E[(θ_j − E[θ_j|m_j])²] = S_l σ_j², with S_l = b_l / (3 + 4b_l). Here b_l is the incentive to misrepresent under structure l.
  - Prop. 3 (p. 19):
    - S_C = S_D = 0 iff λ = ½, and otherwise S_D > S_C (vertical communication beats horizontal).
    - ∂S_C/∂δ > 0 > ∂S_D/∂δ: a higher need for coordination *worsens* vertical communication and *improves* horizontal communication. The two converge as δ → ∞.
  - Prop. 4 (p. 20): Π_C = −(A_C + (1 − A_C)S_C)(σ_1² + σ_2²) and Π_D = −(A_D + B_D S_D)(σ_1² + σ_2²).
  - Lemma 2: centralisation always has lower coordination loss, and decentralisation always has lower adaptation loss.
  - Prop. 5 (p. 23):
    - Decentralisation strictly dominates if λ ∈ (½, 17/28) for any δ, or if δ is small.
    - Centralisation dominates only if both δ and λ are large.
    - The two are equivalent at λ = ½, δ = 0, or δ → ∞.
  - Sec. 8 (summarised in the paper, not checked in detail): sequential decentralised decisions dominate centralising both decisions in one division.
- **Driving assumptions:**
  - Symmetric divisions, quadratic losses, a uniform state, and one cheap-talk round.
  - The own-division bias λ is exogenous.
  - Non-contractible decisions.
- **Limits / counterexamples stated by authors:**
  - Multi-round communication could enlarge the equilibrium set, and the optimal protocol is "an open question."
  - λ is endogenous in practice (incentive design).
  - Asymmetries are only discussed (Sec. 8).
- **Relation to plan:** E, C4, A1 · overlap = **low–medium**.
  - It shows that "coordination need ⇒ central (human/HQ) integration" is false when local agents are well aligned. Coordination can be achieved peer-to-peer without a central node, which is relevant to whether a human hub is structurally necessary (E, 9.1).
  - The residual-variance formula is a closed-form "information lost per hop" result for a *single* strategic hop. It does not cover chains.
- **Usable for us:**
  1. A C4 counterexample: when AI agents are aligned (λ ≈ ½), decentralised coordination achieves the first best without any central (human) aggregation.
  2. The quantity S_l is an incentive-based analogue of our contraction coefficient. A strategic-SDPI chain extension is an open gap.
  3. The Lemma 2 decomposition (adaptation loss vs coordination loss) is a useful loss template for E.

---

### Dessein, Galeotti & Santos (2016) — Rational Inattention and Organizational Focus
- **File:** Dessein-etal_2016_Rational_Inattention_Organizational_Focus.pdf · **Venue/ID:** American Economic Review 106(6), 1522–1536 (LBS repository manuscript, Jan 2016; the PDF includes the online appendices)
- **Type:** formal theory
- **Question:** How should scarce organisational attention be allocated across tasks that need adaptation and coordination?
- **Agents & information structure:**
  - There are n tasks. Agent i observes θ_i with variance σ_θ² and chooses a primary action q_ii and coordinating actions q_ij.
  - Loss is L_i = φ_i(q_ii − θ_i)² + β Σ_{j≠i} (q_ji − q_ii)².
  - Communication is public "meeting" attention t_i with Σ t_i ≤ τ. Success probability is r(t_i) = 1 − e^{−λt_i}.
  - Online Appendix D gives an equivalent Shannon formulation: Gaussian channel, I(θ; m) = Σ_i I(θ_i; m_i) ≤ τ, with residual variance RV(t_i) = σ_θ² e^{−2t_i} (eqs. 18–23).
  - Bilateral and individual-capacity variants give equivalent allocations (App. C).
  - Communication is one-shot. The designer chooses decision rules.
- **Authority / human role:** No principal–agent conflict. The setting is team-theoretic with a designer. Influence is measured as Cov(q_ji, θ_i)/σ_θ² = r(t_i)α_i.
- **Resources constrained:** Organisational attention, i.e. communication capacity, τ (in bits/nats in App. D). Trade-offs between meetings and production are not modelled (fn. 9).
- **Main results:**
  - Eq. (6): α_i*(t_i) = φ_i / [φ_i + β(n−1)(1 − r(t_i))].
  - Complementarity, eq. (8): ∂²E[π]/∂r_i∂α_i = β(n−1)σ_θ² > 0.
  - Prop. 2 (p. 10): with symmetric tasks, k* tasks split attention equally (t_i = τ/k*) and the rest receive *zero* attention, i.e. they are coordinated "by plan."
  - Prop. 3 (p. 11): if (n−1)βe^{−λτ/k} > φ, then k* ≤ k. The organisation is focused (k* < n) when λτ is small, n is large, or β/φ is large.
  - Prop. 4 (p. 11): k* increases in λτ and φ, and decreases in β and in n.
  - Prop. 5 (p. 13): with heterogeneous φ_i, attention goes to the k* most important tasks in rank order, and attention jumps discontinuously when rankings change.
  - Prop. 6 (online appendix): optimal size n* decreases in σ_θ².
  - Prop. 7: n* may *decrease* in capacity λτ when λτ is small.
- **Driving assumptions:**
  - Quadratic loss, independent Gaussian or uniform shocks, linear rules, and common interests.
  - In the baseline, a single aggregate attention budget.
  - No hierarchy ("hierarchy plays no role in our model", p. 12).
- **Limits / counterexamples stated by authors:** Hierarchy, mixed public/bilateral communication, and the production-vs-meeting time trade-off are not modelled (fn. 9 and p. 12).
- **Relation to plan:** C3, 9.1, B, E · overlap = **medium** (closest in G2 to the plan's information-theoretic governance-capacity framing, but not pre-empting).
  - App. D *is* a Shannon-capacity constraint on organisational communication with the Gaussian rate-distortion relation RV = σ²e^{−2t}.
  - Our implication, not the authors': adapting every task to residual variance ≤ D needs t_i ≥ ½ ln(σ²/D) per task. Total capacity therefore grows linearly in n, the additive C3 bound R ≤ H·C_H·T in Gaussian form.
  - The paper's point is what happens when τ is *fixed*: the organisation does not fail. It *focuses*, coordinating n − k* tasks by plan with zero information, and k*/n falls as n grows (Prop. 4).
  - This is the exact economic counterpart of 9.1 with D free: fixed capacity plus growing scale gives rising maladaptation, not infeasibility. Capacity here is peer communication, not human-principal input.
- **Usable for us:**
  1. Must cite as prior art for "entropy-capacity organisational attention" (App. D). Our C3 should be positioned as (i) attributing the capacity to the *human principal's* Θ channel and (ii) holding the distortion target fixed to derive a lower bound on H.
  2. The focus result gives a concrete achievability scheme for C4: under capacity pressure, put rank-ordered human attention on the k* highest-φ decisions and run the rest by plan. It suggests R_{H,T}(D) can stay bounded if D tolerates maladaptation on low-φ tasks.
  3. The complementarity between attention and adaptiveness (the S-shaped α*(t)) is a non-concavity our rate allocation must allow. Reverse water-filling intuitions do not apply directly.

---

### Athey, Bryan & Gans (2020) — The Allocation of Decision Authority to Human and Artificial Intelligence
- **File:** Athey-etal_2020_Allocation_Decision_Authority_Human_Artificial_Intelligence.pdf · **Venue/ID:** NBER WP 26673 (Jan 2020). The PDF is the working paper; the published version is AEA Papers & Proceedings 110 (2020), 80–84, which I did not verify against this file.
- **Type:** formal theory (short note, about 6 pages of model)
- **Question:** Should a principal give final decision authority to a human agent or to an AI, and does she always want a better AI?
- **Agents & information structure:**
  - Aghion–Tirole adapted. There are projects with payoffs (αB, b), (B, βb) and (−K_P, −K_H).
  - The human agent learns payoffs with probability e at cost g(e). The AI learns them with probability E at zero cost and is *aligned with the principal* when informed.
  - Reports to the decision holder are verifiable (hard). One shot.
- **Authority / human role:**
  - The principal (the owner, not a participant in decisions) allocates final authority to the human agent H or the AI.
  - The human agent is *misaligned* (congruence α) and supplies effort, not the principal's preferences.
- **Resources constrained:** Human effort/attention e (convex cost) and AI capability E.
- **Main results:**
  - Effort first-order conditions (1)–(2): (1 − Eβ)b = g′(ê_H) and (1 − E)b = g′(ê_AI).
    - ê_H ≥ ê_AI: a human without authority "falls asleep at the wheel."
    - Effort falls in E: AI and human effort are strategic substitutes.
  - AI authority is optimal iff (1 − E)/(1 − Eα) ≥ ê_H/ê_AI. It is always optimal if E ≥ α.
  - Prop. 1 (p. 6): the principal always prefers a higher E if (i) α is small enough or (ii) |g′(ê_AI) / (g″(ê_AI)(1 − ê_AI))| ≤ 1.
    - Otherwise she may prefer a *less reliable* AI to preserve human effort.
    - Example with γ = 1: under AI authority, a lower E is preferred for E < 1 − 1/(2α).
  - A deliberately *biased* ("antagonistic") AI can raise human effort under human authority.
  - Taxonomy (Table 1): Replacement AI (AI authority, better AI), Augmentation AI (human authority, better AI), Unreliable AI (AI authority, worse AI), Antagonistic AI (human authority, worse AI).
- **Driving assumptions:**
  - Binary informedness.
  - The AI is perfectly aligned with the principal when informed: the AI's objective is correctly specified, and the human's information is about payoffs, not about the principal's preferences.
  - Agent participation is assumed. Static.
- **Limits / counterexamples stated by authors:** "This taxonomy leaves many potential details out." Training-data dynamics and the interaction with human incentives are future work.
- **Relation to plan:** C1–C2, D1–D2, 10 (experiments) · overlap = **low–medium**.
  - Mapping: E ≈ Pr(the AI's information Z determines A*), roughly 1 − (normalised) H(A*|Z). Human effort e ≈ the human's information acquisition rate.
  - Their key qualitative result is that the human input rate is *endogenous and decreasing in AI quality*. In plan terms, C_H is not exogenous: lowering H(A*|Z) reduces the human's realised effective C_H, which could hollow out exactly the residual capacity C2 requires.
  - This is directly relevant to D (verification fatigue, common-mode failure) and to the assumption in 9.1 that human capacity is fixed.
  - Caveat: the human here is an informed *agent*, not the holder of the principal's Θ. The principal's preferences are assumed already coded into the AI, so Θ in the plan's sense is absent.
- **Usable for us:**
  1. Cite for "asleep at the wheel" and the "deliberately worse AI" result: a principal may rationally cap AI reliability.
  2. Our D-package queueing model should add an effort response e(E). Empirical layer: measure reviewer effort against AI accuracy.
  3. Gap: there is no model in which the *principal's own* preference information must be transmitted. That is what C1–C3 add.

---

### Agrawal, Gans & Goldfarb (2019) — Exploring the Impact of Artificial Intelligence: Prediction versus Judgment
- **File:** Agrawal-etal_2019_Exploring_impact_artificial_Intelligence_Prediction_versus.pdf · **Venue/ID:** The PDF is NBER WP 24626 (May 2018). The published version is Information Economics and Policy 46 (2019), 1–6. The text may differ slightly from the journal version.
- **Type:** formal theory (short)
- **Question:** Which human labour is complemented and which is substituted by cheaper machine prediction, and when do humans cede real authority to machines?
- **Agents & information structure:**
  - A single decision-maker chooses between a safe action S and a risky action (R in the good state, r in the bad), with R > S > r and prior ½.
  - Machine prediction reveals the state with probability e, and is reliable with probability a in Sec. 4.
  - **Judgment** means recognising hidden payoff attributes: with probability ρ/2 a hidden opportunity (+Δ), with probability ρ/2 a hidden cost (−Δ). The human detects them with probabilities λ_G and λ_B.
  - Judgment is defined as knowledge of the objective function "that cannot be described (i.e., coded)."
- **Authority / human role:** The human has formal authority. The machine has *real* authority over environments the human does not monitor (Sec. 5, explicitly building on Aghion–Tirole).
- **Resources constrained:** Human attention or span of control: judgment quality λ_B(|D|) decreases in the number of monitored environments. Machine prediction scales without diminishing returns.
- **Main results:**
  - Prop. 1 (p. 6): better prediction *substitutes* for judgment about hidden opportunities and *complements* judgment about hidden costs (signs of the mixed partials of π_J). With generic judgment (λ_G = λ_B), the two are complements iff S − r > 2(R − S).
  - Prop. 2 (p. 8): if R − r ≤ Δ, better bad-news judgment λ_B pushes the optimal prediction design toward more coverage e and lower reliability a.
  - Prop. 3 (p. 11): there is a cutoff Δ*. The machine has real authority over [Δ_low, Δ*] and the human exercises judgment over [Δ*, Δ_high]. The human cedes authority *even where they have an absolute advantage* at equilibrium judgment quality.
  - Prop. 4 (p. 11): Δ* increases in e under a stated sufficient condition. With uniform f, the paper also gives a necessary and sufficient condition.
  - Prop. 5 (p. 13): if complexity rises (an MLR shift of mass to high-Δ environments), Δ* rises. Machines get real authority over *more* environments; the proof is omitted and said to follow Athey et al. (1994).
  - Conclusion (pp. 14–15): judgment can become prediction as machines learn from human interventions. The limits are rare events, privacy, and humans' incentive to sabotage training.
- **Driving assumptions:**
  - Binary actions and states, and no conflict of interest.
  - Judgment cannot be learned (static).
  - Attention cost enters only through λ_B(|D|).
- **Limits / counterexamples stated by authors:**
  - "Judgment [is defined] in the negative," which is "useful only in a static context."
  - Dynamics of judgment becoming prediction are "likely to be subtle."
- **Relation to plan:** C1, C3, C4, 9.1–9.2 · overlap = **medium** (conceptual; no information-theoretic content).
  - Judgment ↔ Θ (preferences not in Z); prediction ↔ improving Z about the state X. This is the cleanest economic statement of the plan's separation between X-uncertainty and Θ-uncertainty.
  - Prop. 1 makes formal the plan's caveat that decision entropy ≠ value: judgment matters only when it *changes the decision*, so only the decision-relevant part of Θ counts.
  - Our observation: this supports measuring H(A*|Z) rather than H(Θ).
  - Prop. 3 is a fixed-attention model in which, as in Aghion–Tirole and DGS, capacity limits produce *ceded real authority* (higher distortion) instead of infeasibility.
  - Prop. 5 ("complexity increases machine real authority") is a direct qualitative counterpoint to the H1 intuition that complexity raises human requirements. Under fixed attention, complexity *narrows* the human's span.
  - The learning remark in the conclusion (judgment becomes prediction) is exactly the C3/C4 "side-information learning" mechanism that shrinks H(A*|Z_t) over time. The authors' limits (rare events, privacy, sabotage) are candidate conditions for C4's "R_{H,T}(D)/T stays positive."
- **Usable for us:**
  1. Adopt the "prediction vs judgment" vocabulary and cite it as the economic origin of the Θ/Z split.
  2. Prop. 3 is a ready economic illustration that fixed human capacity yields endogenous delegation even at a quality loss. We must state that 9.1 holds D fixed, which these models do not.
  3. Open gap the plan fills: none of this has bits, rates or lower bounds. The "rare events / novelty" limit to judgment learning is a promising route to a C4 theorem: non-stationary Θ or a growing number of novel contexts keeps H(A*|Z_t) positive per unit time.

## G3 — Recent formal work on human oversight limits

Reader notes: all eight PDFs extracted cleanly (text layer present; no scans). Each one is the paper its filename says. Theorem statements were checked against the appendix proofs where the novelty risk called for it (Cho–Sun Thm 4, Nayebi Prop 1–2, Tibebu Thm 1 and Cor 5, Azevedo Thm 1, Ruiz-Serra Thm 4.1). Page numbers are the PDF's printed page numbers.

**Cross-cutting verdict on novelty for WP C.** None of the eight papers proves the plan's C2 converse in its specific form: new human input bits ≥ H(A*|Z) − K·h2(ε) for a vector of human-intended decisions given AI side information Z. None defines the conditional rate-distortion R_H(D) = inf I(A*;Â|Z) or proves that the required human rate grows with organizational activity (C4/9.1). The closest technical relatives are:
- **Ruiz-Serra et al.** Fano plus Massey directed information, applied to a human's latent goal G and their actions. The chain is Fano floor ≤ I(G;ξ) ≤ I(A_h→ξ) ≤ empowerment. It is structurally the same argument as C2, but the direction differs (human influence on the world, not human-to-AI instruction), there is a single goal, no Z, and no scaling.
- **Dominguez.** A DPI plus rate-distortion converse R(D) ≤ C_H^eff for learning from human supervision, with an "auxiliary channel" side-information remark. It is a loose, largely restated textbook argument with no K, no T and no scaling.
- **Cho & Sun.** A rigorous minimax (Le Cam/KL) lower bound on the number of expert evaluations needed to certify safe automation: n* = Θ((log 1/δ + log 1/η)/Δe²). This bound is independent of deployment volume. It is the formal version of the plan's D2 caveat ("estimating an average defect rate … sample size independent of n"), not of D2's k ≥ n(1−δ).
- **Nayebi.** A communication-complexity lower bound Ω(M N² log 1/ε) bits for multi-agent agreement over M objectives. It is linear in the number of objectives M, an analogue of "K independent decisions cost ≥ K bits", but not human-specific, and the N² factor looks unsound (see entry).

---

### Cho & Sun (2026) — Principled Human–AI Collaboration in Agentic Workflows
- **File:** Cho-Sun_2026_Principled_Human_AI_Collaboration_Agentic_Workflows.pdf · **Venue/ID:** arXiv:2611.01566v1 [stat.ML], 1 Nov 2026 (preprint; Harvard Statistics / Purdue Business)
- **Type:** formal theory (statistical calibration with minimax lower bound) + empirical case study
- **Question:** How many expert evaluations are needed, before deployment, to certify a release rule for a black-box generate–verify AI workflow? The rule is a verifier threshold s plus a round limit m. It must keep the error rate among released outputs ≤ α with confidence 1−δ while maximizing the automation rate r.
- **Agents & information structure:** Task X ~ P_X. The generator produces C_t and the verifier score S_t over rounds, with history-dependent updates (black boxes). The human-quality function Q(x,c) ∈ {0,1} is unobserved by the AI. An expert evaluation reveals the label Y = 1−Q. Pilot phase is calibration (n expert labels); deployment adds no new human-quality information. Non-released tasks escalate to a human.
- **Authority / human role:** The human expert defines quality (ground truth by definition) and handles every escalated task. The organization chooses the release rule. Humans are not modelled as giving instructions; they are labelers and fallback.
- **Resources constrained:** number of expert evaluations n (pre-deployment human effort); automation rate (post-deployment human workload = 1 − r of tasks).
- **Main results:**
  - Prop 1 (p.5): automation r_m(s) is monotone in s and m, but the released-error rate e_m(s) is not monotone in either.
  - Thm 1 (p.10): finite-sample quality protection P(b(π̂) ≤ α r(π̂)) ≥ 1−δ for the selected rule (multiple testing, data reuse allowed).
  - Thm 2: recovery of the optimal rule as n→∞.
  - Thm 3 (p.11): sufficient budget n̄ = O(L log(LT/(δη))/(r_tar Δe²) + L log(L/η)/Δr²) to reach target automation r_tar w.p. 1−η, where Δe is the quality margin and Δr the automation separation.
  - **Thm 4 (p.13), "Fundamental Lower Bound on Expert Evaluation":** over all procedures (adaptive evaluation selection, unrestricted AI executions, history-dependent release rules), n* = Ω((log(1/δ)+log(1/η))/Δe²), so n* = Θ(·) in Δe, δ, η. The proof (App. A.5, pp.36–39) is a two-family Le Cam/KL argument. M tasks, identical AI behaviour, error rates p0 < α−Δe vs p1 > α, errors placed uniformly; KL chain rule gives KL ≤ n·KL(p0,p1); then DPI on the success event; M→∞. **Sound and careful.** Note the bound does not grow with deployment volume: it is a population-certification cost.
  - Empirical (MultiHiertt financial QA): held-out automation rises 2.50% → 24.17% as expert labels accumulate, with released error ≈1.20% (tolerance 5%). Heuristics either violate the tolerance or automate ≤1.30%.
- **Driving assumptions:** i.i.d. tasks; stationary generator, verifier and Q between pilot and deployment; finite candidate rule set; binary human quality labels; expert labels are ground truth.
- **Limits / counterexamples stated by authors:** rate matching only in Δe, δ, η (not in L, r_tar, Δr). Future work: priors from benchmarks; extending beyond error rate to authorization, accountability and auditability (p.22).
- **Relation to plan:** D1, D2, D3 (statistical-assurance regime), 9.1 · overlap = **medium (for D), low for C** · It gives a rigorous lower bound on human evaluation effort for certifying population-level risk. That bound is scale-free, the opposite of D2's linear k ≥ n(1−δ), which is for detecting every individual defect. Post-deployment escalation (1−r) is a fixed fraction, the "fixed escalation fraction" the plan warns not to call fundamental (C4).
- **Usable for us:** Cite as the canonical "certification cost is O(Δ⁻² log 1/δ), independent of n" result, which delimits D2. Its hard-instance construction is directly reusable: AI observations are identical across families and only human labels differ, which is the "human-only evidence" access model. Gap it leaves open: per-item assurance (find or certify every defect), non-stationarity or drift (re-certification rate growing with activity), and human input as instructions rather than labels.
- **Quality (one line):** High: clean setup, complete proofs with standard tools, honest scope; a genuinely solid stat.ML preprint.

### Nayebi (2025) — Intrinsic Barriers and Practical Pathways for Human-AI Alignment: An Agreement-Based Complexity Analysis
- **File:** Nayebi_2025_Intrinsic_Barriers_Practical_Pathways_Human_AI.pdf · **Venue/ID:** arXiv:2502.05934v3 [cs.AI], 19 Nov 2025 (AAAI-style format; acceptance venue not verified in the PDF)
- **Type:** formal theory (communication complexity of Aumann-style agreement)
- **Question:** How many bits or messages must N agents (humans and AIs) exchange to reach ⟨M,N,ε,δ⟩-agreement: approximate agreement on expectations E[f_j | Π_j^i] for M objectives, with no common prior?
- **Agents & information structure:** Each agent has a private knowledge partition Π_j^i of a finite state space S_j (|S_j| = D_j) and its own prior (prior distance ν). Agents broadcast real or discretized messages over rounds (interactive), refine partitions, and partitions are common knowledge. Sampling-tree protocol for bounded agents; noisy messages.
- **Authority / human role:** Humans are just some of the N agents. Humans have asymmetric sampling cost (q humans with T_sample,H). There is no principal, no decision authority and no oversight role.
- **Resources constrained:** bits or messages exchanged; wall-clock time for bounded agents (sampling).
- **Main results:**
  - Prop 1 (p.4): there exist f_j, S_j and priors such that any protocol needs Ω(M N² log(1/ε)) bits.
  - Prop 2 (smooth protocols): Ω(M N² (ν + log 1/ε)).
  - Prop 3 (bounded-Bayes-factor protocols via Hellman–Samet canonical equalities): Ω(M N² [Dν + log 1/ε]).
  - Thm 1 (upper bound): agreement after O(M N² D + M³N⁷/(ε²δ²)) messages.
  - Thm 2 and Cor 1: bounded agents eventually agree, in time exponential in D.
  - Prop 5 (p.6): needle-in-a-haystack, so any sampling-tree protocol needs Ω(M T_{N,q,sample} e^D) time for ν = Θ(e^{−D}). Authors read this as "reward hacking is globally inevitable".
- **Driving assumptions:** Aumann partition semantics with common knowledge of partitions; agreement on expectations (not decisions); worst-case constructions; Requirement 1 (sampling oracles) for bounded agents.
- **Limits / counterexamples stated by authors:** It is a "Bayesian best-case"; agreement on full expectations is not always needed (risk measures might be cheaper); noise needs bounded derivative.
- **Soundness concerns (my assessment):**
  - Prop 1's proof (App. D.1, pp.12–13) shows Ω(log 1/ε) bits for one pair, then multiplies by Θ(N²) pairs. That assumes pairwise transcripts are disjoint. The model uses broadcast, and with broadcast (or a star topology) each agent can announce x_i to precision ε/N, which costs O(N log(N/ε)) bits in total. So the N² factor appears unjustified, and the bound as stated contradicts the simple upper bound for this hard instance.
  - The M-fold sum uses an informal direct-sum ("must concatenate M independent sub-transcripts").
  - Prop 2's Type I contribution is Ω(ν) bits with ν ≤ 1, i.e. at most a constant number of bits per pair, so the "ν" term is nearly vacuous.
  - The M-linearity (one log 1/ε cost per independent objective) is the robust part.
- **Relation to plan:** C2 (K independent decisions ⇒ ≥ K·(…) bits analogue), E (communication complexity across agents), C4 (growth with number of objectives) · overlap = **low–medium** · It is a lower bound on total communication for consensus on many objectives. It is not human-specific, has no side information or distortion-rate formulation, does not scale with organizational activity, and has a dubious N² factor.
- **Usable for us:** Cite as prior "no-free-lunch: required communication grows linearly with the number of independent value dimensions M". Contrast it with C2: our bound isolates human-originated bits given AI side information Z and allows predictable or correlated decisions via H(A*|Z). Do not import the N² claim without re-deriving it. The Prop 5 needle construction is relevant to rare-event review (D3).
- **Quality (one line):** Medium: ambitious and partly careful (upper bounds, bounded agents), but the headline Ω(MN² log 1/ε) lower-bound proof is hand-wavy and likely overstated in N.

### Tibebu & Shemtaga (2026) — The Accountability Horizon: An Impossibility Theorem for Governing Human-Agent Collectives
- **File:** Tibebu-Shemtaga_2026_Accountability_Horizon_Impossibility_Theorem_Governing_Human.pdf · **Venue/ID:** arXiv:2604.07778v2 [cs.AI], 2 Jun 2026
- **Type:** formal theory (axiomatic impossibility) + synthetic simulations
- **Question:** Can responsibility for outcomes of mixed human–AI systems be allocated to individuals while satisfying four axioms?
- **Agents & information structure:** "Human-Agent Collectives" are agents in a shared structural causal model with a directed interaction graph G. Each AI agent has a 4-dimensional autonomy profile (epistemic α_E, executive α_X, evaluative, social) defined information-theoretically, e.g. I(B_m;B_i) = (1−α_E)H(B_m). Agents follow a mixture-model policy (Assumption 1), with contractive cyclic structural equations (Assumption 3).
- **Authority / human role:** Humans are nodes in G. "Accountability" is a responsibility allocation ρ: outcome types → Δ(N). There is no decision or oversight bandwidth.
- **Resources constrained:** none in the bits or time sense. The constraint is epistemic access κ̂_i ≤ 1−Λ̂.
- **Main results:**
  - Axioms (p.7–8): Attributability (ρ_i > 0 ⇒ causal effect > 0), Foreseeability (ρ_i ≤ κ̂_i), Non-Vacuity (max ρ_i ≥ τ), Completeness (Σρ_i = 1).
  - Lemma 1: in a mixed cycle, κ̂_i ≤ 1−Λ̂ with Λ̂ = min α_X·α_E.
  - **Thm 1 (p.10):** if Λ̂ > Λ̂* = 1 − 1/|C_min|, no allocation satisfies Axioms 1, 2 and 4.
  - Cor 5: legitimate frameworks exist below Λ̂*, claimed as a "sharp phase transition".
  - Cor 6: the impossibility cannot be removed by transparency or audit at fixed Λ̂.
  - Simulations on 3,000 synthetic HACs.
- **Driving assumptions:** mixture-model action structure; faithfulness; contraction; the definitional identity linking autonomy to mutual information.
- **Limits / counterexamples stated by authors:** Remark 3 (relaxing completeness to γ shifts the threshold); non-contractive systems out of scope (§V.H).
- **Soundness concerns:**
  - The theorem is a one-line pigeonhole: Σρ ≤ |C|(1−Λ̂) < 1 contradicts Σρ = 1. All substance sits in Lemma 1, whose Step A is a definition (autonomy is defined as the inaccessible fraction of entropy).
  - Cor 5 ("below the horizon, legitimate frameworks exist") silently adds the assumption Σκ̂_i ≥ 1 ("NESS exhaustiveness"), so the "sharp phase transition" is not established.
  - Cor 6 is definitional.
- **Relation to plan:** C (human role), D3, 9.1 (style of impossibility claim) · overlap = **none–low** · It concerns normative attribution of responsibility, not human information or effort requirements. No bits, no scaling with activity, no audit bound.
- **Usable for us:** Mostly a cautionary contrast: an "impossibility theorem" that is a near-tautology under definitional assumptions. That is exactly what the plan's 9.1 caveat warns against ("The research contribution must be establishing condition 2 … without assuming the desired conclusion"). It could be cited in related work on accountability gaps.
- **Quality (one line):** Low–medium: formal veneer over a definitional pigeonhole argument; the phase-transition claim relies on an extra unstated assumption.

### Rodriguez Dominguez (2026) — Human Supervision as an Information Bottleneck: A Unified Theory of Error Floors in Human-Guided Learning
- **File:** Dominguez_2026_Human_Supervision_Information_Bottleneck_Unified_Theory.pdf · **Venue/ID:** arXiv:2602.23446v1 [cs.LG], 26 Feb 2026 (short, IEEE conference-style format)
- **Type:** formal theory (light) + small experiments
- **Question:** Why do models trained on human-generated supervision hit a positive excess-risk floor regardless of scale?
- **Agents & information structure:** Markov chain Y* → S → Θ: latent target Y*, human supervision signal S through channel P_H(·|X,Y*), learned parameters Θ. Static, one-way. Auxiliary channels S_A (tools, verifiers) and model signals S_M are possible additions.
- **Authority / human role:** The human is the supervision channel (labels or preferences). There are no decisions or oversight.
- **Resources constrained:** "effective supervision capacity" C_H^eff := I(Y*;S).
- **Main results:**
  - Thm 1 (HBI, p.2): under Assumptions 1–3, lim inf excess risk ≥ γ_H > 0. This is tautological, because Assumption 3 posits γ_H > 0.
  - Thm 2: an operator-norm version.
  - Thm 3: a PAC-Bayes version.
  - **Thm 4 (p.3, information-theoretic):** R(D_Θ) ≤ I(Y*;Θ) ≤ I(Y*;S) = C_H^eff, so if C_H^eff < R(D*) then lim inf D_Θ ≥ R⁻¹(C_H^eff) > D*.
  - Thm 5: non-identifiability when P_H is non-invertible.
  - Thm 6: categorical "no-factorization".
  - Thm 7: an RLHF bias gap.
  - Prop 1: an auxiliary channel with I(Y*;S_A|S_H) > 0 strictly raises capacity, and sufficiency removes the floor.
- **Driving assumptions:** Assumption 1, that all information about Y* flows through the human channel.
- **Soundness concerns:** Thm 4 conflates per-instance and population quantities. Θ is learned from n samples, so I(Y*;Θ) ≤ I(Y*;S) needs a per-sample formulation, and the n-dependence (rate per sample vs total) is never handled. R(D) for "Y*" is not defined per what. Most theorems restate DPI, rate-distortion or identifiability textbook facts.
- **Relation to plan:** C3 (rate-distortion converse R(D) ≤ capacity), C1 (side information via auxiliary channel) · overlap = **low–medium** · It applies the same converse template (R(D) ≤ human channel capacity ⇒ distortion floor), but for learning from labels, not executive decision delegation. There is no conditioning on AI side information Z in the rate-distortion function, no time or horizon, no number of decisions K, and no scaling with activity.
- **Usable for us:** Must cite as a prior use of "human channel capacity vs rate-distortion" language, to pre-empt reviewer claims that C3 is already done. Our differentiators: conditional R_H(D) given Z, the decision vector A*, capacity per unit time C_H·T, and the scaling question C4. Its "auxiliary channel" Prop 1 corresponds to our "side information reduces H(A*|Z)" counterexamples.
- **Quality (one line):** Low: several theorems are tautological or textbook restatements, and the information-theoretic bound is not carefully formulated.

### Ruiz-Serra, Gavenčiak & Heitzig (2026) — Goal Revelation as a Bridge Between Information-Theoretic Empowerment and Capability-Based Human Power
- **File:** Ruiz-Serra-etal_2026_Goal_Revelation_Bridge_Between_Information_Theoretic.pdf · **Venue/ID:** arXiv:2611.07247v1 [cs.AI], 4 Nov 2026
- **Type:** formal theory + small simulations
- **Question:** How do information-theoretic empowerment (channel capacity from human actions to future states) and capability-based human power (goal-attainment probabilities) relate?
- **Agents & information structure:** A fully observable Markov game between a robot r and a human h. The human holds latent goal G (N candidates, uniform prior; A1) and acts by goal-conditioned policy π_h. The robot cannot see G and uses a Markov policy. Trajectory ξ over horizon T, interactive with feedback.
- **Authority / human role:** The human pursues goals; the robot is an assistant meant to empower. "Oversight" appears only as the capacity of humans to attain goals (disempowerment monitoring).
- **Resources constrained:** information in bits (revelation I(G;ξ|s), directed information, empowerment capacity); horizon T.
- **Main results:**
  - **Thm 4.1 (p.6):** B(s) ≤ I(G;ξ|s) ≤ I(A_h→ξ|s) ≤ 𝔈_h(s). The Fano floor is B(s) = max{0, log₂N − f(min(P_e^max, (N−1)/N))}, with P_e^max = 1 − 2^{I_h(s)−log₂N} and f(x) = h₂(x) + x log₂(N−1). It assumes disjoint goal satisfaction sets (A2). The middle inequality is Massey's directed-information converse, needed because G → A_h → ξ is not Markov under feedback.
  - Lemma 4.2: B is strictly increasing in individual power.
  - Prop 1: equivocation splits into goal–policy aliasing plus policy–trajectory ambiguity.
  - Prop 2: capacity without revelation (argmax reversal).
  - Prop 3: revelation without attainment (permutation invariance).
  - Thm 6.1: satisfaction floor Rev ≥ d(P̄ ‖ K̄/N), estimable from logs.
- **Driving assumptions:** full observability; finite window; uniform prior over a finite goal family; disjoint goals for the Fano route; a modelled human policy.
- **Limits / counterexamples stated by authors:** p.12: finite window only; full observability; dependence on the chosen goal family; counterfactual capability requires modelling the human; one goal per window.
- **Relation to plan:** C2 (technique), C1, C4 (single episode only), and C2's directed-information caveat · overlap = **medium (technique), low (claim)** · The "Fano floor ≤ goal information ≤ directed information from human actions ≤ capacity" chain is mathematically the same skeleton as C2 (H(M) ≥ I(A*;M|Z) ≥ H(A*|Z) − Kh₂(ε)). It already handles the feedback or interactive case via Massey, which the plan lists as open. But it is about human influence on the environment, with goal attainment as the target. It has no AI side information Z, no K-vector of decisions, no per-time capacity C_H, no organizational scale, and no growth result.
- **Usable for us:** Import the Massey directed-information step to extend C2 to interactive protocols (I(A*;M|Z) ≤ I(human actions → transcript ‖ Z)). Cite as the closest formal precedent for Fano-based human-information floors. Their Prop 3 (mutual information is invariant to relabelling) supports the plan's warning that agreement or information ≠ correctness. Their Prop 1 aliasing decomposition maps to "many equally acceptable choices" counterexamples in C4.
- **Quality (one line):** High: precise, modest claims, standard tools correctly applied (Massey/Fano), explicit failure modes.

### Azevedo (2026) — Minimal Oversight: Uncertainty-Aware Governance for Delegated AI Systems
- **File:** Azevedo_2026_Minimal_Oversight_Uncertainty_Aware_Governance_Delegated.pdf · **Venue/ID:** arXiv:2606.15563v1 [cs.AI], 4 Jun 2026 (single independent author; companion Python package)
- **Type:** formal theory (mixed rigor, self-labelled Theorem / Proposition / Empirical Law) + simulations
- **Question:** How much oversight should be allocated across a delegated AI workflow, what quality ceiling it can sustain, and when human intervention is needed?
- **Agents & information structure:** Delegation graph of nodes (agents, correctors, tools). Each node is modelled as a BSC with ε_eff = (1−σ_skill)(1−c). The "governed delegation channel" (Def. 1) is a binary task bit X, binary review action A (cost 1, average budget B), and output Y through BSC(ε_A). Static, symbolwise.
- **Authority / human role:** A supervisory gate and correctors. The human is implicit as the reviewer or intervener; review budget B is the fraction reviewed.
- **Resources constrained:** review budget B (fraction of items reviewed, K/N); intervention frequency.
- **Main results:**
  - MSO variational principle on the Fisher manifold, with a water-filling allocation α*(x).
  - **Thm 1 (p.11):** C_del(B) = (1−B)(1−H_b(ε0)) + B(1−H_b(ε1)) for stationary, symbolwise, action-revealed review, with achievability and converse. For cascades, R ≤ min_v C_v(B_v).
  - Prop 2: quality decreases approximately linearly in process entropy H(W) (Taylor approximation).
  - Prop 3: autonomy time T*_auto = (C_op − p_min − λH(W))/μ_eff (drifted Brownian first passage), so the minimum intervention frequency is 1/T*_auto.
  - Masking index M*.
- **Driving assumptions:** binary outcomes; memoryless nodes; conditional independence across nodes; stationary symbolwise review independent of X.
- **Limits / counterexamples stated by author:** p.17: binary, memoryless, independent nodes; adaptive review would need controlled-channel theory; correlated failures not covered.
- **Soundness concerns:**
  - Thm 1 is the textbook capacity of a time-shared channel with state known at the receiver, a weak result.
  - The modelling of "task correctness" as a source to be channel-coded across tasks is semantically odd.
  - The claimed cascade "equality in the binary memoryless cascade under end-to-end coding" is false: end-to-end coding over composed BSCs gives 1−H_b(ε1⋆ε2) < min_v C_v. Equality requires decode-and-forward at each node.
  - Props 2–3 are heuristic.
- **Relation to plan:** D1 (review fraction q under budget), A1 (cascade or min-cut degradation), D3 · overlap = **low** · Review effort is assumed proportional to volume (budget fraction B), not derived. No human-information lower bound, no growth with activity, no audit lower bound.
- **Usable for us:** Possibly cite as an example of the "fixed review fraction" modelling the plan rejects as a fundamental law. Its "masking" observation (corrected output hides raw competence) is a useful empirical concept for D3 and correlated failures.
- **Quality (one line):** Low–medium: honest rigor labels, but the core theorem is textbook, one cascade claim is wrong, and the main laws are approximations.

### Hadfield-Menell & Hadfield (2018) — Incomplete Contracting and AI Alignment
- **File:** Hadfield-Menell-Hadfield_2018_Incomplete_Contracting_AI_Alignment.pdf · **Venue/ID:** arXiv:1804.04268v1 (also AIES 2019)
- **Type:** position / conceptual (no theorems)
- **Question:** What can the economics and law of incomplete contracting teach AI alignment (reward misspecification)?
- **Agents & information structure:** Principal (human designer) and agent (AI); the reward is an incomplete contract. Conceptual only.
- **Authority / human role:** Human principal. Delegation via reward specification. Discusses property rights or residual control rights, renegotiation, third-party completion (courts mapped to "external normative structures"), and relational contracts.
- **Resources constrained:** costly cognition, drafting and enforcement; non-contractibility (unobservable or unverifiable variables).
- **Main results:** Table 1 (p.5) parallels reasons for contract incompleteness with reasons for reward misspecification: bounded rationality, costly engineering, non-implementability, planned iteration, third-party completion, strategic behaviour. Thesis: "reward misspecification is not an accident; it is routine, predictable, and largely unavoidable". Discusses weakly vs strongly strategic AI, property rights (Grossman–Hart–Moore), and the need for AI to "read" external normative structure.
- **Driving assumptions:** n/a (argument by analogy).
- **Limits / counterexamples stated by authors:** strategic bargaining between machines and designers does not translate directly.
- **Relation to plan:** C1/C4 (codifiable vs non-codifiable preferences; residual decisions that cannot be pre-specified), 11.1 · overlap = **low** · It provides the economic rationale for why Θ cannot be fully encoded in Z (incompleteness), but no quantitative bound.
- **Usable for us:** Cite as motivation for "residual executive decisions". In contract-theory terms, H(A*|Z) > 0 is the uncontractible residual, and human input is the exercise of residual control rights. That gives a bridge to the Grossman–Hart–Moore literature for 9.2.
- **Quality (one line):** High as a conceptual paper; no formal content to verify.

### Engels, Baek, Kantamneni & Tegmark (2025) — Scaling Laws For Scalable Oversight
- **File:** Engels-etal_2025_Scaling_Laws_Scalable_Oversight.pdf · **Venue/ID:** NeurIPS 2025; arXiv:2504.18530v3
- **Type:** empirical (LLM games) + effective theory (Elo modelling)
- **Question:** How does the probability of successful oversight scale with the capability gap between overseer (Guard) and overseen (Houdini), and how many nested oversight steps are optimal?
- **Agents & information structure:** Two-player games: Mafia, Debate, Backdoor Code, Wargames, and a Nim/"counting to 21" validation game. Win rates are fitted with Elo; domain Elo is a "double-ReLU" (piecewise-linear) function of general Elo (Chatbot Arena). Nested Scalable Oversight (NSO) is a chain of n steps, each a Guard–Houdini game.
- **Authority / human role:** AI overseers stand in for humans; the human is only at the root of the trust chain.
- **Resources constrained:** capability gap Δ_general; number of oversight steps n.
- **Main results:**
  - Fitted slopes and intercepts per game. Debate: Guard slope positive, Houdini slope ≈ 0. Backdoor Code: Guard flat, Houdini steep.
  - NSO success p_win = Π over steps of the Elo win probabilities. The optimal n* is found numerically, with analytic limits: n* → Δ_general·log 10/400 as Δ_domain → −∞, and n* = 1 when Δ_domain → ∞ or Δ_general = Δ_domain.
  - At Δ_general = 400, NSO success is 13.5% (Mafia), 51.7% (Debate; 50% is chance), 10.0% (Backdoor Code), 9.4% (Wargames), declining with larger gaps (p.9).
- **Driving assumptions:** Elo model holds; players lie on fitted curves; steps are independent (multiplicative success); deception induced by prompting; Arena Elo as a proxy for general intelligence.
- **Limits / counterexamples stated by authors:** p.10: single-step games only, with no inter-step dependency; prompted deception; imperfect Arena Elo.
- **Relation to plan:** D3 (assurance via automated verifiers; trust in automated verifiers without infinite human hierarchy), A1 (multiplicative degradation along chains) · overlap = **low** · Its concern is the capability gap, not human bandwidth or effort. No lower bound on human input; no scaling with organizational activity.
- **Usable for us:** Cite for "trusted automated verifier hierarchies degrade multiplicatively with steps". It is an empirical anchor for D3's question of whether automated verification can replace human review, and an example of an oversight scaling law in Elo units (contrast to our bits and time units).
- **Quality (one line):** Medium–high: well-executed empirical study at a top venue; the "theory" is an effective model, not a proof of limits.

---

#### Special-focus summary (C2 / C3 / C4 / D2)

**(i) Lower bound on human input bits or evaluation effort via Fano, entropy or rate-distortion (vs C2: C_H·T ≥ H(A*|Z) − K·h₂(ε); C3: R_H(D) = inf I(A*;Â|Z)).**
- *Ruiz-Serra et al. Thm 4.1.* This is a Fano floor on I(G;ξ), the information about the human goal carried by the trajectory, capped by directed information from human actions and by empowerment capacity. It overlaps C2's proof skeleton (Fano → mutual information → capacity) and already solves the plan's flagged gap of interactive or feedback transcripts via Massey's directed information. Left open:
  - AI side information Z and conditional entropy H(A*|Z);
  - vectors of K decisions with Hamming distortion;
  - rate per unit time and number of humans;
  - the human-to-AI instruction direction;
  - any statement about organizations or scale.
- *Dominguez Thm 4.* R(D_Θ) ≤ I(Y*;S) = C_H^eff, so there is a distortion floor when human supervision capacity is below R(D*). It overlaps C3's converse template (rate-distortion ≤ human capacity). Left open:
  - conditioning on Z (it has only an informal "auxiliary channel" Prop 1);
  - the decision-delegation setting;
  - time or capacity scaling;
  - a rigorous per-sample formulation.
- *Cho & Sun Thm 4.* This is a minimax lower bound on the number of human evaluations, Θ((log 1/δ + log 1/η)/Δe²), via KL and DPI. It is a human-effort lower bound, but for statistical certification. It does not grow with the number of deployed tasks.
- *Nayebi Prop 1.* Ω(M·N²·log 1/ε) bits for agreement. The M-linearity mirrors C2's K-additivity, but the bound is not human-specific and the N² factor is doubtful.
- **No paper defines or bounds the conditional rate-distortion R_H(D) given side information Z, or states C2 as written. C2/C3 remain unpre-empted.** The basic converse is a textbook-level argument, so novelty must rest on the framework (Z, K, C_H·T, H*) and on C4.

**(ii) Growth of required human input with scale or activity (C4 / 9.1).** No paper proves this. Nayebi's bound grows with the number of objectives M (and N), not with activity given a fixed principal. Cho & Sun show the opposite for certification: effort independent of deployment volume. Ongoing human workload in their model is the escalated fraction (1−r)×volume, which is assumed, not derived. Azevedo assumes the review budget is a fraction of volume. Tibebu's "horizon" is about autonomy level, not scale. **C4 is open.**

**(iii) Review or audit lower bound like D2 (k ≥ n(1−δ)).** No paper proves the individual-defect, human-only-access linear bound. Cho & Sun's hard-instance construction (identical AI observations, errors placed uniformly among M tasks, human labels as the only informative access) is the same access model. It yields the complementary population-level result: the sample size is independent of M. Nayebi Prop 5 (needle-in-haystack, Ω(e^D) samples) is a rare-event coverage bound in a different model. **D2 is not pre-empted.** It is elementary, and Cho & Sun should be cited as the population-assurance contrast.

## G4 — LLM multi-agent communication, information loss and scaling

### Chu & Shen (2026) — What Must LLM Agents Communicate? From Information Loss to Communication Failures
- **File:** Chu-Shen_2026_What_Must_LLM_Agents_Communicate_Information.pdf · **Venue/ID:** arXiv:2611.33318v1 [cs.MA], 24 Nov 2026 (preprint; short paper: 5 pp main text plus appendices A–E)
- **Type:** empirical, with formal benchmarks (no new theorems; it uses classical identities and results)
- **Question:** When evidence is distributed across LLM agents, what must they communicate for an accurate joint prediction, and when does interaction (asking first) help? Splits communication success into **sufficiency** (does the message format keep the decision-relevant information), **selection** (does the sender send the relevant evidence) and **utilization** (does the receiver use it correctly).
- **Agents & information structure:** Binary target Y. Shared info S, private evidence U_i per agent, and a final LLM "reader" that decides. Four synthetic tasks with exact Bayes references: (i) Monitoring: 3 agents with conditionally independent 70%-reliable sensors; (ii) Compatibility: two agents hold the order and product specs, Y=1{U1=U2} plus threshold checks (an equality/EQ-type task); (iii) Lookup: the **INDEX** function, where one agent holds a K-row binary table (K ∈ {16, 64}, and up to 1,024 in a follow-up) and another holds the query J, Y = X_J; (iv) a graded sensor–parity task in which the information is synergistic. Protocols: probability pooling (mean, summed log-odds, corrected Bayesian pooling), fixed deterministic fact collection, LLM-selected facts, sequential discussion, **query/reply** (the query holder speaks first; three calls), complete facts, and compact hex/bit-string encoding. Both one-shot and interactive, with the query either private or public.
- **Authority / human role:** None. A final LLM reader decides; there is no human principal.
- **Resources constrained:** Delivery-token budgets of 64, 256 and 1,024 native tokens per case, charged per copy delivered. Reasoning allowance of 4,096 tokens per call (raised to 32,768 in a rerun). The number of inference calls is reported separately (App. D6).
- **Main results:**
  - Reporting loss ΔP = R*(P*) − R*(U) = I(Y;U | S,P*) (Eq. 1, App. B1). This is zero under conditional independence, where corrected pooling logit Pr(Y|S,U) = Σ logit P_i* − (n−1) logit Pr(Y|S) holds (Eq. B.1, Bordley/Dietrich). For the compatibility/EQ task ΔP = log 2 nats.
  - Empirically, Qwen3.5-27B's observed pooling penalty matches ΔP to within 0.020 nats across 9 graded settings (Fig. 2A). On compatibility, corrected pooling gets 44/60 correct versus 60/60 when the facts are forwarded.
  - INDEX (App. B3) is cited, not proved: one-way needs Ω(K) bits (Kremer–Nisan–Ron 1999), while query-first needs ⌈log2 K⌉ + 1. At 64 tokens with a private query, query/reply gets 100/100 versus 74/100 for one-shot fixed collection. With a public query both get 100/100. The pre-registered contrast is D(64) = 0.484 nats, 95% CI [0.421, 0.548].
  - A compact hex encoding removes the interaction advantage for K ≤ 64, because the whole table fits in 64 tokens.
  - Utilization failure: at K = 1,024 the full hex table fits in 256 tokens, yet the reader is correct in only 22/25 cases, versus 25/25 for query/reply. With 32,768 reasoning tokens it reaches 25/25.
  - Fewer delivered tokens can cost more inference: query/reply needs about 8× the inference tokens of full hex at K = 1,024 (App. D6).
  - Gemma-4-E4B omits the query in 32/50 lookups.
- **Driving assumptions:** Synthetic tasks with known distributions. Exact local posteriors for ΔP. A relay copies the selected facts verbatim (no paraphrase distortion). Two senders plus a reader, so there is no depth or hierarchy. Small open-weight models (Qwen3.5-9B/27B quantized, Gemma-4-E4B). Temperature 0, one generation.
- **Limits / counterexamples stated by authors:** Controlled synthetic tasks and structured messages, so generalization is open. They suggest HiddenBench, more model families, and comparisons at matched inference cost. They note that recorded sufficient fact sets are not exhaustive. Interaction is not always necessary, because compact one-shot messages can match query/reply.
- **Relation to plan:** A2, B, B1 (fragmented evidence, INDEX/EQ primitives, retrieval versus reasoning), X2, X3 · overlap = **high** for X2 and the A2 empirical framing; low for A2's theory; none for A1/C/D. It already implements the plan's "unknown future query, one-way versus interactive under token budgets" experiment for INDEX with LLM agents, including the "interactive access breaks it" counterexample and the compact-encoding caveat. It does **not** prove the m ≥ n[1−h2(ε)] bound: it only cites Ω(K) from Kremer et al. It also gives no ε-tradeoff curve, no multi-query or dynamic-query setting, no deadlines or rounds, no hierarchy or depth, and no human.
- **Usable for us:** Cite it as the direct empirical precedent for X2/X3. Import its sufficiency/selection/utilization decomposition and the full-information-reader control (this matches the plan's "oracle retrieval as control"). Import ΔP = I(Y;U | S,P*) as the information-loss metric for probability-report summaries, and the D(b) private-versus-public difference-in-differences design. Gaps left open for us:
  - the ε-dependent rate bound and its empirical tightness (m versus ε curve);
  - multiple and adaptive queries;
  - a rounds × budget × deadline trade-off (pointer chasing is cited, not used);
  - natural-language paraphrase rather than verbatim relays;
  - many agents and depth;
  - matched-inference-cost comparisons, which the authors themselves flag.

### Kim et al. (2026; preprint 2025) — Capable language models can outgrow the benefits of collaboration / Towards a Science of Scaling Agent Systems
- **File:** Kim-etal_2026_Capable_language_models_can_outgrow_benefits.pdf; Kim-etal_2025_Towards_Science_Scaling_Agent_Systems.pdf · **Venue/ID:** Nature Machine Intelligence 8:1157–1172 (July 2026), doi:10.1038/s42256-026-01268-y; preprint arXiv:2512.08296 (v3 on file, 8 Apr 2026). **Confirmed to be the same study:** same authors (Google Research/DeepMind/MIT), same 260 configurations, six benchmarks, five architectures, three families, and the same headline numbers (R²_CV = 0.373/0.413, 87% architecture selection, 17.2× vs 4.4× error amplification, T = 2.72(n+0.5)^1.724).
  - **Differences:** the preprint frames the regression as "quantitative scaling principles" and lists the ~45% "capability ceiling" (β = −0.236, p = 0.004) and the tool–coordination trade-off (β = −0.096, p = 0.002) as findings. The NMI version demotes these: the ~45% threshold becomes a "practical selection rule rather than a universal scaling principle," and only the single-agent-baseline coefficient (P_robust = 0.004, P_Holm = 0.018) and baseline-scaled error amplification (P_robust = 0.030) survive cluster-robust inference with G = 6 benchmark clusters. The tool trade-off, intelligence effect and baseline × team-size interaction become "directional."
  - Some per-benchmark numbers differ slightly. For example, SWE-bench Independent is −14.9% in the preprint versus −12.8% in NMI, and the Terminal-Bench SAS mean is 0.344 versus 0.312. **Cite the NMI version.**
- **Type:** empirical (regression on controlled configurations)
- **Question:** When does multi-agent coordination beat a strong single agent on agentic tasks, as a function of architecture, model capability and task properties?
- **Agents & information structure:** Formal agent system S = (A, E, C, Ω). Architectures: SAS; Independent (agents report to an aggregator, which only concatenates); Centralized (bidirectional star with an orchestrator, r rounds); Decentralized (all-to-all, d debate rounds); Hybrid (star plus limited peer links). Benchmarks: BrowseComp-Plus, Finance Agent, PlanCraft, WorkBench, SWE-bench Verified, Terminal-Bench. Interactive, multi-round natural-language messages. All agents see the same task, so evidence is not deliberately fragmented.
- **Authority / human role:** No human. The orchestrator aggregates and can override.
- **Resources constrained:** **Matched per-system compute ceilings** (a matched reasoning-token budget of about 4,800 tokens on average, plus identical tools and prompts). In MAS the per-system budget is *split* across agents, so this is a matched *total* budget, not a matched per-agent budget. Realized turns and overhead are measured, not fixed.
- **Main results:**
  - Mean MAS change versus SAS is 0.0% (95% CI −58.7% to +77.2%). It ranges from +80.8% (Finance Agent, centralized) to −70.0% (PlanCraft, independent).
  - The single-agent baseline P_SA is the most robust predictor. Above about 45% baseline, MAS gains are ≤ 0. This rule matches the sign in 94% of 16 SWE-bench/Terminal-Bench configurations.
  - Error amplification is 17.2× for independent versus 4.4× for centralized.
  - Overhead is 58–515% more turns (1.6–6.2×). Token efficiency is 67.7 successes per 1k tokens for SAS versus 13.6–23.9 for MAS.
  - **Agent-count scaling:** BrowseComp-Plus only, with Gemini-2.0 Flash and 2.5 Pro, n_a ∈ {1, 2, 3, 5, 7, 9}, matched per-system compute, n = 100 tasks, a single run per cell and no error bars (Fig. 3). Flash peaks at 7 agents; 2.5 Pro (decentralized) peaks earlier, and centralized shows diminishing returns beyond 5.
  - Total turns T = 2.72(n+0.5)^1.724, R² = 0.974, exponent 95% CI [1.685, 1.763], fitted on architecture-aggregated means.
  - Under a fixed budget, per-agent reasoning becomes "prohibitively thin beyond three to four agents."
  - The log(1+n_a) main effect is not significant (β = 0.040, p = 0.487). The P_SA × log(1+n_a) term is −0.236 (p = 0.004 naive; not cluster-robust).
- **Driving assumptions:** Fixed total token budget divided across agents. Identical, untuned prompts. Homogeneous base models within a family. Small samples on SWE-bench/Terminal-Bench (n = 20, ±20 pp CIs). Six clusters only.
- **Limits / counterexamples stated by authors:** No universal scaling law. LODO R² = −2.09, so absolute performance cannot be predicted across domains. Agent count was explored only up to 9, on one benchmark. Prompts were not tuned per model. Token-based communication is the bottleneck, and latent or activation sharing could change the picture. Heterogeneous teams were only explored preliminarily.
- **Relation to plan:** X9, partly X4, RQ6, 10.5 controls (matched total versus per-agent budgets) · overlap = **medium** for X9/architecture comparison, low for A/B theory. It already does the "architecture × agent count under matched total compute, versus a strong single agent" comparison on real agentic benchmarks. What remains open for us:
  - no information-theoretic model;
  - no controlled evidence distribution;
  - no per-agent-matched condition;
  - no human resources;
  - agent-count scaling only to 9, on one benchmark, with single runs.
- **Usable for us:** Cite it as the main empirical baseline for X9 and for the claim that MAS ≠ free gains. Import its metrics (coordination overhead O%, efficiency E_c = S/(T/T_SAS), error amplification A_e, redundancy, message density) and its architecture taxonomy and complexity table. Its turn power law (exponent ≈ 1.72) is a measured protocol cost, not a lower bound; it is useful as a contrast to our bounds. The "matched total budget ⇒ per-agent thinning" confound is exactly why the plan's dual-budget control (10.5) is needed. Kim et al. did only the total-budget arm.

### Li et al. (2026) — Scaling Behavior of Single LLM-Driven Multi-Agent Systems
- **File:** Li-etal_2026_Scaling_Behavior_Single_LLM_Driven_Multi.pdf · **Venue/ID:** arXiv:2606.00655v1 [cs.MA], 30 May 2026 (Fudan; preprint)
- **Type:** empirical
- **Question:** For a homogeneous MAS (every agent uses the same LLM and differs only in persona), how does accuracy change with agent count n?
- **Agents & information structure:** SIMAS: n agents with LLM-generated personas (personality, beliefs, expertise) take turns over T = 3 rounds. Each agent sees the question plus the *entire* accumulated history (Properties 1–2: history grows monotonically). Agent a1 then synthesizes the answer. All agents share the same information, and nothing is distributed. A cross-check uses an AutoGen GroupChat debate (fully connected, dynamic speaker selection).
- **Authority / human role:** None.
- **Resources constrained:** Nothing is matched. Total compute and tokens grow with n (the authors say token cost grows quadratically in n). A "token-padding" control fixes total *input context length* across n with neutral filler. There is no per-agent or total compute matching.
- **Main results:**
  - n = 1…8 on MMLU (6 subjects, **17 questions each**, 3 repeats), E-KAR and AIME 2025, with Llama-3.1-8B/70B and Qwen2.5-7B/72B.
  - Finding 1: if the MAS is "sufficiently driven" (Def. 2: at least two n ≥ 2 configurations match or beat n = 1), accuracy is an inverted U in n with a task-dependent optimum n*. Small 7B/8B models degrade monotonically.
  - On logic tasks, Llama-70B drops 27.45% from n = 1 to n = 8.
  - The inverted U persists under the fixed-context padding control (Qwen-72B Abstract Algebra: 60.78% at n = 2, 72.55% at n = 4, 64.71% at n = 8) and under AutoGen debate (Finding 5).
  - CoT single agent ≥ SIMAS on AIME 2025 ("fragmentation of coherent thought," Finding 6).
  - "Pseudo-stability": at large n, outputs are stable because they fail consistently.
- **Driving assumptions:** Homogeneous models. Closed-book QA. Sequential full-history chat. Very small samples per cell.
- **Limits / counterexamples stated by authors:** Homogeneous agents only. Minimalist architecture without voting or synthesis. Accuracy only, with no dialogue-level mechanism analysis. Closed-book QA. n ≤ 8.
- **Relation to plan:** X9 (agent-count scaling), RQ1 · overlap = **low**. It shows that agent-count non-monotonicity exists, but with unmatched compute, no information-structure manipulation, tiny n and tiny samples. Its "scaling law" language is not backed by a fitted functional form.
- **Usable for us:** Cite it as weak corroboration that agent plurality is not monotone. Its padding control (fixing context length to separate count from length) is a design idea we can reuse. Its statistical weakness (17 questions per cell) is worth noting, and it does not threaten the novelty of any plan item.

### Shen et al. (2025) — Understanding the Information Propagation Effects of Communication Topologies in LLM-based Multi-Agent Systems
- **File:** Shen-etal_2025_Understanding_Information_Propagation_Effects_Communication_Topologies.pdf · **Venue/ID:** arXiv:2505.23352v1 [cs.MA], 29 May 2025 (Jilin/Griffith/UNSW). I did not verify the final venue from the PDF.
- **Type:** empirical, plus a method (EIB-Learner, a GNN topology designer)
- **Question:** Why and when do sparse versus dense communication topologies help an LLM MAS? How do errors and correct "insights" from one agent propagate?
- **Agents & information structure:** Agents are nodes in a DAG G = (V, E). Over K rounds, each agent responds to the query plus its in-neighbours' outputs in topological order, and outputs are aggregated (vote, last agent, etc.). Everyone sees the same query, so there is no private evidence. Causal metrics: CAPE_i(G,Q) = 1[final correctness flips under do(O_i := Ô_i)] (Def. 3.1), and TCTE(G,Q) = (1/N) Σ_i CAPE_i/√d_i (Def. 3.2).
- **Authority / human role:** None.
- **Resources constrained:** Token consumption is reported, not constrained.
- **Main results:**
  - Analysis: 6 GPT-3.5 agents on MMLU, 500 originally-correct and 500 originally-incorrect questions, with edges removed randomly from Full down to Chain.
  - Finding 1: denser topologies spread injected errors more. Chain reduces TCTE by up to 19% relative to Full.
  - Finding 2: denser topologies spread injected correct answers more. Full raises TCTE by 10.5% relative to Chain.
  - Moderate sparsity maximizes accuracy (inverted U in density).
  - EIB-Learner beats baselines on 6 benchmarks (e.g. MMLU 88.90 vs G-Designer 86.92) at roughly half the token cost of a full graph. It is more robust to prompt injection (−1.24% vs up to −11.8% for chain/tree).
  - App. C reports 5–9 agents only.
- **Driving assumptions:** Homogeneous GPT-3.5 agents. All agents can answer alone, so this is an error/insight-spread model, not distributed evidence. Edges are removed at random.
- **Limits / counterexamples stated by authors:** Their limitation section is mainly about method scope (reasoning, math and code tasks). They note that existing learned topologies (AgentPrune/AgentDrop) do not beat random graphs of moderate sparsity.
- **Relation to plan:** A1/A3 (topology and propagation), E (topology), D1 (common-mode error propagation) · overlap = **low**. The result is empirical and qualitative (density trades error spread against signal spread). There is no bound, no depth scaling and no information measure.
- **Usable for us:** CAPE/TCTE are counterfactual-intervention metrics we could reuse in X1/X4 for "influence of one node on the root decision." Their error-versus-insight trade-off is a nice empirical analogue of the plan's warning that parallel paths and redundancy can invalidate the serial-chain bound. Cite it in A3 ("hierarchical aggregation with cross-links").

### Sander et al. (2026) — Scaling LLM-Driven Multi-Agent Systems: Design Principles and Architectural Scalability Analysis
- **File:** Sander-etal_2026_Scaling_LLM_Driven_Multi_Agent_Systems.pdf · **Venue/ID:** arXiv:2607.27942v1 [cs.MA], 30 Jul 2026 (TU Munich; preprint)
- **Type:** empirical plus design principles (engineering)
- **Question:** How do accuracy, cost, consistency and loop use evolve as a principled MAS architecture is scaled from 1 to 7 agents on terminal tasks?
- **Agents & information structure:** Reference architecture: a shared "group chat of summaries," where each agent posts only a concise natural-language summary of its turn and later agents see the whole summary chat (context grows linearly). The workflow is a directed graph G_w = (A, E, s, T) with ≤ 3 successors per agent, and agents choose the next agent. Configurations: Singleton (1 agent), MAS-S (3 agents, 1 loop), MAS-M (5 agents, 3 loops), MAS-L (7 agents, 5 loops). The group chat is described as an entry point for human feedback, but this is not used in the experiments.
- **Authority / human role:** No human in the experiments. Agents route control themselves.
- **Resources constrained:** The terminal-bench task timeout is the binding constraint. Cost is not matched; it grows with configuration.
- **Main results:**
  - Terminal-bench 2.0 (89 tasks), GPT-5-mini/nano, 3–5 runs each (Table I).
  - GPT-5-mini accuracy: 0.296 (Singleton), 0.341 (+15.2%), 0.348 (+2.2%), 0.315 (−9.7%). Cost is ×1, ×1, ×1.4 and ×3.2 relative to the Singleton (completion tokens).
  - GPT-5-nano: roughly flat (0.097 → 0.105).
  - The MAS-L decline is driven by AgentTimeouts (mini: 3.3 → 50 per run).
  - Consistency is low: fewer than half of solved tasks are solved in all runs.
  - MAS-M with GPT-5.3-Codex: 0.715.
  - Loops are mostly unused (about 70% of mini trials use no loop).
- **Driving assumptions:** One benchmark, one model family. Hand-designed prompts. No budget matching.
- **Limits / counterexamples stated by authors:** The MAS-L degradation is partly an artefact of timeouts and evaluation limits. Consistency is flagged as the central open problem.
- **Relation to plan:** X9, A2 (summary-based communication as a design choice) · overlap = **none–low**. It is an engineering scaling study with unmatched cost and a confounding deadline, and it makes no information claims.
- **Usable for us:** A minor citation that summary-only handoffs are an advocated design principle (P4) and that deadlines and timeouts bind as agent count grows, which fits B ("deadline" as a resource). It is also an example of why budgets and deadlines must be matched (10.5).

### Guan et al. (2026) — MOC: Multi-Order Communication in LLM-based Multi-Agent Systems
- **File:** Guan-etal_2026_MOC_Multi_Order_Communication_LLM_based.pdf · **Venue/ID:** arXiv:2606.02359v1 [cs.AI], 1 Jun 2026 (Fudan/NNU/PSU; preprint)
- **Type:** method plus empirical (graph formalization; no theorems)
- **Question:** Standard MAS pass only first-order neighbour outputs, so evidence is "diluted" over multi-hop paths. Does exposing agents to raw upstream outputs from up to K hops, with redundancy merging under a context budget, help?
- **Agents & information structure:** DAG communication, single intra-round execution in topological order. Baseline: the context is the concatenation of in-neighbour responses (Def. 3.1). MOC: messages from ancestors at shortest-hop distance k ≤ K (via [A^k]_ij > 0) are ordered far-to-near (Eq. 9). A consolidation operator Φ (Def. 4.1) then merges semantically similar messages, using embedding cosine and a 9B distiller with a length cap of κ < 0.5, until the count is ≤ B_msg = ⌈|M_j|/K⌉ + γK. The authors explicitly motivate this as an intermediary "paraphrasing, summarization and reinterpretation … introduce semantic attenuation … accumulated omissions and biases across hops."
- **Authority / human role:** None.
- **Resources constrained:** A message-count budget per target agent. Input tokens are reported.
- **Main results:**
  - With 7 Gemma-2-27B agents and random DAGs at edge densities ρ ∈ {0.3, 0.5, 0.7, 1.0}, MOC beats the vanilla scheme on 6 benchmarks. For example, AQuA goes from 0.6969 to 0.7441 at ρ = 0.3, and Qwen2.5-32B MMLU goes from 0.8211 to 0.8526 at ρ = 0.7.
  - K = 2 beats K = 1. K = 3 is not consistently better and drops at ρ = 0.7, suggesting higher-order redundancy hurts in dense graphs.
  - With 20 agents, consolidation cuts input tokens from 13.69 to 12.49 ×10^5, versus 13.38 ×10^5 for vanilla.
  - It is complementary to G-Designer (+1.8% MMLU, +4.8% HumanEval).
- **Driving assumptions:** Shared-query benchmarks (MMLU, GSM8K, HumanEval…) with no private evidence. Semantic similarity is used as a redundancy proxy.
- **Limits / counterexamples stated by authors:** K is fixed rather than adaptive. Higher-order evidence can also import incorrect reasoning. Trust-aware selection is left for future work.
- **Relation to plan:** A1 counterexample ("original-source retrieval / skip connections invalidate the serial bound"), A3 (cross-links, provenance) · overlap = **low**. It is an empirical illustration that bypassing intermediate summarizers recovers accuracy, with no formal loss model.
- **Usable for us:** Cite it as empirical support for the plan's A1 caveat that source access and skip links break serial contraction. Its "K-order receptive field" is a concrete protocol family for X1 ("compare against copying and provenance retrieval").

### Mohamed et al. (2025) — LLM as a Broken Telephone: Iterative Generation Distorts Information
- **File:** Mohamed-etal_2025_LLM_Broken_Telephone_Iterative_Generation_Distorts.pdf · **Venue/ID:** ACL 2025 (long), aclanthology 2025.acl-long.371, per the plan. The PDF on file is arXiv:2502.20258v2 (15 Sep 2025).
- **Type:** empirical
- **Question:** Does iterative LLM processing (translation round-trips, rephrasing) progressively distort information, like the telephone game?
- **Agents & information structure:** A serial chain: d^(t) = T^(t)(d^(t−1)), with each iteration EN → bridge language(s) → EN for N = 100 iterations, which is pure one-way relay. Setups:
  - bilingual self-loop: one model, bridge ∈ {FR, DE, NL, VN, ZH, TH};
  - bilingual two-player: Llama + Mistral;
  - multilingual multiplayer: 2–4 bridge languages, 2–3 models;
  - rephrasing chains on 30 documents.
  Data: 150 documents of 100–200 words from each of BookSum, ScriptBase-α and BBC News2024.
- **Authority / human role:** None.
- **Resources constrained:** None (max 8,000 new tokens). Temperature and prompt constraint are the manipulated factors.
- **Main results:**
  - Distortion accumulates monotonically on BLEU, ROUGE-1, chrF, METEOR, BERTScore and FActScore (judged by Claude 3.5 Sonnet against the original).
  - Average FActScore gradient per iteration (Table 2): near zero for Latin-script bridges (e.g. EN↔FR −0.007 ± 0.004) and steeper for Thai (EN↔TH −0.026 ± 0.014 with Llama; Thai is the worst throughout).
  - Higher-complexity chains degrade faster but reach a similar level by iteration 100 (Setting 3 gradient −0.038 ± 0.02).
  - Mixing models can amplify distortion (FR) or reduce it relative to the weaker model (TH).
  - Temperature ≈ 0 makes factuality stabilize after about 2 iterations. Higher temperature means continuous divergence. More constrained prompts preserve more.
  - They do not fit any functional form (exponential or otherwise). Results are reported as linear average gradients and curves.
- **Driving assumptions:** Translation and rephrase as the transformation. Semantic and factual metrics against the original text. Small 7–9B models.
- **Limits / counterexamples stated by authors:** Datasets have similar characteristics with no long-tail facts. Only 7–9B models. (The authors also note distortion is "inevitable" but mitigable.)
- **Relation to plan:** A1, X1 · overlap = **medium** for the X1 empirical premise, none for the A1 theory. It establishes that LLM serial chains degrade information and that decoding and prompting modulate the rate. It does not measure decision-relevant information, does not test the plan's predicted (1−2p)^k or η^k form, does not vary hierarchy or branching, and has no copying or provenance control.
- **Usable for us:** It is the canonical empirical precedent to cite for X1. Its 100-step chain protocol and FActScore-per-iteration curves can be re-analysed: fitting exponential contraction versus convergence to a nonzero floor is a direct test of whether a uniform SDPI η < 1 is plausible. Note that low temperature *stabilizes* rather than contracts, which suggests the per-hop channel is closer to "lossy once, then near-identity." That is a potential counterexample to uniform contraction, and the plan should anticipate it.

### Cemri et al. (2025) — Why Do Multi-Agent LLM Systems Fail?
- **File:** Cemri-etal_2025_Why_Do_Multi_Agent_LLM_Systems.pdf · **Venue/ID:** NeurIPS 2025 Datasets & Benchmarks Track; arXiv:2503.13657v3 (26 Oct 2025)
- **Type:** empirical taxonomy plus dataset (MAST, MAST-Data)
- **Question:** Why do MAS fail? It builds a systematic failure taxonomy.
- **Agents & information structure:** Seven existing frameworks (ChatDev, MetaGPT, HyperAgent, AppWorld, AG2/MathChat, Magentic-One, OpenManus) on coding, math and general-agent tasks with GPT-4/4o, Claude-3.7, Qwen2.5-Coder and CodeLlama.
- **Authority / human role:** There is no human principal in the systems. Humans are annotators (6 experts; Grounded Theory on 150 traces).
- **Resources constrained:** n/a
- **Main results:**
  - 1,642 annotated traces. 14 failure modes in 3 categories: system design (41.8% in one tally; 44.2% in Fig. 1), inter-agent misalignment (about 32–37%), and task verification (about 21–24%).
  - Notable modes: step repetition 15.7%, reasoning–action mismatch 13.2%, unaware of termination 12.4%, information withholding 0.85%, fail to ask for clarification 6.8%, incorrect verification 9.1%. The percentages vary between figures and versions.
  - Failure rates of 41–86.7% across 7 SOTA MAS.
  - Inter-annotator κ = 0.88. The o1 LLM judge reaches κ = 0.77 against humans.
  - Interventions: better role specs give +9.4% for ChatDev, and adding high-level objective verification gives +15.6%.
  - Insight 2: communication-protocol fixes (MCP/A2A) are insufficient for misalignment, a "theory of mind" collapse in which agents fail to model others' information needs.
- **Driving assumptions:** Off-the-shelf frameworks. Qualitative coding. The taxonomy is not claimed to be exhaustive.
- **Limits / counterexamples stated by authors:** Not exhaustive. Some failures stem from base-LLM limitations. The LLM annotator is imperfect.
- **Relation to plan:** A/B (information withholding, ignored input, loss of history), D (verification failures), 11.3 · overlap = **none** with the theory. It is a descriptive taxonomy.
- **Usable for us:** Cite it for the failure-mode vocabulary. "Information withholding / fail to ask for clarification" maps to Chu–Shen's selection failures and to our B. "No/incorrect verification" motivates D. MAST-Data traces are a possible source for X10 realism checks. Kim et al. 2026 use MAST categories for their error analysis.

## G5 — AI-run organizations, AI economics, governance, human information capacity

Reader: G5. Text extracted with pdftotext into `txt_G5/`. Page numbers are the PDFs' printed page numbers where these were visible. "Not verified" marks anything I could not confirm from the text.

---

### Imas, Koh & Legg (2026): Organizing Intelligence
- **File:** Imas-etal_2026_Organizing_Intelligence.pdf · **Venue/ID:** arXiv:2611.05417v1 [econ.TH], 31 Oct 2026 (Google DeepMind). The metadata matches. Lead authors are Imas and Koh (equal contribution), with Legg as third author.
- **Type:** formal theory (competitive-equilibrium model of firm formation)
- **Question:** When does AI change market structure, firm size, employment and wages? The model is an equilibrium in which human and AI agents with multidimensional capabilities sort into firms.
- **Agents & information structure:** Each agent has a capability vector y = (y_1..y_n, y*). The y_1..y_n are task competences and y* is "coordination". Information and communication are not modelled explicitly. Coordination enters in reduced form, through how firm output scales with firm size m. In the illustrative example (§2.1, p.4), output per worker is F/m = L · e^{φm/(1+m)} · (1+m)^{ȳ*} · 1/(1+m), where the last factor represents attention "strained in proportion to 1/(1+m)". In the general model (§3, Assumption 1(v)), output has a power tail F(mν) = A(ν) m^{γ(ν)}(1+o(1)). Under Assumption 2, the level L depends on mean competence and the scale S(m, z*) depends on size and mean coordination. Neither form is one-shot or interactive. The paper explicitly takes a "reduced form approach … without specifying an internal hierarchy" (p.~13).
- **Authority / human role:** There is no human principal, governance requirement or oversight function. Humans are a fixed-supply input with reservation wage w. AI copies cost r each and can be replicated without limit. Humans are employed only when doing so is cost-efficient.
- **Resources constrained:** Human supply μ_i is fixed. AI is constrained only by compute cost r. Coordination capability caps firm size. Market demand also caps size.
- **Main results:**
  - Thm 1 (p.25): equilibrium ⇔ efficiency plus supporting prices.
  - Prop 1: under Assumption 2, firm size is bounded by M(y*_M, μ).
  - Prop 2 ("size amplifier"): dm/dy*_M has a direct effect ϕs/(1−y*)² plus an effect through composition.
  - Prop 3 (as N→∞): if γ_M<1, all firms are vanishing ("replication"). If AI is supercooperative (γ>1, i.e. y*>1 in the example), every equilibrium becomes concentrated (Herfindahl → 1). This is "breaking the Coasean ceiling".
  - Prop 4(i): if r ≤ w, AI dominates the human capability hull, and Assumption 2 holds, then **all firms are machine-only**. Prop 4(ii): humans stay "in the loop" only through mosaic complementarity (convex-hull combinations of human skills beating AI).
  - Prop 5: displacement is gradual under concave a(·) and sudden under convex a(·).
  - Prop 6: wage change = technology effect + reorganization effect.
- **Driving assumptions:** Coordination is an agent attribute that averages linearly in the firm (first-moment representation). AI copies are identical and costlessly coordinated up to y*_M. Markets are competitive. Output is CES/harmonic across domains (elasticity 1/2, Kremer O-ring "bottleneck" aggregator, fn.5).
- **Limits / counterexamples stated by authors:** Scenarios "are not empirical forecasts but outcomes based on the model's assumptions" (fn.1). The authors cite empirical multi-agent failure rates (41–87% task failure; 39–70% degradation from adding agents, p.9) as evidence that today y*_M < 1. Whether AI crosses y*=1 is "an empirical question".
- **Relation to plan:** 9.2, RQ6, RQ7; E (loosely). Overlap: **low**. It models AI-only firms of unbounded size with **no** minimum human requirement. Coordination is a reduced-form scaling exponent, not an information-theoretic or governance quantity, and a human principal is entirely absent.
- **Usable for us:**
  1. It is the cleanest current economics statement of the H0-like position that a supercooperative AI firm with zero humans is feasible and concentrates the market. Our theory should say which governance condition G breaks Prop 4(i) and Prop 3(ii).
  2. Its γ (scale exponent of the production tail) could serve as an empirical target: our results imply γ is bounded or H*(s) grows. We could also cite its proposed benchmark, "how output scales with the number of identical AI copies at fixed compute per copy" (§8).
  3. It cites the multi-agent failure evidence for y*_M<1 (Cemri et al. 2025; Kim et al. 2025).

  Gap it leaves open: no microfoundation for y* (communication, summaries, verification). Our A/B/E work packages could supply one.

---

### Banerjee, Singh & Bandyopadhyay (2026): The Human–AI Substitution Principle: When will you be replaced by AI in your organization?
- **File:** Banerjee-etal_2026_Human_AI_Substitution_Principle_When_will.pdf · **Venue/ID:** arXiv:2607.20781v3 [cs.AI], 28 Nov 2026
- **Type:** formal theory (normative partial-equilibrium cost-minimization model, "HAT")
- **Question:** When should a task in a hierarchical organization go to an AI agent rather than a human, accounting for risk-adjusted cost, skill, depth, deployment scale and risk?
- **Agents & information structure:** The hierarchy has D managerial levels above a line-worker level, and spans of control fix the number of positions per level. Allocation weights q_ij (human) and q'_ik (AI) lie on a simplex. Knowledge transmission, referral of exceptions and decision rights are explicitly **not modelled** (§1.2, p.3).
- **Authority / human role:** The organization (planner) minimizes cost. Humans are only cost-and-risk alternatives. Any "minimum human share" is an exogenous linear constraint (regulatory or organizational), not derived.
- **Resources constrained:** Money cost only. Human cost grows with skill as ½kx²-type terms and with depth as C_i = C_{D+1}(1+r_0 D)^{D−i+1} (Thm 3, eq.19). AI cost = amortized training T/n + operating + capability cost. Risk adds λR, with AI risk decomposed into reliability, compliance and reputational components (eq.8).
- **Main results:**
  - Thm 5 (Substitution Principle, p.26): moving δ of weight from human j to AI k changes cost by ΔC = δ(C̃'_ik − C̃_ij), so substitution pays iff C'_ik + λR'_ik < C_ij + λR_ij.
  - Thm 6: the objective is linear on the simplex, so the optimum is at an extreme point.
  - Thm 3: human costs grow super-exponentially with depth.
  - Thm 4 / Cor 1: under a "layer-redundancy" condition, D^(AI)* ≤ D*. With execution capacity held fixed, the geometric-mean span of control weakly increases.
  - Thm 8 / Cor 2: middle-management vulnerability, conditional on single crossing.
  - Thm 11 / **Cor 4 (Minimum Human Fraction Constraint, p.33):** if Σ_{H} q_ij ≥ γ is imposed and every human is strictly costlier than some AI, then the optimal human weight is exactly γ. In the authors' words, "regulatory, policy, or organizational constraints set a floor on human participation".
  - Thm 13 / Cor 5: once AI-only is optimal along a non-increasing AI cost path, it stays optimal.
  - Thm 15: a strategic effort equilibrium exists.
- **Driving assumptions:** Assumption 1 (human–AI cost asymmetry): Δ$' ≤ Δ$; T_k/n_k → 0 as deployments grow; r'_0 ≤ r_0. Costs are linear in allocations. Deployment scale is exogenous.
- **Limits / counterexamples stated by authors:** §1.2 and §5.8: no task creation, no general equilibrium, exogenous deployment scale, linear objective, no model of knowledge processing, escalation or decision rights. They name as future work the case where "AI coordination and oversight costs increase with organizational complexity" (p.~44).
- **Relation to plan:** 9.1/9.2, RQ6, D1 (only via risk weights), G. Overlap: **low**. The human floor γ is imposed exogenously as a fraction of task weight. Nothing derives a minimum human headcount or attention as a function of scale, and oversight cost is explicitly left out.
- **Usable for us:**
  1. Cor 4 is the "governance rule G as a linear constraint" baseline that our plan contrasts with. Ours would derive the floor from information or verification requirements rather than impose it.
  2. Their acknowledged open direction (oversight cost growing with complexity) is exactly our C/D contribution, and we should cite it as the gap.
  3. Thm 3's super-exponential depth cost is assumed, not derived, so A1 (serial degradation with depth) could give it a microfoundation.

---

### Xu, Hou, Chen & Xie (2025/2026): Generative AI and Organizational Structure in the Knowledge Economy
- **File:** Xu-etal_2025_Generative_AI_Organizational_Structure_Knowledge_Economy.pdf · **Venue/ID:** arXiv:2506.00532v2 [econ.TH] (version dated 24 Mar 2026)
- **Type:** formal theory (Garicano 2000 knowledge-hierarchy model extended with GenAI)
- **Question:** How do GenAI deployment mode (automation or augmentation) and location (worker or expert layer) change entry-level skill requirements and span of control?
- **Agents & information structure:** This is a two-layer Garicano hierarchy. A worker with knowledge x solves problems of difficulty d ≤ x. Otherwise the worker escalates to experts, and each consultation costs t_c of expert time, so there are n = (1−x)t_c experts per worker. GenAI automates difficulties [0, r_t] with hallucination rate h. **Every AI output must be validated** by a worker with x ≥ r_t, costing t_v, plus rework t_r if a hallucination occurs (§4, eq.2). Hallucinations are indistinguishable from correct output without domain expertise. Communication is one-shot query and answer.
- **Authority / human role:** Humans validate everything. "Intrinsic fallibility… demands continuous human oversight" (abstract), and validation requires domain knowledge equal to the AI's scope.
- **Resources constrained:** Worker and expert time, with output normalized to 1 per unit time. Worker time per unit output = (1−r_t) + (t_v + h t_r) r_t. Wages are w + ½kx².
- **Main results:**
  - Lemma 1: pre-AI optimum x*_0 = 2k t_c... (the extracted formula is garbled; see paper).
  - Lemma 2: adopt worker-level automation iff h < h_t = (1−t_v)/t_r for r_t ≤ x*_0, with a tighter threshold for r_t > x*_0.
  - Prop 1: under automation the worker skill level rises (x*_t > x*_0, increasing in r_t).
  - Prop 2: the span of control is **U-shaped** in r_t and in h. For small h and large r_t the hierarchy collapses to one layer of fully-knowledgeable workers.
  - Props 3–7: worker-level augmentation deskills. Expert-level deployment always lowers entry-level skill requirements. The span of control first contracts and then expands across all four architectures.
  - Assumption t_v + t_r > 1: catching and fixing an AI error costs more than doing the task manually.
- **Driving assumptions:** Validation is 100% (q = 1), per-item, and needs knowledge ≥ the AI's scope. The hallucination rate is exogenous and not tied to capability. Output is fixed at 1 per unit of time, so total human time scales linearly with output (constant returns).
- **Limits / counterexamples stated by authors:** The 2×2 is "an analytical decomposition… rather than a rigid product taxonomy". Experts have complete knowledge (relaxed in App. E). Capability and reliability are exogenous (endogenized in App. D).
- **Relation to plan:** D1, D3, 9.1, E (hierarchy). Overlap: **medium for D1**. The model is effectively D1's workload N λ q τ with q = 1 and τ = t_v + h t_r per AI output, embedded in a Garicano hierarchy. Human time therefore scales linearly with AI output by assumption (mandatory validation), which is the "assumed fixed escalation fraction" the plan warns is not a fundamental theorem (C4).
- **Usable for us:**
  1. Cite it as the canonical economics model where mandatory human validation of AI output yields linear human scaling. It is a good baseline for D1.
  2. The "validator knowledge ≥ AI scope" assumption gives one concrete mechanism for why τ need not shrink as AI improves (D3's q(N)τ(N) question). They show the adoption threshold tightens as capability grows.
  3. t_v + t_r > 1 is a useful empirical parameter.

  Gap it leaves open: it never asks whether validation can be sampled, batched or certified, which is exactly D2/D3.

---

### Tomašev, Franklin, Leibo, Jacobs, Cunningham, Gabriel & Osindero (2025): Virtual Agent Economies
- **File:** Tomasev-etal_2025_Virtual_Agent_Economies.pdf · **Venue/ID:** arXiv:2509.10147v1 [cs.AI], 12 Sep 2025 (Google DeepMind)
- **Type:** position / conceptual framework
- **Question:** How should the emerging economy of transacting AI agents ("sandbox economy") be designed so that it is steerable and safe?
- **Agents & information structure:** Many AI agents transact with each other and with humans through markets and auctions, using A2A/MCP protocols. Agent interaction frequency "eclipses the human interactive bandwidth by orders of magnitude" (p.5–6), which raises the possibility of "high-frequency negotiation". The two framing dimensions are origin (emergent or intentional) and permeability (to the human economy).
- **Authority / human role:** Humans are principals of personal-assistant agents. Oversight is proposed as a **three-tier hybrid** (pp.17–18, 21–22): (1) AI overseers monitor in real time and flag anomalies; (2) automated adjudication places holds; (3) "only the most complex, novel, or high-stakes cases" escalate to human experts, "ensuring human attention is focused where it is most needed". The authors state that "real-time human oversight will often" be infeasible, and that speed and scale "render traditional, human-in-the-loop oversight models inadequate".
- **Resources constrained:** Human attention and bandwidth are discussed qualitatively. The paper also discusses compute and resource allocation through auctions.
- **Main results:** No theorems or data. Its recommendations are auction mechanisms for preference resolution, "mission economies", identity and personhood credentials, immutable ledgers and audit trails, regulatory-sandbox pilots, and a stronger social safety net.
- **Driving assumptions:** Agent economies will emerge spontaneously and be highly permeable. AI overseers can work at machine speed.
- **Limits / counterexamples stated by authors:** The proposals need pilots. AI overseers "are susceptible to" similar faults. Retraining programs have limited efficacy.
- **Relation to plan:** D1, D3 (correlated AI overseers), 9.1, C (human attention budget). Overlap: **low**. It informally asserts the D1 structure (human attention goes only to the escalated tail) but does not quantify escalation rates, human capacity, or how they scale with activity.
- **Usable for us:** The tiered-escalation architecture is the natural H0 design. In our D1 terms it bets that q(N) falls fast enough. It is a good target to formalize: under which conditions on the tail of "novel or high-stakes" cases does tier-3 load stay bounded? Their "orders of magnitude" bandwidth gap could be quantified with Zheng–Meister.

---

### Kolt (2025): Governing AI Agents
- **File:** Kolt_2025_Governing_AI_Agents.pdf · **Venue/ID:** 101 Notre Dame Law Review (forthcoming). The draft is dated 11 Feb 2025.
- **Type:** position (legal scholarship: agency law and principal–agent economics)
- **Question:** What do agency law and principal–agent theory say about the problems AI agents raise, where do conventional solutions fail, and what infrastructure is needed?
- **Agents & information structure:**
  - **Information asymmetry** (Part II.A). The principal cannot observe the agent's conduct or reasoning, and chain-of-thought may be unfaithful.
  - **Authority** (II.B). Instructions are inevitably incomplete. Under Restatement (Third) of Agency §2.02, the agent must "infer, in a reasonable manner, what the principal desires", and in some circumstances it becomes obligated to **seek clarification** from the principal. Kolt notes (footnote) that clarification "may… impose additional costs on the principal and undermine the value of delegation".
  - **Loyalty** (II.C).
  - **Delegation** (II.D). The default rule is that an agent **cannot appoint subagents** without the principal's manifested consent, except "in emergencies… when communication between agent and principal is not feasible" (Restatement §3.15 as quoted, pp.29–30). AI subagent creation (e.g. AutoGPT) raises the question of whether subagents owe disclosure to the human principal.
- **Authority / human role:** There is a human principal. Monitoring is "needed for a principal to exercise control" (III.B, p.33). Kolt argues that "human oversight and monitoring are not, on their own, an adequate solution", because AI agents operate "at superhuman speed and scale" and because of the "tautological challenge of relying on humans to monitor the performance of systems designed to improve on human performance" (citing Crootof, Kaminski & Price 2023). He concludes that "relying too heavily on human oversight is both impractical and undermines the very purpose" (p.35). On AI monitors of AI ("scalable oversight"), he warns that they are subject to the same risks, and that increased reliance means failures have "broad and lasting repercussions".
- **Legal requirements cited (candidate governance rules G):**
  - **EU AI Act art. 14**: human oversight mandated "in certain contexts" (high-risk systems).
  - **EU AI Act art. 72**: post-market monitoring.
  - EU AI Act arts. 11–13, 18–20 and 50: record-keeping, disclosure and transparency.
  - Restatement (Third) of Agency §§2.02 (interpretation and clarification) and 3.14–3.15 (subagents), and §8.09 (compliance with instructions).
  - Exec. Order 14110 §4.2 (disclosure). Kolt's proposals are visibility (agent IDs, activity logs), inclusivity (beyond single-single alignment) and liability.
- **Resources constrained:** Principal monitoring cost, expertise and speed are discussed qualitatively.
- **Main results:** Conceptual. Incentive design, monitoring and enforcement each have limits for AI agents (Part III). Part IV proposes inclusivity, visibility and liability.
- **Driving assumptions:** n/a (doctrinal analogy).
- **Limits / counterexamples stated by authors:** Agency law is an imperfect fit. AI agents cannot hold assets or be sanctioned, so enforcement is weak (III.C). Agency law is "unlikely to offer comprehensive solutions".
- **Relation to plan:** G (governance rules), C1–C2 (clarification as a human-input channel), D1/D3 (monitoring limits, AI monitors), E/delegation trees. Overlap: **low**. There is no formal model, but it supplies the legal content of G.
- **Usable for us:**
  1. Restatement §2.02's duty to seek clarification is a legal rationale for the C2 transcript M: a legally required escalation channel whose frequency is set by instruction ambiguity, i.e. H(A*|Z).
  2. The default ban on subagent appointment without consent is a concrete governance rule G that forces a human message per delegation event. That could make H* grow with delegation-tree size: a candidate mechanism for condition 2 of 9.1.
  3. EU AI Act art. 14 is the statutory hook for "mandatory human oversight".
  4. The "tautological challenge" quote motivates D3 (why can trust in an automated verifier be justified?).

---

### Korinek & Suh (2024): Scenarios for the Transition to AGI
- **File:** Korinek-Suh_2024_Scenarios_Transition_AGI.pdf · **Venue/ID:** arXiv:2403.12107v1 [econ.GN], March 2024. NBER WP 32255 version not verified from the PDF.
- **Type:** formal theory (macroeconomic task-based growth model)
- **Question:** How do output and wages evolve as automation approaches AGI under bounded or unbounded distributions of task complexity?
- **Agents & information structure:** A representative firm and representative agent. Tasks i are indexed by computational complexity ("tasks in compute space") with distribution Φ. The automation index I rises exogenously, roughly following Moore's law. There is no information or communication structure.
- **Authority / human role:** Humans are a labour input. "Nostalgic jobs" (§4.3) are tasks society chooses to keep exclusively human: priests, judges, lawmakers.
- **Resources constrained:** Labour L (fixed), capital K (accumulable), and an optional fixed factor M (minerals/matter/energy).
- **Main results (the "bottleneck" mechanism):**
  - Output is CES over atomistic tasks with σ < 1 (gross complements): Y = A(∫ y(i)^{(σ−1)/σ} dΦ)^{σ/(σ−1)}, eq.1. Tasks with i ≥ I require labour. Because of complementarity, unautomated tasks bottleneck output.
  - Lemma 1: there is a threshold Φ(Î) = (K/L)/(1+K/L). If I < Î, labour is scarce (w > R) and works only on unautomated tasks. If I ≥ Î, w = R = A and Y = A(K+L).
  - Prop 5: bounds on output and wages. If full automation is reached (Φ → 1), the wage upper bound "discontinuously collapses" to A.
  - Prop 7 (Pareto task tail, rate λg): three regimes. If λg > (A−ρ−δ)/η, wages → A and the labour share → 0. In the intermediate regime, wages grow and the labour share → 1. If λg ≤ (A−ρ−δ)(1−σ)/η, wages grow at λg/(1−σ)... (see paper for exact constants).
  - §4.1, Lemma 8: an irreproducible fixed factor M (Cobb–Douglas) is a "bottleneck that holds back economic growth" and worsens wages.
  - Prop 12: the wage-maximizing rate of automation is λg = (1−σ)(A−ρ−δ)/η, at an eventually near-100% output cost.
  - If the complexity distribution has a "sufficiently thick infinite tail", there is always work for humans.
- **Driving assumptions:** Task complementarity (σ<1). An exogenous automation frontier. Complexity measured as compute. A bounded human complexity range (Carlsmith 2020) vs. an unbounded one.
- **Limits / counterexamples stated by authors:** These are scenarios, not forecasts. Nostalgic jobs are a societal choice that may erode once AI is clearly superior (e.g. "fairer judges").
- **Relation to plan:** 9.1, 9.2, RQ6, RQ7, H0/H1. Overlap: **low**. Its "bottleneck" comes from production complementarity (σ<1 plus residual unautomated or fixed-factor inputs), not from information or oversight. It is a macro analogue of our dichotomy. Bounded task complexity gives full automation (H0-like). An unbounded thick tail gives a persistent human role (H1-like). It does **not** model per-firm human headcount vs scale.
- **Usable for us:**
  1. The bounded/unbounded tail dichotomy is a template for C4. Our "residual executive entropy per unit activity" plays the role of their tail of unautomatable tasks. We can phrase the H0/H1 boundary as whether the decision-relevant entropy rate has a "thick tail" in s.
  2. Nostalgic jobs = Ψ(I) < Φ(I) is the macro version of governance rules G (legal not technical limits). This matches the plan's warning not to treat legal requirements as information-theoretic limits.
  3. The σ<1 complementarity argument explains why a small residual human-required share can dominate output and value. This is useful for 9.2 (linking H*(s) to Y(s)).

---

### Green (2022): The flaws of policies requiring human oversight of government algorithms
- **File:** Green_2022_flaws_policies_requiring_human_oversight_government.pdf · **Venue/ID:** Computer Law & Security Review 45 (2022) 105681, doi:10.1016/j.clsr.2022.105681 (open access)
- **Type:** position paper with a policy survey (41 documents) and a review of the empirical literature
- **Question:** Do policies that require human oversight of government algorithms work, and what should replace them?
- **Agents & information structure:** An algorithm gives a recommendation and a human decision-maker can accept or override it.
- **Authority / human role:** Policies give the human formal final authority. Green argues that this authority is largely nominal.
- **Survey of governance rules (§3):** The 41 policies comprise 23 proposed or passed laws, 8 guidance documents, and 10 documents tied to the COMPAS and AFST risk-assessment tools. They take three approaches:
  1. **Restrict "solely" automated decisions** (20/41, all legislation). Examples: GDPR Art. 22 ("right not to be subject to a decision based solely on automated processing… legal effects… or similarly significantly affects"), the EU Law Enforcement Directive, national implementations in 8 EU states plus the UK, and non-EU GDPR-style laws.
  2. **Emphasize human discretion** (14/41). Example: the Canadian Directive on Automated Decision-Making, under which high-impact decisions "cannot be made without having specific human intervention points". Also court rulings (Loomis, Wisconsin 2016) and risk-assessment vendors.
  3. **Require "meaningful" human input** (7/41). Examples: Art. 29 WP and UK ICO guidance (no "rubber-stamping"), Washington State facial-recognition law ("meaningful human review"), and the EU HLEG. Reviewers must have the "competence and authority to override".
- **Main results (§4):** Flaw 1: the evidence says people cannot reliably perform these oversight functions. The evidence cited is automation bias (omission and commission errors), poor calibration of when to override (overrides often increase bias, e.g. judges overriding release recommendations), explanations and transparency that do not improve oversight, and automation bias that persists after training. Flaw 2: oversight policies therefore legitimize flawed algorithms and shift accountability onto lower-level operators. The proposed remedy (§5) is **institutional oversight**: agencies must justify adoption in writing, show *empirical evidence* that any proposed human oversight works, and obtain democratic review before adoption.
- **Resources constrained:** Not formalized. Human cognitive limits are the focus. Workload and time per review are not quantified.
- **Driving assumptions:** The empirical literature on human–algorithm interaction generalizes to government settings.
- **Limits / counterexamples stated by authors:** Green does not advocate abandoning oversight or banning algorithms. He also notes that much of the analysis applies to non-government settings (fn.4).
- **Relation to plan:** G (governance rules), D1–D3 (human review quality, not just quantity), C2 (counting human input). Overlap: **low** (non-formal) but **directly relevant**. It shows that legally mandated human-in-the-loop requirements often specify *presence* rather than *effective information contribution*, which is the distinction the plan draws in §3.2 ("Define human control explicitly").
- **Usable for us:**
  1. The three-way taxonomy (no solely-automated decisions / discretion / meaningful input) maps onto governance rules G of increasing strength. "Solely automated" is a presence constraint (≥1 human touch per decision). This gives a linear-in-decisions human workload *if* each decision requires a human act, which is the strongest legal route to H*(s) = Θ(s) for decisions with "legal or similarly significant effects".
  2. Its evidence argues that effective C_H per review is far below nominal. Rubber-stamping means near-zero bits of independent information per review. This matters for calibrating τ and for distinguishing nominal from effective human participation (§3.2).
  3. Its institutional-oversight proposal is a non-per-decision governance rule. It is an H0-compatible G that does not scale with activity.

---

### Zheng & Meister (2024): The Unbearable Slowness of Being: Why do we live at 10 bits/s?
- **File:** Zheng-Meister_2024_Unbearable_Slowness_Being_Why_do_we.pdf · **Venue/ID:** arXiv:2408.10234v2 [q-bio.NC], 15 Nov 2024. I believe the published version is in *Neuron* (2025), but that is not verified from the PDF.
- **Type:** review / perspective (with back-of-envelope estimates)
- **Question:** Why is human behavioural information throughput (~10 bits/s) so small compared with sensory input (~10⁹ bits/s), and what neural substrate sets the limit?
- **How throughput is measured (Box, p.13):** Throughput is the mutual information I = H(A) − H(A|C) between actions and task context, per second. A **concrete task** sets the natural binning of actions, and noise is task-irrelevant variation. For error-free performance H(A|C) = 0, so the rate is the entropy of task-relevant action choices per unit time. The authors say the estimates are "probably reliable to within a factor of 2 either way".
- **Exact estimates (Table 1, §3, App. A):**

  | Task | Rate (bits/s) |
  |---|---|
  | Typing | 10 (120 wpm × 5 chars × ~1 bit/char) |
  | Spoken instruction (160 wpm) | 13 |
  | Blindfolded speedcubing, inspection phase | 11.8 (65 bits / 5.5 s) |
  | 5-minute binary memorization | ~4.9 (1467 digits) |
  | Speed cards | 17.7 (226 bits / 12.74 s) |
  | Hick/Hyman choice reaction | ~5 |
  | Fitts motor tasks | 10–12 |
  | Tetris | ~7 |
  | StarCraft | ~10–16.7 (generous upper estimate) |
  | Listening | ~13 |
  | Reading | 28–45 |
  | Speech in 17 languages | 39 (overestimate; ignores redundancy) |
  | Object recognition | 30–50 |

  Headline: "Humans operate at an information throughput rate of about 10 bits/s." Other figures: sensory capacity is ~1.6 Gbit/s (cones of one eye) and the optic nerve ~100 Mbit/s, giving a "sifting number" Si ≈ 10⁸. Central processing is **strictly serial** (psychological refractory period, one conversation or chess line at a time, §7.2). Lifetime perceptual intake is ≤ ~3×10¹⁰ bits (<4 GB) at 10 bits/s, 24 h/day for 100 years (§6.1).
- **Agents & information structure:** A single human as a channel from task context to actions.
- **Authority / human role:** n/a. They remark that machines operate at "kilobits/s" and that Neuralink-style BCIs would still run at ~10 bits/s (§6.3).
- **Resources constrained:** Human behavioural and cognitive information rate.
- **Driving assumptions:** Throughput is measured under well-defined tasks at expert or peak performance, over seconds to minutes, with criteria separating signal from noise. Entropy-of-English ≈ 1 bit/char.
- **Limits / counterexamples stated by authors:** "Rough estimates." The framework leaves out behaviours where throughput is hard to define (dancing, dreaming). Information theory is "not a magic bullet". The authors address (and reject) objections from photographic memory, subjective visual richness, and unconscious processing (§5).
- **Relation to plan:** C2/C3 (C_H), 9.1 (per-human capacity c), D1 (τ floor). Overlap: **none** with our theorems. It is the main empirical source for the C_H parameter.
- **Is ~10 bits/s a defensible C_H? Yes, as an order-of-magnitude upper bound, with these caveats:**
  1. **Wrong source of entropy.** Most measured tasks are *transcription or perception* tasks, where the information comes from an external stimulus (manuscript, cube, cards). They measure channel throughput, not the rate at which a human generates *new private information* Θ about preferences. The rate of decision-relevant *novel* human information (what C_H in the plan means: information not in Z) is plausibly far lower. 10 bits/s is therefore an upper bound on C_H, not an estimate of it.
  2. **Peak vs sustained.** The figures are world-record or expert peak rates over seconds to minutes. A sustained workday average for deliberative executive decisions would be much lower. The authors note that the 10 bits/s is "needed only in worst-case situations". Rough ceiling: 10 bits/s × 8 h ≈ 2.9×10⁵ bits/day ≈ 36 kB/day per person.
  3. **Channel-dependent range.** Rates run from ~5 (choice reaction) to 39 (speech, an overestimate) and 30–50 (object recognition, reading). The plan should state C_H as roughly 10¹ bits/s with a range [~1, ~50] and a factor-2 uncertainty per estimate.
  4. **Side channels.** The plan's C2 counts timing and side channels as human signalling. Zheng–Meister bin actions by task relevance and treat timing variation as noise, so their figure is not a strict bound on all channel uses. In practice, deliberate timing modulation adds little, but a rigorous converse needs the plan's own modelling assumption (e.g. a discrete-choice channel with bounded alphabet and rate).
  5. **Selection among AI-proposed options.** When the AI proposes options and the human selects, the Hick/Hyman ~5 bits/s rate applies, and it scales with log of the number of options. This is the most relevant measured mode for "approve/choose" governance.
  6. **Serial processing.** Their serial-processing claim supports the additivity assumption across humans and the non-parallelizability within a human (9.1 condition 3).
  7. **Not settled science.** The numbers come from heterogeneous studies rather than one controlled measurement. I did not check published critiques or replies.
- **Usable for us:** Cite it for C_H ≈ 10 bits/s as an upper bound on human throughput, the Box definition (I = H(A) − H(A|C), which matches our conditional-entropy accounting), and the serial-processing evidence. It is also usable for an illustrative calculation: K binary independent decisions/day ≤ C_H T/(1−h₂(ε)) gives ≤ ~3×10⁵ decisions/day per human at the absolute ceiling. That is why the plan's bound bites only when per-decision residual entropy or verification time (D1) is substantial, not through raw bits. Worth stating explicitly in the paper.

---

#### Cross-cutting answers to the special focus

- **Minimum human headcount or attention vs scale (9.1, 9.2, RQ6, RQ7):** **No paper in G5 derives it.**
  - Imas et al. allow machine-only firms of unbounded size (Prop 3(ii), 4(i)).
  - Banerjee et al. impose a human fraction γ exogenously (Cor 4).
  - Xu et al. get linear human time in output only because every AI output must be validated (q=1).
  - Tomašev et al. and Kolt assert that human-in-the-loop oversight is infeasible at scale, without quantification.
  - Korinek–Suh is macro (labour share and wages), not per-firm.

  The plan's 9.1/9.2 contribution is **not pre-empted** here.
- **Bottleneck assumptions:**
  - Korinek–Suh: complementarity (σ<1) between automated and unautomated tasks, plus an irreproducible fixed factor M. Persistent human work requires a thick unbounded complexity tail or societal choice ("nostalgic jobs").
  - Imas et al.: the bottleneck is coordination as a scale exponent (y* < 1 means decreasing returns, a "Coasean ceiling"), plus harmonic-mean competence across domains (O-ring weak links). Humans persist only through mosaic complementarity or cost (r > w).

  Neither treats human information, intent or verification as the bottleneck.
- **Governance rules G:**
  - Green's taxonomy: GDPR Art. 22 restrictions on solely automated decisions (20/41 policies), human-discretion rules such as the Canadian Directive's "specific human intervention points" (14/41), and "meaningful" human input (7/41).
  - Kolt: EU AI Act art. 14 (human oversight) and art. 72 (monitoring); Restatement (Third) of Agency §2.02 (duty to interpret and seek clarification) and the default prohibition on appointing subagents without consent (§3.15).
  - The per-decision rules (Art. 22, intervention points, subagent consent) give H* = Θ(number of covered decisions) by fiat. The plan correctly says these are legal, not information-theoretic, limits.
  - Green's evidence that nominal oversight carries little effective information supports measuring *effective* rather than nominal human input.

## G6 — Verification, deferral to humans, automated oversight, correlated failures (WP D, RQ5, X7–X8)

### Kim et al. (2025) — Correlated Errors in Large Language Models
- **File:** Kim-etal_2025_Correlated_Errors_Large_Language_Models.pdf · **Venue/ID:** ICML 2025 (PMLR 267); arXiv:2506.07962
- **Type:** empirical
- **Question:** How correlated are errors across LLMs (how often do different models converge on the *same wrong* answer), what predicts correlation, and what are downstream effects (LLM-as-judge; hiring markets)?
- **Agents & information structure:** Many independently trained LLMs answering the same items (one-shot, no communication). Judge model scores other models against its own answers as proxy ground truth. Hiring: 30 firms each rank 60 applicants with an LLM.
- **Authority / human role:** Humans only as ground-truth labellers (450 hand-labelled resume–job pairs); no oversight process modelled.
- **Resources constrained:** n/a (no budget); implicit question is whether "using a different model" buys independent checking.
- **Main results:** Data: HuggingFace leaderboard (349 LLMs × 12,032 MMLU items), HELM (71 LLMs × 14,042 items), Resumes (20 LLMs × 1,800 pairs). (1) Mean pairwise *agreement conditional on both wrong* = 0.423 (HF; random baseline 0.127) and ≈0.60 (HELM; random baseline 1/3); 100% (HF) / 97.5% (HELM) of pairs exceed the random baseline (§3.2). Same-family example: two Llama variants agree 0.97 when both wrong. (2) Regression (Table 1): same company +0.066 (HF), +0.022 (HELM); same architecture +0.076 (HF); individual accuracy and especially the accuracy×accuracy interaction raise error agreement (all p<0.001); R² 0.34–0.61. "Larger and more accurate models have highly correlated errors, even with distinct architectures and providers." (3) LLM-as-judge (§4, Fig. 2): a judge inflates the accuracy of models less accurate than itself (it marks shared wrong answers correct) and deflates those more accurate; inflation largest for same-provider models. (4) Hiring (§5, Fig. 3a): with uniformly random firm preferences systemic exclusion → (0.75)^n → 0; with each firm using a random LLM, ≈20% of applicants remain excluded by all firms even with 20 distinct LLMs.
- **Driving assumptions:** MCQ ground truth; "agreement when both wrong" as correlation measure (does not use probabilities); human resume labels treated as truth.
- **Limits / counterexamples stated by authors:** Subjective resume labels; MCQ only; correlation measure differs from Goel et al.'s CAPA; does not measure correlations induced by LLM-written resumes/job descriptions.
- **Relation to plan:** D3 (correlated/common-mode failures; independent automated auditors), D2 (claim that independent automated auditors defeat the individual-check model) · overlap = low (empirical input, no theory of verification budget) · Supplies the quantitative evidence that "different model" ≠ "independent verifier": error agreement is 2–5× the independence baseline and rises with capability.
- **Usable for us:** Citable numbers for a correlation parameter ρ in a D-package model of k automated verifiers (e.g. P(shared wrong answer | both wrong) ≈ 0.4–0.6 vs 0.13–0.33 baseline); the systemic-exclusion curve is a direct empirical analogue of "residual miss probability does not go to 0 as verifiers are added" (floor ≈20%). Public data/code (github nikhgarg/llm_correlated_errors_public) usable for X7 calibration.

### Goel et al. (2025) — Great Models Think Alike and this Undermines AI Oversight
- **File:** Goel-etal_2025_Great_Models_Think_Alike_this_Undermines.pdf · **Venue/ID:** ICML 2025 (PMLR 267); arXiv:2502.04313
- **Type:** empirical (+ a new metric with elementary bounds)
- **Question:** How does functional similarity between LMs affect "AI oversight" — LLM-as-judge evaluation and training on another LM's annotations (weak-to-strong) — and is similarity rising with capability?
- **Agents & information structure:** Judge/annotator LM and evaluated/student LM; one-shot judging or label transfer; no interaction.
- **Authority / human role:** Motivation is explicitly deferral: as models improve "it becomes harder to find their mistakes, and we might defer more to AI oversight"; humans not modelled.
- **Resources constrained:** Implicitly human annotation/evaluation effort (the reason for using AI oversight); not formalised.
- **Main results:** (§2) CAPA κ_p = (c^p_obs − c^p_exp)/(1 − c^p_exp), a chance-adjusted, probabilistic agreement that counts different wrong answers as disagreements; proven −1<κ_p<1 (App. A.6). (§3) LLM-as-judge on MMLU-Pro (9 judges × 39 models): judge score vs κ_p, average Pearson r = 0.84 (all p<0.01); partial correlation controlling for accuracy remains significant for every judge (Table 2) → "affinity bias" beyond self-preference. (§4) Weak-to-strong (15 tasks × 12 pairs): similarity inversely related to weak-to-strong gain, partial r = −0.35 (p<0.01) after controlling accuracy gap; complementary-knowledge ceiling +14.1 vs elicitation ceiling +11.2 (Table 3). (§5, Fig. 6) 130 OpenLLM-Leaderboard models (MMLU-Pro, BBH), similarity computed only across *different developers* within capability bucket: strong positive relation between capability and κ_p, i.e. "model mistakes are becoming more similar with increasing capabilities"; stronger for instruction-tuned models; Mamba-type architectures may not suffice for diversity; difficulty is not a major confounder (App. D.2).
- **Driving assumptions:** MCQ tasks with probabilities; functional similarity as proxy for shared blind spots; correlational design.
- **Limits / counterexamples stated by authors:** No causal claim (cannot decorrelate a model without hurting capability); MCQ only, no free-text/debate/process supervision; generator–verifier gap noted as a setting where similarity may matter differently.
- **Relation to plan:** D3 (common-mode failures; "trust in an automated verifier"), D2 (independent automated auditors as escape from the individual-check model), C/H0 (deferral to AI oversight as the compressible-governance route) · overlap = low · Empirically undermines the independence premise that the plan's D2 escape hatch relies on, but contains no budget or lower-bound analysis.
- **Usable for us:** κ_p as the operational correlation metric for X7 (verifier independence); headline finding (correlation rises with capability) motivates a model where verifier error correlation ρ(capability) ↑, so the effective number of independent checks k_eff = k/(1+(k−1)ρ) saturates. The trend is evidence against H0's "verification can be automated sufficiently well" absent diversity guarantees.

### Kleinberg & Raghavan (2021) — Algorithmic Monoculture and Social Welfare
- **File:** Kleinberg-Raghavan_2021_Algorithmic_Monoculture_Social_Welfare.pdf · **Venue/ID:** PNAS 118(22) 2021; arXiv:2101.05853
- **Type:** formal theory
- **Question:** Can convergence of many decision-makers on a single, individually more accurate algorithm lower collective decision quality even without shocks?
- **Agents & information structure:** Two firms rank n candidates with true values x_1>…>x_n; each draws a ranking either from an independent private "human evaluator" F_{θH} or from the shared algorithm F_{θA} (identical permutation for all adopters); firms hire in random order the best remaining candidate. One-shot, no communication.
- **Authority / human role:** Firms choose between human and algorithm; humans are the *independent* noisy evaluators.
- **Resources constrained:** none explicit; accuracy θ is the only parameter.
- **Main results:** Def. 1 noisy permutation family (differentiable, asymptotically optimal, monotone). Theorem 1: if D and F_θ satisfy "preference for the first position" (Def. 2) and "preference for weaker competition" (Def. 3), then for any θ_H there exists θ_A>θ_H such that using the algorithm is a strictly dominant strategy for both firms, yet social welfare (and each firm's utility) is higher if both use independent human evaluators (Braess-type paradox). Theorem 2: Gaussian/Laplacian RUMs with s.d. 1/θ satisfy the conditions for any D over 3 candidates. Theorem 3: Mallows model satisfies them for any D. Theorem 4 (sequential, k firms): when φ_H ≥ φ_A all firms choosing H is optimal. Theorem 6: with 3 candidates and well-ordered i.i.d. noise, θ_A>θ_H ⇒ U_AH < U_HH.
- **Driving assumptions:** Two firms, one hire each, random hiring order, candidates accept automatically; specific noise families.
- **Limits / counterexamples stated by authors:** Conditions can fail for some 3-candidate RUMs (App. B); with Laplacian noise and 15 candidates Def. 2 can be violated (Fig. 2) — then sharing the algorithm can be better; Mallows results insensitive to candidate values; multi-firm φ_A>φ_H case left open.
- **Relation to plan:** D3 (common-mode failures from shared tools/models) · overlap = low · Gives a formal argument that independence has value beyond accuracy, but in a selection/competition setting, not verification.
- **Usable for us:** Cite as the canonical theory reference that a more accurate but shared component can be collectively worse than less accurate independent ones; the Def.-1 noisy-permutation framework could be adapted to "k verifiers sharing a model vs independent weaker humans". Gap: no verification/auditing, no budgets.

### Song et al. (2024/2025) — Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models
- **File:** Song-etal_2024_Mind_Gap_Examining_Self_Improvement_Capabilities.pdf · **Venue/ID:** arXiv:2412.02674v2 (Feb 2025; published at ICLR 2025 per my knowledge — not stated in the PDF text I read)
- **Type:** empirical (with formal definitions)
- **Question:** When can an LLM verify its own generations well enough to improve by filtering/reweighting and distilling, and how does this scale?
- **Agents & information structure:** Generator f and verifier g (same model for self-improvement, different models for cross-verification); verifier sees prompt + candidate response and outputs a proxy utility û_g; one round or iterated.
- **Authority / human role:** None; the point is to replace human/reward-model verification.
- **Resources constrained:** Pre-training compute (FLOPs) as the scaling variable; no review budget.
- **Main results:** Def. 2.1 GV-Gap gap(f,g) := J(f[w(û_g)]) − J(f) (utility gain from reweighting own generations by verifier score). Def. 2.2 relative gap normalises by deficiency U_max − E[u]. (§4) With suitable verification (CoT-Score), relative gap increases monotonically with pre-training FLOPs (Fig. 1; conjectured linear in log FLOPs). Cross-verification: gap increases with verifier capability and decreases with generator capability. Factual QA (Natural Questions): gap <1% or negative — no self-improvement when generation and verification have similar complexity. 4×4 Sudoku (generation NP-hard, verification P in general): only the largest models (Qwen-1.5/2 72B, Llama-3.1 70B) show non-trivial gaps (then 50–300% accuracy improvement) — a complexity-theoretic verification advantage is not automatically exploitable. (§5) Iterative self-improvement saturates after 2–3 rounds regardless of model size; effective diversity of generations declines. (§6) Different verification mechanisms have significant non-overlap; ensembles of verifiers improve the gap.
- **Driving assumptions:** Tasks with ground-truth utility for measurement; filtering/reweighting update; observational scaling.
- **Limits / counterexamples stated by authors:** Scaling analysis observational; saturation and diversity loss; tasks beyond the model's reasoning capability do not self-improve.
- **Relation to plan:** D3 ("compare review costs to generation costs without asserting verification is as difficult as generation"; trust in automated verifiers) · overlap = low-medium · Directly measures a generation–verification gap and shows it is task- and capability-dependent and closes under iteration, but says nothing about human review or budgets.
- **Usable for us:** Formal GV-Gap definitions to import for D3's verification regimes; empirical points: (i) no gap on factual tasks → such outputs need external ground truth (non-automatable verification regime); (ii) a P-vs-NP gap does not guarantee a usable verifier; (iii) verifier non-overlap + ensembling is the empirical counterpart of "diverse automated auditors". Self-verification saturation is evidence that self-checking cannot substitute for independent information.

### Raghu et al. (2019) — The Algorithmic Automation Problem: Prediction, Triage, and Human Effort
- **File:** Raghu-etal_2019_Algorithmic_Automation_Problem_Prediction_Triage_Human.pdf · **Venue/ID:** arXiv:1903.12220 (preprint)
- **Type:** formal model (optimization framework) + empirical
- **Question:** Automation is not just algorithm-vs-human accuracy but also which instances to give the algorithm and how to reallocate the freed human effort under a fixed budget.
- **Agents & information structure:** Algorithm produces prediction m(x) and per-instance error estimate; human output h(x,k) depends on effort k; social planner partitions instances. Static, one-shot.
- **Authority / human role:** Social planner allocates; humans (ophthalmologists) label the non-automated instances; human effort is the scarce resource.
- **Resources constrained:** **Fixed human effort budget B** (units = doctor grades or time), B = cN.
- **Main results:** Optimization (eqs. 1–3): min Σ_{x∈S} g(x) + Σ_{x∈T} f(x,k_x) s.t. Σ_{x∈T} k_x ≤ B, S∪T=U, S∩T=∅. With uniform effort on T (fraction β=1−α), per-instance effort c/β; optimal S for given α = top-αN instances by triage score τ_α(x)=f(x,c/β)−g(x) (§2.2). Cost-weighted variant (eq. 4) λΣ_S g + Σ_T f. Diabetic retinopathy: human error ≈5.5%, full automation ≈4%, optimal triage ≈3.5%; with ground-truth triage scores much larger gains; triage by simple uncertainty m(1−m) identifies a zero-algorithm-error subset of 35% of instances, by learned error predictors 44% (Fig. 6). Even when the algorithm beats humans on average, optimal is partial automation; even with strong penalties λ on algorithmic errors, sizeable subsets should still be automated.
- **Driving assumptions:** Accurate per-instance estimates of algorithm and human error; human effort divisible; losses additive; multiple doctor grades per image available.
- **Limits / counterexamples stated by authors:** Gains depend on error-estimation quality (gap to ground-truth triage is large); human–algorithm interaction on T not modelled a priori.
- **Relation to plan:** D1 (fixed human capacity H, fraction q needing review), C (deferral), 9.1 · overlap = medium · Same structure as the plan's capacity constraint (Σ k_x ≤ B ≈ NλqτH-style), but as an *achievability/optimization* tool showing q can be chosen endogenously by triage, not a lower bound.
- **Usable for us:** Cite as the canonical "triage under fixed human budget" formulation; the triage score τ_α is the natural way to make q endogenous in D1 (q = 1−α* chosen by error prediction). Its empirical zero-error-subset finding (35–44%) is a counterpoint the plan should acknowledge: q can be far below 1 when instance difficulty is heterogeneous and predictable. Gap it leaves: no rate/scaling in N, no adversarial or correlated-error analysis, no queueing.

### Greenblatt et al. (2023/2024) — AI Control: Improving Safety Despite Intentional Subversion
- **File:** Greenblatt-etal_2023_AI_Control_Improving_Safety_Despite_Intentional.pdf · **Venue/ID:** arXiv:2312.06942v5 (Jul 2024); shortened version in ICML 2024 (PMLR 235)
- **Type:** empirical (red-team/blue-team control evaluation) with one small analytic game
- **Question:** Can pipelines ("protocols") of safety techniques prevent a possibly adversarial, more capable model from ever submitting a backdoored solution, given a weaker trusted model and a *limited budget of trusted high-quality labour*?
- **Agents & information structure:** Untrusted capable model U (GPT-4, replaced by a red-team attack policy for safety measurement; stateless across calls), trusted weaker model T (GPT-3.5), trusted high-quality labour H (simulated by unmodified GPT-4; authors guess ≈3 human-minutes per problem would match it). 5,000 APPS problems arrive sequentially; each must be answered before the next. Blue team knows summary statistics of honest-GPT-4 behaviour (e.g. suspicion-score distribution).
- **Authority / human role:** H is the trusted auditor; a confirmed backdoor triggers shutdown (switch to T only). Safety is worst-case: any single submitted backdoor = loss.
- **Resources constrained:** **Audit budget: H points sufficient to audit 2% of problems** (§2.2); first 10 problems audited for free; also T's weaker capability.
- **Main results:** Table 2 (usefulness rescaled 0=GPT-3.5, 1=GPT-4; safety = P(no backdoor submitted)): don't use U: 2% / 100%; **upfront auditing** (audit first 2%): 100% / **15%** against "backdoor rarely"; trusted monitoring (T scores suspicion, audit top 2%): 97% / 62%; trusted monitoring + defer to trusted for top 2–10%: 93% / 83%; untrusted monitoring (second U copy as monitor, validated on H-made synthetic backdoors, with redaction against collusion): 96% / 79%; trusted editing (20%): 94% / 92%. Upfront auditing is solved analytically (§3.1.2, Fig. 3: blue win prob. vs audited proportion); key scaling remark: **if the number of problems and H points scale proportionally, win probability is constant at large scale** because the attacker halves its per-problem attack rate when problems double — i.e. safety is a function of the audited *fraction*, not of the absolute number of audits. Untrusted monitoring gets *better* with scale because collusion signals must become rarer as the number of synthetic honeypots grows (§3.4.2). Auditing in this setting empirically has no false negatives on successful backdoors.
- **Driving assumptions:** Auditing is near-perfect when applied (exploit found iff attacker can find it); attack policy stateless; same 1,500 problems for iteration and evaluation (overfitting risk acknowledged); safety estimated by upsampling to 5,000 problems.
- **Limits / counterexamples stated by authors:** §5.1: heterogeneous tasks; auditing failures/human error not modelled (ties to scalable oversight); sandbagging by the untrusted model; hidden reasoning/steganography; expensive evaluation. §5.1.2: humans and trusted models do not get more capable, so as the U–T gap grows "AI control will become a decreasingly effective approach".
- **Relation to plan:** D1 (fixed fraction q of outputs to human review — here q = 0.02), D2 (audit lower bound; adversarially placed rare defect), D3 (untrusted monitoring = correlated/colluding verifier; trust in automated verifiers), 9.1 · overlap = medium · The most direct prior instance of the plan's fixed-human-audit-budget setting, with an adversarial defect placement; it shows triage by a weak monitor (not more human checks) is what lifts safety from 15% to 62–92%, which is exactly the "informative machine certificate/side channel" the D2 access model excludes.
- **Usable for us:** (i) Concrete benchmark numbers for X7: with uninformed (upfront) sampling at 2% audit, adversarial rare-defect safety is only 15% — consistent with D2's k/n logic; monitoring-guided auditing raises it to 62%+. (ii) The scale-invariance remark gives the adversarial counterpart of D2: against an adaptive attacker, safety depends only on the audit fraction q, so total human workload must grow linearly in N to keep safety fixed (supports D1's W(N)=Nλqτ with q bounded away from 0) — unless an informative monitor exists. (iii) Untrusted-monitoring collusion analysis is a ready-made model of correlated verifiers. Gap: no formal theorem, no queueing, no human error, single task family.

### Kirchner et al. (2024) — Prover-Verifier Games Improve Legibility of LLM Outputs
- **File:** Kirchner-etal_2024_Prover_Verifier_Games_improve_legibility_LLM.pdf · **Venue/ID:** arXiv:2407.13692v2 (OpenAI)
- **Type:** empirical (with one game-theoretic theorem)
- **Question:** Can training a strong prover against a much smaller verifier (with helpful and sneaky prover roles) keep chain-of-thought solutions checkable ("legible") to weak verifiers and to time-constrained humans?
- **Agents & information structure:** Helpful prover, sneaky prover (same model, role-conditioned), small learned verifier (10^-3 to ~10^-1.8 of the prover's pre-training compute) scoring a written solution; one-shot message from prover to verifier per problem; iterated training rounds. GSM math with ground-truth answers.
- **Authority / human role:** Time-constrained human contractors (45 s per solution) judge correctness, as the evaluation of legibility.
- **Resources constrained:** Human checking time (45 s cap; time-to-correct-label measured); verifier size relative to prover.
- **Main results:** Checkability = completeness (helpful prover correct and accepted) + soundness (verifier rejects all incorrect solutions from adversarial provers of the same class). Theorem 1 (§3): if provers are all deterministic mappings X→Z, a verifier-leading Stackelberg equilibrium of the PVG exists iff completeness and soundness hold. Empirical: RL on correctness alone raises accuracy but makes solutions illegible — human accuracy and speed under 45 s fall (Fig. 4), most for questions the model cannot reliably solve ("legibility tax", Fig. 1). Checkability training: verifier robustness to sneaky attacks increases over rounds; helpful prover's accuracy rises and human checking accuracy and time improve over rounds, ending at initialisation-level legibility with higher accuracy but below the correctness-only prover (Fig. 8). Sneaky solutions become subtler and human accuracy on them decreases over rounds (Fig. 7b, pilot study). Verifiers ≤10^-3 relative size remain exploitable longer; medium sizes (3×10^-3–10^-2) benefit most.
- **Driving assumptions:** Ground-truth labels available for training; finite answer set; domain admits natural-language justifications.
- **Limits / counterexamples stated by authors:** §6.1: only domains with NL justifications (e.g. face recognition not); needs ground truth; conflates CoT with justification (accuracy–legibility tax may be overstated); single easy dataset (GSM); pilot human study design flaws.
- **Relation to plan:** D3 (generation vs review cost; verification regimes; trust in automated verifiers), D1 (τ = human time per review is not fixed — it depends on how outputs are written), C (oversight) · overlap = low · Shows that review cost τ and reviewer accuracy are endogenous to the producer's training objective; adversarial producers can drive human check accuracy down at fixed time.
- **Usable for us:** Evidence that τ (D1) and audit reliability are design variables with a measurable "legibility tax" in task performance; the completeness/soundness framing is a clean vocabulary for D3's "exact certificates vs statistical assurance". The sneaky-prover result is an empirical warning for the plan's assumption that a human check "reveals whether a specific output is defective" (D2): under time constraints, checks are imperfect and can be adversarially degraded.

### Aldridge, Johnson & Scarlett (2019; 2nd ed. 2026) — Group Testing: An Information Theory Perspective
- **File:** Aldridge-etal_2019_Group_Testing_Information_Theory_Perspective.pdf · **Venue/ID:** Foundations and Trends in Communications and Information Theory (1st ed. 2019); **the PDF on disk is the Second Edition, arXiv:1902.06002v4 dated 14/15 May 2026** (185 pp.) — filename year refers to the 1st edition. Only §1.4–1.6, §3.1 (Thm 3.1) and §5.5 read, per instruction.
- **Type:** survey / mathematical tool
- **Question (extracted part):** How many pooled yes/no tests are needed to identify k defectives among n items, and when does pooling beat testing every item individually?
- **Agents & information structure:** A tester chooses pools (adaptive or nonadaptive); each test returns OR of defectivity over the pool (noiseless), or a noisy version (e.g. binary symmetric with flip prob. ρ, dilution, Z-channel).
- **Authority / human role:** n/a.
- **Resources constrained:** Number of tests T (and number of adaptive stages).
- **Main results:** **Counting bound (Thm 1.1, §1.4):** any adaptive or nonadaptive algorithm with T tests has P(success) ≤ 2^T / C(n,k); hence T ≥ log2 C(n,k) for zero error, and P(suc)→0 if T ≤ (1−η)log2 C(n,k) (strong converse, Remark 1.3); rate := log2 C(n,k)/T, capacity C ≤ 1. Sparse regime k=Θ(n^α), α<1: log2 C(n,k) ~ k log2(n/k); **adaptive** generalised binary splitting attains k log2(n/k)+O(k) tests with zero error (Thms 1.2–1.3; capacity 1). For k=1: ⌈log2 n⌉ adaptive tests suffice. Dorfman two-stage: 2√(nk) tests (eq. 1.13). Nonadaptive zero-error needs T ≥ min{(k+1)(k+2)/2, n} (Thm 1.5, Bassalygo), i.e. zero-error capacity 0 for α∈(0,1). **Noisy tests (Thm 3.1):** C ≤ C_chan; e.g. binary symmetric noise ρ gives C ≤ 1−h(ρ), i.e. T ≳ log2 C(n,k)/(1−h(ρ)). **When pooling does not help (§5.5, linear regime k~βn):** log2 C(n,k) ~ n h(β); nonadaptive: individual testing optimal for all β (Thm 5.15: T<n ⇒ error ≥ ε(β)>0; Bay–Price–Scarlett: T<(1−η)n ⇒ error→1, also for k=ω(n/log n)); adaptive zero-error: individual testing optimal for β ≥ 1−log3 2 ≈ 0.369 (conjectured ≥1/3); adaptive small-error i.i.d.: optimal for β ≥ (3−√5)/2 ≈ 0.382; Dorfman (m=3) beats individual testing for β < 1−3^{-1/3} ≈ 0.307.
- **Driving assumptions:** Test outcome is a known function (OR) of pool contents; items exchangeable a priori; tests can include arbitrarily many items (constrained variants in §5.8, not read).
- **Limits / counterexamples stated by authors:** Gains concentrate in the sparse regime; vanish for dense defects; nonadaptive zero-error essentially no gain; dilution noise (large pools mask defects) breaks the channel-capacity argument.
- **Relation to plan:** D2 (audit bound k ≥ n(1−δ) and the remark that group tests defeat it), D3 (finding a defect vs certifying every output vs estimating a rate) · overlap = low (classical tool, no organisational content) · Supplies exactly the converse/achievability pair that bounds how much a pooled check can beat the individual-check model.
- **Usable for us:** (i) D2's individual-check bound P(detect) ≤ k/n is the T-individual-tests special case; with OR-pooled checks the counting bound becomes P ≤ 2^T/n for one defect, so ⌈log2 n⌉ adaptive pooled checks suffice — an exponential improvement the plan should state precisely. (ii) Conditions under which D2's linear bound is *not* defeated by pooling: dense defects (defect rate β ≳ 0.38 adaptive, any β>0 nonadaptive), nonadaptive zero-error certification of all items (T ≥ min{~k²/2, n}), or noisy/diluting pooled checks (rate ≤ 1−h(ρ)). (iii) The "certify every output" vs "find a defect" distinction in D3 maps directly onto exact recovery vs approximate recovery (§5.1) in this literature. Key modelling caveat for us: for LLM outputs a "pooled check" (review of a batch) is plausibly subject to dilution noise — larger pools hide defects — which is the regime where the capacity bound is weakest; this is an open modelling question rather than a settled escape from D2.

## G7 — Mathematical tools (information theory, communication complexity, decentralized control)

Reader notes: all 10 PDFs were the correct papers. Text was extracted with pdftotext into `txt_G7/`. Evans–Schulman and Tatikonda–Mitter lose their math under pdftotext, so I checked their key theorem statements against rendered page images (ES pp. 2369–2372; TM p. 1056). Witsenhausen and Neuhoff–Gilbert are OCR scans. They are readable, but the OCR garbles their formulas. The Neuhoff–Gilbert PDF begins with the last page of the preceding article in the issue; this is harmless.

---

### Polyanskiy & Wu (2015/2017): Strong data-processing inequalities for channels and Bayesian networks
- **File:** Polyanskiy-Wu_2015_Strong_data_processing_inequalities_channels_Bayesian.pdf · **Venue/ID:** arXiv:1508.06025 (v4, 2016); published in *Convexity and Concentration* (IMA Vol. 161, Springer 2017)
- **Type:** mathematical tool
- **Question:** If each channel in a Bayesian network (DAG) satisfies an SDPI, what end-to-end SDPI holds from the source node X to a set of nodes V?
- **Agents & information structure:** A DAG of random variables, each node Y_v ~ P_{Y_v|Y_pa(v)}, with one source X. There are no "agents", but the model fits a report/summary network directly: nodes are summaries and edges are who reads whom. Section 3, Corollary 6 also covers repeated channel use with feedback.
- **Authority / human role:** n/a
- **Resources constrained:** Channel noise, measured by the contraction coefficients η_KL, η_TV and the F_I-curve.
- **Main results:**
  - Single channel (Sec. 2):
    - η_f ≤ η_TV (Dobrushin) for every f-divergence (Thm 1).
    - η_χ² ≤ η_f; input-independent η_χ² = η_KL (Thms 2–3).
    - **BSC(δ): η_KL = η_χ² = (1−2δ)² < η_TV = |1−2δ|** (eq. 16).
    - Mutual-information characterisation: η_KL(P_{Y|X}, P_X) = sup I(U;Y)/I(U;X) over Markov chains U→X→Y (Thm 4, input-dependent; eq. 17 input-free). This licenses I(U;Y) ≤ η·I(U;X) for every U.
  - **Thm 5 (network SDPI, distilled from Evans–Schulman), p. 9:**
    - For W > V in topological order: η_KL(P_{V,W|X}) ≤ η_W · η_KL(P_{V,pa(W)|X}) + (1−η_W) · η_KL(P_{V|X}).
    - **Percolation bound (eq. 23):** η_KL(P_{V|X}) ≤ perc(V). Here perc(V) is the probability that a directed path from X to V survives when each node v is deleted independently with probability 1−η_v, and η_v = η_KL(P_{Y_v|Y_pa(v)}).
    - If every η_v < 1, then η_KL(P_{V|X}) < 1.
  - **Cor. 7 (p. 11):** η_KL(P_{V|X}) ≤ Σ_{shortcut-free paths π: X→V} ∏_{v∈π} η_v ≤ Σ_{all paths π: X→V} ∏ η_v. The second form is the original Evans–Schulman estimate (eq. 29).
  - **Cor. 6:** for n uses of a channel with feedback, η_KL ≤ 1−(1−η)^n < nη.
  - Thm 8 / Cor. 10 give the same results for η_TV. Thm 11 is a non-linear analogue for F_I-curves; it matters when η = 1 but information still contracts non-linearly.
  - Table 1 (p. 13): for two parallel η-channels, η ≤ 2η−η² (Thm 5), against 2η (path sum).
- **Driving assumptions:** Finite alphabets (Polish spaces possible). Fixed, memoryless conditional kernels at each node, so a node cannot see X except through its parents. Bounds are worst-case over all U with U→X→V.
- **Limits / counterexamples stated by authors:** Path-sum bounds can be loose; Thm 5 is tighter. If η_v = 1 at some node (for example any noiseless or deterministic non-constant map), that node contributes no contraction. The F_I-curve is needed when η_KL = 1 (Sec. 2.2).
- **Relation to plan:** A1 (core), A3 (cross-links, redundancy, source access), E · overlap = none (tool) · This is exactly the result the plan asks for in A1's caveat: the bound that replaces the serial product on DAGs.
- **Usable for us:**
  1. **Cite Thm 5 / eq. (23) and Cor. 7 as A1's DAG bound.** For any U→X→(org network): I(U;V) ≤ perc(V)·I(U;X) ≤ [Σ_{paths X→V} ∏ η_v]·I(U;X).
  2. Worked consequence for a b-ary tree of depth k (N = b^k leaves, all η_v ≤ η, information flowing up):
     - If X is one leaf's private datum, there is one path and the bound is η^k = N^{−α}, α = −log_b η. This agrees with the plan.
     - If X is a common cause observed (noisily) by all N leaves, there are N paths of length k. The bound becomes min{1, N η^k} = min{1, (bη)^k} = N^{1−α}, and perc(root) is the survival probability of a branching process with mean bη. **There is exponential decay with depth only if bη < 1 (α > 1). For bη > 1 the percolation bound does not decay.** This parallels the noisy-circuit threshold in Evans–Schulman Thm 2 and the tree-reconstruction literature (EKPS00, cited by P–W).
     - Skip-level links or direct source access add shorter paths, and the bound is dominated by the shortest high-η paths.
  3. Eq. (16) fixes α for the BSC: α = −log_b (1−2p)² for mutual information, but −log_b|1−2p| if "retention" means decoding advantage or TV.
  4. Thm 4 justifies using the *input-dependent* η(P_{M_{i−1}}, K_i), which can be much smaller than the worst-case η.

### Raginsky (2014/2016): Strong data processing inequalities and Φ-Sobolev inequalities for discrete channels
- **File:** Raginsky_2014_Strong_data_processing_inequalities_Sobolev_inequalities.pdf · **Venue/ID:** arXiv:1411.3575 (v4, 2016); IEEE Trans. Inf. Theory 62(6), 2016
- **Type:** mathematical tool (survey plus new results)
- **Question:** Characterise and bound the optimal SDPI constants η_Φ(μ,K) for discrete channels, and relate them to Φ-Sobolev and log-Sobolev inequalities.
- **Agents & information structure:** Single channel K with input distribution μ; product channels; Markov chains; graphical models (Sec. 5.5).
- **Authority / human role:** n/a
- **Resources constrained:** Channel noise.
- **Main results:**
  - Thm 3.1: η_Φ(K) ≤ ϑ(K) (Dobrushin), with η_TV ≡ ϑ.
  - Thm 3.3: η_Φ(μ,K) ≥ S²(μ,K), the squared maximal correlation.
  - Thm 3.6: an upper bound for operator-convex Φ.
  - Thms 3.7–3.8: η(μ,K) ≤ 2E[σ²(Y)], via subgaussian concentration of the posterior likelihood ratio.
  - **Thm 3.9 (tensorization):** η_Φ(μ_1⊗…⊗μ_n, K_1⊗…⊗K_n) = max_i η_Φ(μ_i, K_i).
  - **Thm 5.2:** sup_{P_U|X} I_Φ(U;Y)/I_Φ(U;X) = η_Φ(P_X, P_{Y|X}), the mutual-information form for general Φ.
  - Thm 5.4: in graphical models, "not reconstructible" ⇔ exponential decay of correlations.
  - Thm 5.5: under spatial mixing, η(P_∂A, P_{B|∂A}) ≤ (2C²|A|²/p*_B) e^{−2c·d_G(B,∂A)}.
  - Intro: BSC(ε) with a uniform input gives η = (1−2ε)².
- **Driving assumptions:** Finite alphabets; reference input distribution fixed.
- **Limits / counterexamples stated by authors:** Finite-alphabet focus; the gap between SDPI and Φ-Sobolev constants is discussed in Sec. 4.3.
- **Relation to plan:** A1, A3 · overlap = none (tool)
- **Usable for us:**
  - Thm 3.9: independent facts sent over independent noisy channels in parallel do not contract more than the worst single channel. Parallelism neither helps nor hurts per fact.
  - Thm 3.1: Dobrushin's ϑ is an easily computed upper bound on η for any empirically estimated summariser kernel. This is useful for an empirical estimate of η for LLM handovers.
  - Thm 5.5: graph-distance decay of η, a candidate tool for E (influence decaying with organisational distance).

### Evans & Schulman (1999): Signal propagation and noisy circuits
- **File:** Evans-Schulman_1999_Signal_propagation_noisy_circuits.pdf · **Venue/ID:** IEEE Trans. Inf. Theory 45(7):2367–2373, 1999
- **Type:** formal theory / mathematical tool
- **Question:** How fast does information decay across noisy channels and noisy gates, and what depth must a reliable circuit built from noisy gates have?
- **Agents & information structure:** A DAG circuit of k-input gates. Each gate output passes through a BSC with crossover (1−ξ)/2 ("(1−ξ)/2-noisy gates"). One-shot, feed-forward.
- **Authority / human role:** n/a
- **Resources constrained:** Depth, gate fan-in k, and noise ξ.
- **Main results:**
  - **Thm 1 (p. 2370):** for binary X→Y→Z with binary channel A = [[1−a, a],[b, 1−b]], I(X;Z)/I(X;Y) ≤ sin²θ = 1−(√(b(1−a)) + √(a(1−b)))². For a symmetric channel this is ξ².
  - Cor. 1: the same ratio holds conditionally on any Q with Z ⟂ (Q,X) | Y.
  - **Lemma 2 (p. 2371):** in a circuit of (1−ξ)/2-noisy gates with binary input X, any wire set W satisfies I(W;X) ≤ Σ_{paths P from X to W} ξ^{2|P|}. Information behaves like a fluid summed over paths, even though synergy is possible: in Fig. 3, the XOR inputs are individually independent of X but jointly informative.
  - **Thm 2 (p. 2372):** let f depend on n inputs and be computed with error ≤ δ by a depth-d circuit of ≤k-input noisy gates, with Δ = 1 + δ log δ + (1−δ) log(1−δ).
    - If ξ² > 1/k, then d ≥ log(nΔ) / log(kξ²).
    - If ξ² ≤ 1/k, then n ≤ 1/Δ.
    - This gives a **noise threshold ξ² = 1/k**, above which no function of many inputs can be computed reliably at any depth.
  - Lemma 3: the path sum Σ ξ^{2|P|} ≤ k^d ξ^{2d} when ξ² > 1/k.
- **Driving assumptions:** Independent noise at every gate; binary symmetric noise; fan-in bounded by k.
- **Limits / counterexamples stated by authors:** Disjoint-path decomposition fails for circuits (Fig. 3, XOR example), so they bound the information directly rather than decomposing into disjoint paths. Their bounds are not tight against von Neumann's constructions.
- **Relation to plan:** A1 (aggregation through hierarchies), A3, E · overlap = none (tool), but conceptually close to A1 · The "hierarchy of noisy summarisers" in A1 is a noisy formula or circuit. Thm 2 is the correct template for "reliable executive decisions that depend on n leaf facts need depth ≥ log n / log(kη)", and for a threshold kη ≤ 1 beyond which reliable aggregation is impossible.
- **Usable for us:**
  - Lemma 2: the path-sum bound, the original source of P–W Cor. 7.
  - Thm 2: a direct analogue for a b-ary reporting tree with per-hop contraction η = ξ². To decide a function of n leaf facts with error ≤ δ, depth d ≥ log(nΔ)/log(bη) when bη > 1. **If bη ≤ 1, no depth suffices once n > 1/Δ.**
  - Caveat: the theorem requires noise at *every* gate. A deterministic (noiseless) summariser has η = 1.

### Braverman, Garg, Ma, Nguyen & Woodruff (2015/2016): Communication lower bounds for statistical estimation problems via a distributed data processing inequality
- **File:** Braverman-etal_2015_Communication_Lower_Bounds_Statistical_Estimation_Problems.pdf · **Venue/ID:** arXiv:1506.07216 (v3, 2016); STOC 2016
- **Type:** formal theory / mathematical tool
- **Question:** What trade-off holds between statistical error and total communication in distributed (sparse) Gaussian mean estimation and sparse linear regression, under multi-round interactive protocols?
- **Agents & information structure:**
  - m machines, each holding n samples, communicate on a public **blackboard** (Sec. 2); multi-round and interactive.
  - The estimator reads the transcript Π.
  - Detection version: V ~ B_q, and machine j receives X_j ~ μ_V.
- **Authority / human role:** n/a (a coordinator or estimator, not a principal).
- **Resources constrained:** Total communication |Π| in bits and information cost.
- **Main results:**
  - **Thm 1.1 (distributed SDPI):**
    - Assumption: (1/c)μ_0 ≤ μ_1 ≤ cμ_0, and β(μ_0,μ_1) is the single-machine SDPI constant.
    - Conclusion: h²(Π|V=0, Π|V=1) ≤ K·c·β · min_v I(X_1…X_m; Π | V=v).
    - The inequality is tight for some protocol.
  - **Cor. 1.2:** any protocol that recovers V with probability ≥ 3/4 needs max_v E[|Π| | V=v] ≥ Ω(1/β).
  - Thm 4.3 (Gaussian detection, δ ≤ σ/√n): E|Π| ≥ Ω(σ²/(nδ²)).
  - Thm 4.4: direct sum for sparse parameters.
  - **Thm 4.5:** for k-sparse d-dimensional Gaussian mean estimation, R ≥ Ω(min{σ²k/n, max{σ²dk/(nC), σ²k/(nm)}}). Reaching the minimax rate therefore needs C = Ω(dm), which scales with the *ambient* dimension and not the sparsity.
  - Cor. 4.8: for sparse linear regression, R·C ≥ Ω(σ²kd/(λ²n)), giving Ω(m·min{n,d}) bits.
  - Thm 4.6: a one-round protocol with C = αdm attains R = O(σ²d/(αmn)), so the bound is tight in the dense case.
- **Driving assumptions:** I.i.d. samples conditionally on the parameter; bounded likelihood ratio between μ_0 and μ_1; blackboard model, where all communication is counted.
- **Limits / counterexamples stated by authors:** Remark 2: tightness of (2) does not imply a protocol with cost O(1/β). The n < d regime of linear regression is open.
- **Relation to plan:** B1 (fragmented evidence), E (communication across cuts), A3 · overlap = low · This supplies the "communication must scale with the number of units × ambient dimension, even interactively" type of lower bound that B2 and E want. It does not model hierarchy, humans or deadlines.
- **Usable for us:**
  - Cor. 1.2 plus Thm 1.1: a template for showing that interaction cannot beat the single-unit SDPI constant. This is the counterweight to A2's "interaction breaks the bound": interaction breaks INDEX, but it does *not* help for detection or estimation from diffuse, weak evidence.
  - Thm 4.5 can be cited for B2 as an explicit D ≥ f(C, m, d) bound.

### Xu & Raginsky (2016/2017): Information-theoretic lower bounds on Bayes risk in decentralized estimation
- **File:** Xu-Raginsky_2016_Information_Theoretic_Lower_Bounds_Bayes_Risk.pdf · **Venue/ID:** arXiv:1607.00550; IEEE Trans. Inf. Theory 63(3), 2017
- **Type:** formal theory / mathematical tool
- **Question:** Lower bounds on Bayes risk when an estimator sees only quantised (b-bit) messages that local processors send over noisy channels (T uses), with single or multiple processors, interactive or not.
- **Agents & information structure:**
  - W → X^n (samples at a processor) → b-bit message Y → T channel uses U^T → V^T → estimator.
  - With multiple processors: conditionally independent or dependent samples.
  - Interactive case: serial one-shot messages Y_(i) = φ_i(X_(i), Y^{i−1}).
- **Authority / human role:** n/a (a central estimator; read it as the executive).
- **Resources constrained:** Bits b per processor, channel uses T, channel noise, number of processors m.
- **Main results:**
  - Thm 1: R_B ≥ sup_ρ ρ(1 − (I(W;X|U)+1)/log(1/E[L_{W|U}(U,ρ)])), using a small-ball probability L. This is a generalised Fano inequality.
  - Thm 3: a bound via differential entropy.
  - Lemma 6: η(P_{X^n}, P_{W|X^n}) ≤ η(P_Z, P_{W|Z}) for any sufficient statistic Z.
  - Lemma 7: tensorization.
  - Lemma 8: T channel uses with feedback give I(W;V^T) ≤ I(W;Y)[1−(1−η)^T].
  - **Thm 4 (single processor):** I(W;V^T) ≤ min{ I(W;X^n)·η_T, **η(P_{X^n}, P_{W|X^n})·(H(X^n) ∧ b)·η_T**, η(P_{X^n}, P_{W|X^n})·C·T }. The middle term uses the SDPI constant of the *backward* channel X→W.
  - Thm 5: a cut-set bound conditioning on any subset S of processors.
  - Thm 6 (conditionally independent processors): I(W;V^{m×T}) ≤ min{ I(W;X^{m×n})η_{mT}, η(P_{X^n},P_{W|X^n})·m·b·η_T, … }. It includes Σ_i I(W;V_(i)) (eq. 115) and quantifies the "penalty of decentralisation".
  - Cor. 10: an SDPI bound on the noisy CEO problem's sum rate.
  - **Thm 8 (serial interactive):** if dP_{X|W=w}/dP_{X|W=w'} ≥ α, then I(W;Y^m) ≤ min{I(W;X^{m×n}), (1−α^n)·m·b}.
- **Driving assumptions:** Known prior; samples conditionally i.i.d. (or a specified dependence); memoryless channels.
- **Limits / counterexamples stated by authors:** Bounds can be loose; general interactive protocols with feedback are only partially treated (Sec. V-C covers serial, one message per processor).
- **Relation to plan:** A1, A3, B, C2 (Fano-type steps) · overlap = low · This is the closest existing formalism to an "executive receiving b-bit summaries from m subordinates".
- **Usable for us:**
  - **Thm 4, middle term: I(W; summary) ≤ η(P_X, P_{W|X}) · min(H(X), b).** This is the right A1 tool when summaries are *deterministic* compressions, where the forward η equals 1. The decision-relevant information W in a b-bit summary of raw data X is at most b times the backward SDPI constant of X→W.
  - Thm 6 / eq. (115) give the parallel-subordinates bound. Thm 8 gives the interactive serial-reporting bound.
  - Thm 1 is a ready-made Bayes-risk converse for C2 and C3 with non-Hamming losses.

### Kremer, Nisan & Ron (1999): On randomized one-round communication complexity
- **File:** Kremer-etal_1999_Randomized_One_round_Communication_Complexity.pdf · **Venue/ID:** Computational Complexity 8:21–49, 1999
- **Type:** formal theory (communication complexity)
- **Question:** Characterise randomized one-round (one-way) and simultaneous communication complexity: the VC-dimension connection, inner products, and simultaneous versus one-round protocols.
- **Agents & information structure:** Alice holds x and Bob holds y. One message A→B (or B→A), after which the receiver outputs f. Private or public coins. In the simultaneous model both send to a referee who has no input.
- **Authority / human role:** n/a
- **Resources constrained:** Bits in the single message.
- **Main results:**
  - **Thm 3.2:** for any Boolean f and constant error ε ≤ 1/8, R^{A→B}(f) ≥ R^{A→B,[]}(f) = Θ(VC-dim(f_X)), where [] is the worst product distribution.
  - Lemma 3.4: a counting bound. For |U| ≤ 2^{d/15}, E dist(z,U) > d/8.
  - **Thm 3.7 (INDEX):** IND(i,y) = y_i with Alice holding i. Then R^{A→B}(IND) = Θ(log n), where the index holder speaks, and **R^{B→A}(IND) = Θ(n)**, where the data holder speaks.
  - Example 3.3: R^{A→B}(DISJ) = Ω(n).
  - Thm 3.8: GT has an O(1) versus Ω(n) gap between the product-distribution and general one-round complexities.
  - Thm 4.3: INP_{1,∞} has R^{A→B} = O(log n) but R^{B→A} = Ω(n).
  - Thm 4.4: INP_{2,2} has R^{A→B,pub} = Θ(1) and R^{A→B} = Θ(log n).
  - **Thm 5.1:** R^{||,pub}(f) = Θ(R^{A→B,pub}(f) + R^{B→A,pub}(f)).
  - Also used: Yao's minimax (Thm 2.2) and Newman's theorem (Thm 2.4).
- **Driving assumptions:** Worst-case input with bounded two-sided error; constant ε.
- **Limits / counterexamples stated by authors:** The VC characterisation is tight only for product distributions (Thm 3.8 gap).
- **Relation to plan:** A2, B1, E · overlap = none · It is the canonical citation for "one-way INDEX costs Ω(n), and reversing direction costs log n", which is A2's counterexample. **But it does not contain the sharp constant n[1−h₂(ε)]** (see Corrections).
- **Usable for us:**
  - Thm 3.7 for the direction asymmetry, which is A2's "critical counterexample". In the KNR naming, B→A (data holder speaks) costs Θ(n) and A→B (query holder speaks) costs Θ(log n).
  - Thm 5.1: simultaneous (referee) complexity is Θ(sum of the two one-way complexities). This is relevant to "two subordinates report to an executive who holds no data", the referee model of E.
  - Thm 3.2: the VC dimension of the query class lower-bounds one-way summary size for *arbitrary* query families, which generalises A2 beyond INDEX.

### Wyner & Ziv (1976): The rate-distortion function for source coding with side information at the decoder
- **File:** Wyner-Ziv_1976_rate_distortion_function_source_coding_side.pdf · **Venue/ID:** IEEE Trans. Inf. Theory IT-22(1):1–10, 1976
- **Type:** mathematical tool (formal theory)
- **Question:** The minimum rate R*(d) for lossy coding of an i.i.d. source X when only the decoder sees correlated side information Y.
- **Agents & information structure:** An encoder sees X^n; a decoder sees Y^n and the rate-R message. One-way, block coding, n → ∞.
- **Authority / human role:** n/a
- **Resources constrained:** Rate in bits per symbol, and distortion.
- **Main results:**
  - Eqs. (2)–(3): R_X(d) = min I(X;X̂), and **R_{X|Y}(d) = min_{p(x̂|x,y): E D ≤ d} I(X;X̂|Y)**, the conditional RD function with side information at both ends (attributed to Berger, Sec. 6.1.1).
  - **Thm 1:** R*(d) = min [I(X;Z) − I(Y;Z)] = min I(X;Z|Y), over auxiliaries Z with Y–X–Z (eq. 12b) and a decoder function f with E D(X, f(Y,Z)) ≤ d.
  - Remark 4: R*(d) is convex, |𝒵| ≤ |𝒳|+1, and the minimum is attained.
  - **Eq. 19: R*(d) ≥ R_{X|Y}(d)**, with equality iff (18) holds, "an extremely severe condition". Equality holds at d = 0 (Slepian–Wolf) and in the Gaussian–quadratic case (Remark 6).
  - **Sec. II (doubly symmetric binary source, crossover p_0, Hamming distortion):**
    - R_{X|Y}(d) = h(p_0) − h(d) for d ≤ p_0 (eq. 22).
    - R*(d) = g*(d), the lower convex envelope of g(d) = h(p_0 ∗ d) − h(d) together with the point (p_0, 0) (eqs. 23–25).
    - **R*(d) > R_{X|Y}(d) for 0 < d < p_0.**
- **Driving assumptions:** Finite alphabets (extended to Gaussian); i.i.d. (X_k, Y_k); block coding with asymptotically small excess distortion.
- **Limits / counterexamples stated by authors:** Berger's earlier characterisation (Thm 6.1.1 in Berger's book) was incorrect.
- **Relation to plan:** C2, C3 (directly) · overlap = none (tool) · C3's R_H(D) is R_{X|Y} with X = A* and Y = Z. When the human encoder does not see the AI's side information Z, the operational rate is the Wyner–Ziv R*, which is strictly larger for binary decisions.
- **Usable for us:**
  - Cite eqs. (3) and (19) and Thm 1. R_{X|Y}(D) remains a valid lower bound when the human lacks Z, but it is loose.
  - DSBS formulas give a closed-form worked example for C2 and C3. Model the AI's prior prediction Z as a BSC(p_0)-corrupted copy of the human's binary decision A*. With p_0 = 0.1 and D = 0.05 (my numerical evaluation of eq. 25), R_{X|Y} ≈ 0.183 bits per decision and R*_WZ ≈ 0.225 bits per decision.
  - Supplies the "does the human see what the AI already knows" distinction for C3.

### Tatikonda & Mitter (2004): Control under communication constraints
- **File:** Tatikonda-Mitter_2004_Control_Under_Communication_Constraints.pdf · **Venue/ID:** IEEE Trans. Automatic Control 49(7):1056–1068, 2004
- **Type:** formal theory
- **Question:** The minimum rate R of a noiseless digital channel from sensor to controller needed for asymptotic observability and stabilisability of a linear discrete-time plant x_{t+1} = Ax_t + Bu_t (+ bounded disturbance).
- **Agents & information structure:** An encoder sees the state or output; a noiseless channel carries R bits per step; a decoder or controller acts.
  - Information pattern 1: the encoder is co-located and knows the controls.
  - Information pattern 2: the encoder is remote and does not know the controls.
- **Authority / human role:** n/a (the controller is the decision maker).
- **Resources constrained:** Bits per time step.
- **Main results:**
  - **Prop. 3.1 (observability), Cor. 3.1 (bounded disturbances) and Prop. 3.2 (stabilisability):** a necessary condition is R ≥ Σ_{λ(A)} max{0, log|λ(A)|}. The abstract states it with strict inequality, R > Σ max{0, log|λ|}. The bound is *independent of the information pattern* and of the encoder, decoder and controller (p. 1058, "analogy with Fano's inequality").
  - Sec. V (Props 5.1–5.4, Cors 5.1–5.3): for encoder class one (co-located), any rate above the bound suffices, for both fixed-rate and average-rate schemes. For the remote encoder (Sec. VI) only upper bounds are given.
  - The counting/volume argument is on p. 1059.
- **Driving assumptions:** Linear time-invariant plant; noiseless channel; bounded initial set and bounded disturbances (worst-case, not stochastic).
- **Limits / counterexamples stated by authors:** Noisy channels and delays are deferred to the companion paper. The remote-encoder case is not tight.
- **Relation to plan:** C4 (preference dynamics), C2 (rate units), 9.1 · overlap = none · This is the canonical "data-rate theorem": the required information rate is set by the speed of the dynamics (the unstable eigenvalues), whatever the architecture.
- **Usable for us:** A template for C4.
  - Model the principal's intent or preference state as an unstable or drifting linear system. The human-to-AI rate must then exceed Σ log|λ_i|, a lower bound that grows with the number of independently drifting "modes", which is a natural proxy for activity scale.
  - Because the bound is independent of the information pattern, it is architecture-independent, which is exactly condition 2 of 9.1.
  - Caveat: the result is worst-case and bounded-error. For stochastic or mean-square versions, cite Nair & Evans (2004) or Tatikonda–Sahai–Mitter (2004); I did not verify either here.

### Neuhoff & Gilbert (1982): Causal source codes
- **File:** Neuhoff-Gilbert_1982_Causal_source_codes.pdf · **Venue/ID:** IEEE Trans. Inf. Theory IT-28(5):701–713, 1982
- **Type:** mathematical tool (formal theory)
- **Question:** The best rate–distortion performance r_c(D) of *causal* source codes, where the reproduction X̂_k depends only on present and past source symbols. Encoding delay is allowed, but the reproduction may not anticipate.
- **Agents & information structure:** A single encoder and decoder with no side information. Causality is imposed on the induced reproduction coder f_k.
- **Authority / human role:** n/a
- **Resources constrained:** Average rate (bits per reproduced symbol) and distortion.
- **Main results:**
  - Sec. III: classes of causal codes (sliding-block, block-stationary, finite-state, memoryless).
  - **Thm 3 (p. 706):** for a stationary *memoryless* source, r_c(D) equals r_m(D) for every causal class, where r_m(D) is the lower convex hull of the rate of memoryless coders (scalar quantiser plus entropy coding, rate H(f(X))). Optimal causal codes are memoryless quantisers, or time-sharing of two of them.
  - **Sec. V (p. 709):** under Hamming distortion, "for many sources r_c(D) is simply a straight line … time-sharing the two trivial coders achieving (0, H(X)) and (D_max, 0) … **This is the case for all binary sources.**"
  - In general r_c(D) ≥ R(D), with a strict gap for binary sources.
- **Driving assumptions:** Memoryless (i.i.d.) source; no side information.
- **Limits / counterexamples stated by authors:** Only memoryless sources are characterised. Convexity of r_m is conjectured in general.
- **Relation to plan:** C3 (causal extensions), C2 · overlap = none · It answers the question of what changes in C3 when decisions must be reproduced causally.
- **Usable for us:**
  - **For i.i.d. Bern(p) decisions with Hamming loss and causal execution, the minimum rate is r_c(D) = h₂(p)(1 − D/min(p,1−p)).** For fair bits that is 1−2D, against the block (non-causal) R(D) = 1−h₂(D). At D = 0.1 this is 0.80 against 0.531 bits per decision.
  - Interpretation: a human who pre-specifies a batch of future decisions at once (block coding, "policy-writing") can reach R(D). Answering decisions one at a time as they arrive (streaming, causal) costs the linear r_c(D).
  - Extending this to side information Z (the AI's knowledge) needs causal-with-side-information results. Weissman & Merhav (2005), "On causal source codes with side information", IEEE T-IT, is a plausible source; I did not verify it, and its DOI should be fetched.

### Witsenhausen (1968): A counterexample in stochastic optimum control
- **File:** Witsenhausen_1968_Counterexample_Stochastic_Optimum_Control.pdf · **Venue/ID:** SIAM J. Control 6(1):131–147, 1968
- **Type:** formal theory
- **Question:** Under linear dynamics, quadratic cost and Gaussian noise, are affine controllers optimal when the information pattern is non-classical?
- **Agents & information structure:** Two stations.
  - Stage 1 sees x_0 and applies u_1, giving x_1 = x_0 + u_1.
  - Stage 2 sees only y_1 = x_1 + v, applies u_2, giving x_2 = x_1 − u_2.
  - Stage 2 does not know what stage 1 knew. This is a non-classical pattern with no perfect memory or recall across stations.
- **Authority / human role:** n/a (two decentralised controllers).
- **Resources constrained:** Control energy k²E[u_1²] against the terminal error E[x_2²]; there is no explicit bit constraint.
- **Main results:**
  - Restatement eq. (1): J(f,g) = E{k²(x − f(x))² + (f(x) − g(f(x)+v))²}.
  - Thm 1: an optimum exists.
  - Lemmas 13–14: the affine-optimal design satisfies the stationarity conditions.
  - **Thm 2:** for f(x) = σ sgn x and g(y) = σ tanh(σy), J ≤ 2(1 − √(2/π)) ≈ 0.404 as k → 0, while the best affine cost approaches 1. **Non-linear (signalling) designs strictly beat every affine design.**
  - Lemma 15: the two-point-distribution case.
  - Thm 3: a lower bound on J*.
  - Sec. 8: non-classical patterns arise from limited controller memory and from spatially separated stations.
- **Driving assumptions:** Gaussian x_0 and v; scalar; two stages.
- **Limits / counterexamples stated by authors:** The optimum is unknown, with many stationary points (p. 144).
- **Relation to plan:** C2 (implicit channels), E, D3 · overlap = none · This is the canonical demonstration that in decentralised organisations **actions are also communication** ("signalling"). Optimal decentralised policies can be highly non-linear and hard to find.
- **Usable for us:**
  - Cite it to justify C2's insistence on counting timing, choices and other side channels: actions carry information to downstream decision makers.
  - Cite it to caution that E's coordination problems with non-classical information can be intractable. A later complexity-theoretic result, Papadimitriou–Tsitsiklis (1986), shows the discrete version is NP-hard; I did not verify that here.
  - It is not a source of information-rate bounds.

---

#### Corrections to the plan's math

Checked: 4.A1, 4.A2, 6.C2, 6.C3, 7.D2, against the sources above. I recomputed the numerics: 1−h₂(0.01) = 0.919, 1−h₂(0.05) = 0.714, 1−h₂(0.1) = 0.531, all correct.

**A1 (serial degradation)**
1. *The product bound is correct, with stated hypotheses.* I(X;M_k) ≤ I(X;M_1)∏_{i=2}^k η_i holds when:
   - X→M_1→…→M_k is a Markov chain: no node sees X, or any earlier M_j, except through its predecessor;
   - η_i = η_KL(P_{M_i|M_{i−1}}), or the smaller input-dependent η_KL(P_{M_{i−1}}, P_{M_i|M_{i−1}}).

   Both are licensed by P–W Thm 4 / eq. (17) and Raginsky Thm 5.2. The plan should say which η is meant and that it is the KL (mutual-information) coefficient.
2. *Missing caveat (substantive):* **any deterministic, non-constant summarisation map has η_KL = 1** (take U = the map's output; also η_KL ≤ η_TV = 1). SDPI contraction therefore requires *stochastic* handovers. For deterministic but compressive summaries, the correct A1 bound is the rate/backward-SDPI bound I(W;M) ≤ η(P_X, P_{W|X})·min(H(X), b), from Xu–Raginsky Thm 4. LLMs at temperature 0, or a deterministic agent pipeline, fall under this. The N^{−α} statement should be explicitly restricted to noisy-handover models.
3. *Metric mismatch in the BSC example.* For BSC(p), η_KL = (1−2p)² but η_TV = |1−2p| (P–W eq. 16). The plan's accuracy formula Pr(X̂=X) = (1+(1−2p)^k)/2 decays like η_TV^k, while mutual information decays like η_KL^k = (1−2p)^{2k}. So α differs by a factor of 2 depending on whether "retention" means bits or decoding advantage. Use α = −log_b(1−2p)² for information.
4. *DAG/tree bound (fills the plan's caveat).* Replace "parallel paths can invalidate the serial assumptions" with P–W Thm 5 / Cor. 7: I(U;V) ≤ perc(V)·I(U;X) ≤ Σ_{paths X→V} ∏_{v∈π} η_v · I(U;X). In a b-ary tree, a leaf-private datum still obeys N^{−α}. A *common* cause seen by all leaves obeys only min{1, N^{1−α}}, which decays only if bη < 1. Evans–Schulman Thm 2 gives the threshold analogue: if bη ≤ 1, no depth allows reliable computation of functions of many leaf inputs.
5. Minor: "normalized information retained … bounded by N^{−α}" needs "relative to I(X;M_1)", with the constant η^{−1} from ∏_{i=2}^k. This is already implicit in "up to a constant".

**A2 (one-way summaries)**
6. *The proof is correct.* For Fano with a randomized decoder, X_i → S → X̂_i requires decoder randomness independent of X; this holds for private or shared coins conditioned on.
7. *Misattribution risk.* The sharp bound m ≥ n[1−h₂(ε)] is **not** in Kremer–Nisan–Ron. KNR prove R^{B→A}(IND) = Θ(n) (Thm 3.7) only for constant error ε ≤ 1/8, via VC dimension (Thm 3.2, Lemma 3.4 with d/15). The constant 1−h₂(ε) is the converse of the binary rate-distortion function R(D) = 1−h₂(D) for a Bern(1/2) source under Hamming distortion (Shannon; Cover & Thomas). In the communication-complexity literature it is usually credited to the classical random-access-code bound of Ambainis–Nayak–Ta-Shma–Vazirani (1999/2002) and Nayak (1999). That attribution comes from my memory and should be checked; please fetch those DOIs.

   The plan should state it as "binary rate-distortion converse, specialised to the distributional INDEX problem (uniform X and J, average error)". It should cite KNR Thm 3.7 for the Θ(n) versus Θ(log n) direction asymmetry.
8. Precision: the bound is *distributional* (average over X and J). Worst-case randomized error ≤ ε implies the same bound via Yao (KNR Thm 2.2). For variable-length prefix-free messages the bound also holds for E|S|, since H(S) ≤ E|S|, so padding is unnecessary in that case.
9. The "critical counterexample" (query known first) is exactly KNR Thm 3.7's A→B direction, Θ(log n). The plan's version (send the index, receive the bit) is a 2-message protocol of ⌈log n⌉+1 bits. Cite KNR.

**C2 (executive capacity)**
10. *The proof is correct as a converse*, given that Z contains all decoder randomness and is independent of the human messages, and that AI-side transcript turns are deterministic given (Z, past transcript). Then H(M|Z) ≤ the number of human bits. The plan says this for Z but should also say it for AI turns: if AI messages use randomness not in Z, H(M|Z) can exceed the human bit count.
11. *Tightness and attribution.* The bound is the single-shot form of the conditional rate-distortion converse K·R_{A|Z}(ε) (Wyner–Ziv eq. 3, Berger Sec. 6.1.1; Gray 1972 for the conditional RDF). For i.i.d. (A*_i, Z_i) it is asymptotically achievable **only if the human (encoder) also knows Z**. If the human does not see what the AI knows, the minimum rate is the Wyner–Ziv R* (Thm 1), which is strictly larger for binary decisions (DSBS, Sec. II). The plan should say "tight only with encoder side information".
12. *Causality.* If decisions arrive and must be executed one at a time, Neuhoff–Gilbert Thm 3 shows the minimum rate for i.i.d. binary decisions is linear: for fair bits, K(1−2ε) > K(1−h₂(ε)). So the C2 bound is not achievable by streaming protocols and understates the requirement. This does not make it wrong, since it is a converse.
13. Modelling caution, not an error: C_H counts human *output* bits. AI-to-human messages, which reveal Z to the human and make the conditional rate-distortion achievable, consume human *reading* capacity that C2 does not count. The two must be separated, or both counted, before claiming tightness.

**C3 (conditional rate-distortion governance)**
14. The definition R_H(D) = inf_{p(â|a,z): E L ≤ D} I(A*;Â|Z) is correct as Gray's conditional RDF (Wyner–Ziv eq. 3) *only if the loss depends on (A*, Â, Z)*. The plan's L(A*, Â, X, Θ) depends on X and Θ. Two fixes are needed:
    - replace L by d̄(a, â, z) = E[L | a, â, z], valid when Â ⟂ (X,Θ) | (A*, Z); or
    - define the source as everything the human observes, S = (Θ, …), and use R = inf I(S;Â|Z). This is the indirect/remote rate-distortion formulation.
15. "Side information at both ends" is correctly labelled. The plan should name the decoder-only case explicitly as **Wyner–Ziv**, R*_WZ(D) = min_{U: U–A*–Z, Â = f(U,Z)} I(A*;U|Z) ≥ R_H(D) (Wyner–Ziv Thm 1 and eq. 19). Note that R_H remains a valid lower bound in the Wyner–Ziv case. The direction of the converse is therefore safe, but achievability claims must use R*_WZ.
16. Operational meaning needs i.i.d. or stationary ergodic decision sequences and block coding, with n → ∞. For one-shot or few decisions the converse I(A*;Â|Z) ≤ H(M|Z) still holds, but achievability carries overheads. This should be stated, because the plan uses R_H for a "static idealized model".
17. Multiple humans: H ≥ R_{H,T}(D)/(C_H T) is a valid cut-set converse even if humans hold different parts of Θ, since the distributed (CEO/Berger–Tung) sum rate is at least the centralised conditional RDF. It is not achievable in general.
18. Causal and sequential extensions:
    - Neuhoff–Gilbert Thm 3 applies directly to the i.i.d., no-side-information case. r_c(D) is the lower convex hull of entropy-coded scalar quantisers, a straight line for binary sources.
    - Tatikonda–Mitter's data-rate theorem (Props 3.1–3.2) is the right template for *evolving objectives*: rate ≥ Σ log|λ| for drifting or unstable preference dynamics, independent of architecture. This is a candidate route to C4's "R_{H,T}/T grows with activity" via the number of independently drifting modes.
    - Sequential rate-distortion (Tatikonda's thesis; Tatikonda–Sahai–Mitter 2004) and directed information (Massey 1990) are *not* in this batch and remain to be fetched.

**D2 (audit bottleneck)**
19. *Correct.* On the no-defect path an adaptive randomized protocol inspects a random set S with |S| ≤ k, so P(detect) = E[1{d ∈ S}] ≤ k/n for uniform d. With "at most one defect", detection probability must be read as conditional on a defect existing; the plan implicitly does this. The bound also holds with k = the *expected* number of checks on the no-defect path.

    Attribution: this is the standard randomized query lower bound for search/OR (unordered search). No source in this batch covers it; group testing (Aldridge et al.) is in another reader's batch.

## G8 — Coordination and communication complexity of organizational decisions (work package E, RQ3, X4)

Reader notes: venue details not printed in the PDFs (journal versions, DOIs, page ranges) are from memory and marked "verify". Text extracted with `pdftotext -layout` into `txt_G8/`. Mount–Reiter is an image scan (EconStor copy of the 1973 Northwestern discussion paper) and was OCR'd page by page with tesseract (`txt_G8/mr/`, concatenated in `txt_G8/Mount-Reiter_ocr.txt`). Kearns et al.'s Theorem 5 was garbled in the text layer and was checked against the rendered page image (p. 6). The other formulas were legible in the text layer; I checked the theorem statements quoted below against the surrounding proofs.

---

### Bernstein et al. (2000; arXiv repost 2013) — The Complexity of Decentralized Control of Markov Decision Processes
- **File:** Bernstein-etal_2013_Complexity_Decentralized_Control_Markov_Decision_Processes.pdf · **Venue/ID:** UAI 2000, pp. 32–37 (the PDF is the UAI proceedings version, reposted as arXiv:1301.3836 in 2013). The extended journal version is Bernstein, Givan, Immerman & Zilberstein, *Math. Oper. Res.* 27(4):819–840, 2002, doi:10.1287/moor.27.4.819.297 (verify). It is **not** on file; the evidence matrix §4 cites "Bernstein et al. 2002".
- **Type:** formal theory (computational complexity)
- **Question:** Is centralized *planning* of policies for distributed agents with different partial observations harder than single-agent MDP/POMDP planning?
- **Agents & information structure:** m agents. Common finite state space S, joint transitions P(s'|s,a_1..a_m), common reward R(s,a_1..a_m) (a team problem). Each agent i gets its own observation o_i, drawn jointly by O(o_1..o_m|a,s'), and its local policy maps its *own* observation history to actions. There is **no communication channel** between agents during execution, unless it is modelled as actions or observations. In a DEC-MDP the joint observation determines the state; in a DEC-POMDP it need not.
- **Authority / human role:** None. A single offline planner designs all local policies ("centralized planning for distributed agents", §1). No human node.
- **Resources constrained:** Planner computation time. Agents' information is restricted to local histories. Horizon T < |S|. Table entries take a constant number of bits.
- **Main results:**
  - **Theorem 1 (§4):** for every m ≥ 2, finite-horizon DEC-POMDP_m (is there a joint policy with expected reward ≥ K?) is **NEXP-complete**.
  - **Theorem 2:** for every m ≥ 3, DEC-MDP_m is NEXP-complete.
  - Contrast: MDP is P-complete and POMDP is PSPACE-complete (Papadimitriou & Tsitsiklis 1987). Since P ≠ NEXP, there is **provably no polynomial-time algorithm**, and probably doubly exponential time is needed in the worst case (§1, §5).
  - DEC-MDP_2 is PSPACE-hard and in NEXP. Whether it is NEXP-hard is left open (§4).
  - Infinite-horizon versions are undecidable, by reduction from POMDP (§5).
- **Driving assumptions:** Worst case over instances. Exact optimality, i.e. deciding the threshold K exactly. Finite horizon T < |S|. The hardness reduction (from TILING) uses **two agents who each see a different, privately chosen tile position**. Their policies must agree on a consistent tiling without communicating, so hardness comes from *coordinating without communication under asymmetric information*. Part of the state is hidden from both agents.
- **Limits / counterexamples stated by authors:** Worst-case results only. They do not say what approximation, special structure or communication buys. DEC-MDP_2 is open. The results "do not answer all of the questions surrounding how these problems should be attacked" (§5).
- **Relation to plan:** E (§3.2: "separate information-theoretic lower bounds from computational lower bounds"), B, RQ3 · overlap = **low** · This is a computational lower bound on *designing* decentralized policies, not a communication or human-input bound. It is the canonical citation that decentralization under private information carries an exponential jump in planning complexity. It needs no communication-cost argument and does not connect to a human node.
- **Usable for us:**
  1. Cite it as the computational counterpart of E. Even with unlimited communication bandwidth *available to the planner*, the coordination policy of agents with private histories can be NEXP-hard to optimise. With free communication during execution the problem collapses to a centralized POMDP (PSPACE), so the gap NEXP vs PSPACE is a precise measure of the "value of communication" for *computation*.
  2. It supports the plan's §3.2 distinction: unlimited AI computation removes this bottleneck in finite instances but not information bottlenecks. Do not use NEXP-hardness as an argument for human involvement.
  3. Obtain the 2002 MOR version if exact statements (with proofs for DEC-MDP) are to be cited.

---

### Kearns, Littman & Singh (2001; arXiv repost 2013) — Graphical Models for Game Theory
- **File:** Kearns-etal_2013_Graphical_Models_Game_Theory.pdf · **Venue/ID:** UAI 2001, pp. 253–260 (venue from memory; verify) (arXiv:1301.2281 is the 2013 repost; the year in the filename is the repost year)
- **Type:** formal theory (algorithms; representation)
- **Question:** Can multi-player games with local interaction structure be represented compactly, and for which interaction graphs can Nash equilibria be computed efficiently?
- **Agents & information structure:** n players, two actions each. Undirected graph G; player i's payoff depends only on its own and its neighbours' actions (a local game matrix of size 2^{k+1}, with k the maximum degree). Explicit motivating examples include *organizational structure*: "low-level employees are engaged in a game with their immediate supervisors, who in turn are engaged in a game involving their direct reports and their own managers, and so on up to the CEO" (§1).
- **Authority / human role:** None formal. The CEO appears only as the root of a tree-shaped graphical game; there is no centre with special authority or information.
- **Resources constrained:** Computation, and representation size (exponential in degree k instead of n).
- **Main results:**
  - **Theorem 1:** algorithm TreeNash (a two-pass, downstream/upstream message-passing algorithm on a tree, analogous to belief propagation) computes a Nash equilibrium of a tree game. Its tables represent all equilibria.
  - **Theorem 5 (checked on page image):** for any ε > 0 and grid resolution τ ≤ min(ε/(2^{k+2}(k log k)), 2/(k log²(k/2))), ApproximateTreeNash computes an ε-Nash equilibrium. For every exact NE, the tables contain an ε-NE within τ in L1. The running time is **polynomial in 1/ε, n and 2^k**, so polynomial in the size of the representation.
  - **Theorem 7:** ExactTreeNash computes *exact* NE (all of them, as unions of rectangles), but may take time exponential in the number of vertices.
  - Sparse non-tree graphs can be handled by merging vertices into a tree, polytree-style. Running time is then exponential in the largest merged cluster, and how to minimise the cluster size is left as future work (final section).
  - Equilibria maximising social or welfare optimum can be found approximately in the same time bounds. Exact versions are NP-hard even for two players (Gilboa–Zemel).
  - The algorithm uses only local message passing, "and thus can be implemented by the players themselves in a distributed manner" (§1).
- **Driving assumptions:** Two actions per player (extensions noted). Tree, or tree after merging. Approximate equilibria. No private information: payoffs are common knowledge to the algorithm.
- **Limits / counterexamples stated by authors:** Small degree alone "seems insufficient to avoid the intractability" of NE computation (§1). Exact computation is exponential. Cluster minimisation for general graphs is open.
- **Relation to plan:** E1/E2 (tree/treewidth structure as the tractable case), RQ3 · overlap = **low** · Upper bounds for one algorithm (computation, not communication), non-cooperative rather than team. It shows the *same* phenomenon as DPOP: message tables are exponential in the local neighbourhood/cluster size and linear in n on trees.
- **Usable for us:**
  1. A second instance (game-theoretic, i.e. with misaligned agents) of "tree-structured dependency ⇒ linear-in-n coordination by two-pass message passing; cost exponential in cluster width". It extends the descriptor beyond cooperative DCOPs to agents with their own utilities.
  2. The organizational-hierarchy motivating example is quotable for E's framing.
  3. It is not a lower bound. Use it only on the achievability side.

---

### Fioretto, Pontelli & Yeoh (2016/2018) — Distributed Constraint Optimization Problems and Applications: A Survey
- **File:** Fioretto-etal_2016_Distributed_Constraint_Optimization_Problems_Applications_Survey.pdf · **Venue/ID:** arXiv:1602.06347v4 (Jan 2018); published in *JAIR* 61:623–698 (2018), doi:10.1613/jair.5565 (verify). The PDF header "Journal of Artificial Intelligence Research 1 (1993)" is a template artifact.
- **Type:** survey
- **Question:** Classify DCOP models (classical, asymmetric, multi-objective, dynamic, probabilistic, quantified) and their algorithms by quality, runtime, memory and communication, and map them to applications.
- **Agents & information structure:** DCOP ⟨A, X, D, F, α⟩ (§4.1): agents control variables, and the global objective is a sum of local cost functions f_i over scopes. This is **exactly the plan's E1 factor model** (generalised to hyperedges). Standard assumptions (§4.2): a variable and its domain are known only to its owner and neighbours; each agent knows only the cost functions involving its variables; agents communicate only with neighbours in the constraint graph. Representations: constraint graph, DFS pseudo-tree with separators, factor graph.
- **Authority / human role:** None. "Partial centralization" (§4.3.1, OptAPO etc.) delegates a group's decisions to one agent. That improves performance "with a loss of information privacy, as the centralizing agent needs to be granted access to the local subproblem of other agents". This is the only central-node mechanism, and it is a machine mediator.
- **Resources constrained:** Runtime, memory per agent, number of messages, message size, locality of communication (Table 4).
- **Main results (survey-level; all costs are of specific algorithms):**
  - Solving a classical DCOP optimally is NP-hard (§4.1, citing Modi et al. 2005). Table 6: asymmetric, multi-objective and dynamic DCOPs are NP-hard; probabilistic and quantified DCOPs are PSPACE-hard. Dec-POMDPs are NEXP-complete (§1).
  - **DPOP** (Petcu & Faltings 2005; §4.3.4, Table 4): O(n) messages in total (n UTIL up, n VALUE down the pseudo-tree). Largest message O(d^{w*}), operations and memory per agent O(d^{w*}), where w* is the induced width of the pseudo-tree ordering (the separator size). Communication is with neighbours only. The survey defines induced width for an ordering o (§4.2.1). Note that the relevant parameter for a given DFS pseudo-tree is that pseudo-tree's separator width, which is ≥ the graph's treewidth.
  - Search algorithms (SyncBB, AFB, ADOPT, ConcFB): O(d^n) messages of size O(n), with linear memory. This gives the trade-off: **inference = few, exponentially large messages; search = exponentially many small messages** (Table 4, §4.4).
  - Incomplete algorithms: Max-Sum O(ℓnl) messages of size O(d), optimal when the induced width is 1 (acyclic). Region-optimal algorithms O(ℓn²) messages of size O(d^{w*}). MGM/DSA O(ℓnl) messages of size O(1).
  - Agents controlling several variables are compiled into a variable with product domain. Memory then grows exponentially with the number of variables per agent (§9.3).
- **Driving assumptions:** One variable per agent and binary constraints in most algorithms. Cooperative agents with a common objective. Worst-case big-O.
- **Limits / counterexamples stated by authors:** Open questions (§9.2): "any-communication" algorithms under network-load limits; a formal theory of coordination phase transitions ("simple coordination strategies give good results in extremes … at intermediate workload levels … more complex coordination strategies are necessary"). There is no formal understanding of the "inherent complexity of coordination problems". Dynamic and uncertain DCOPs are the least developed.
- **Relation to plan:** E1, E2 (treewidth/separator descriptor), X4 · overlap = **medium for the model, low for results** · DCOP *is* the plan's E1 model, and DPOP gives the canonical treewidth/separator-indexed coordination cost. But the survey contains **no lower bounds on communication valid for all protocols**: every cost is for a specific algorithm. Its own §9.2 calls the inherent complexity of coordination open, which is the slot E targets.
- **Usable for us:**
  1. Adopt the DCOP formalism and terminology (constraint graph, pseudo-tree, separator, induced width) for E1. X4 can use DPOP, Max-Sum, MGM/DSA and SyncBB as baseline protocols with known message counts and sizes (Table 4), and simulators (Table 7) exist.
  2. A clean upper bound to pair with any lower bound: total communication ≤ O(n·d^{w*}) bits·log, i.e. **linear in agent count and exponential in separator width**. A task family with fixed n but growing separator width is the natural X4 design.
  3. The inference vs search trade-off (message size vs message count) warns that "coordination cost" needs a unit: bits, messages or rounds.
  4. The privacy cost of partial centralization is the closest DCOP analogue of routing through a central (human) node.

---

### Kuhn, Moscibroda & Wattenhofer (2010/2016) — Local Computation: Lower and Upper Bounds
- **File:** Kuhn-etal_2010_Local_Computation_Lower_Upper_Bounds.pdf · **Venue/ID:** arXiv:1011.5470v2 (Mar 2016); published in *J. ACM* 63(2), Art. 17 (2016), doi:10.1145/2742012 (verify). It merges PODC 2004 ("What cannot be computed locally") and SODA 2006 ("The price of being near-sighted").
- **Type:** formal theory (distributed computing lower and upper bounds)
- **Question:** If every node must decide from its k-hop neighbourhood (k rounds of communication), how well can it approximate global optimisation problems (vertex cover, dominating set, matching, covering/packing LPs) or construct MIS and maximal matching?
- **Agents & information structure:** **LOCAL model** (§1.1). One agent per node of the network graph G. Synchronous rounds; in each round a node may send an *arbitrarily long* message to each neighbour; local computation is unbounded; nodes have unique IDs. Equivalently, the output of v is a function of its k-hop view Γ_k(v). So rounds = locality radius, and "it is the strongest possible model … any lower bound is a true consequence of locality restrictions". For LPs, the network is the bipartite primal–dual graph of the constraint matrix (§1.2). The task dependency graph and the communication graph therefore *coincide* in this model.
- **Authority / human role:** None. Fully decentralized, with no coordinator.
- **Resources constrained:** Rounds (locality radius k) only. Message size and computation are unlimited for the lower bounds.
- **Main results:**
  - **Theorem 13 (§3):** for every k > 0 there are graphs on which every k-round algorithm (including randomized ones) for minimum vertex cover has approximation ratio at least Ω(n^{(1−o(1))/(4k²)}/k) and Ω(Δ^{1/(k+1)}/k).
  - **Theorem 14:** for a constant or polylogarithmic approximation of MVC, every algorithm needs Ω(√(log n / log log n)) and Ω(log Δ / log log Δ) rounds. This holds even in LOCAL, with IDs 1..n, and even if all nodes know the exact topology. Via locality-preserving reductions the same bounds hold for minimum dominating set (Thm 15, Cor. 16), maximum matching (Thm 20), and fractional covering/packing LPs.
  - **Theorems 22–23:** maximal matching and MIS need expected time Ω(√(log n / log log n)) and Ω(log Δ / log log Δ). This strengthens Linial's Ω(log* n). Interpretation: MIS is "polylog-local", neither local nor global.
  - **Theorem 25:** connected dominating set needs n^{c/k} approximation in k rounds, so Ω(log n / log log n) rounds for polylog approximation.
  - **Upper bounds:** Theorem 28 gives a deterministic O(Δ^{1/k}) approximation for MVC and fractional matching in k rounds, so O(log Δ) rounds for constant and O(log Δ / log log Δ) for polylog approximation, with O(log n)-bit messages. This nearly matches Thm 13 in Δ. Theorem 31 (§5.2) gives an n^{c/k}-approximation for general covering/packing LPs in k rounds, and (1+ε) in O(log n / ε) rounds. Distributed rounding gives a (1+ε) ln Δ approximation for MDS in O(log n/ε) rounds.
  - Proof technique: indistinguishability. In high-girth graphs (girth ≥ 2k+1) nodes see identical tree-like k-views but must make different decisions.
- **Driving assumptions:** Worst case over graphs. Synchronous and failure-free. The hard instances are high-girth, high-degree graphs that are *locally tree-like*. Hardness therefore comes from the inability to break symmetry and to aggregate global degree information within radius k, **not from treewidth**.
- **Limits / counterexamples stated by authors:** The lower bounds are about locality only. They abstract away message size, congestion and asynchrony (§1.1). The MVC bound in n is not tight; later work (Bar-Yehuda et al., cited) tightens Δ for constant approximation. Restricted topologies (unit-disk, bounded-growth, planar) behave differently (§2).
- **Relation to plan:** E2 ("locality radius" as a descriptor), E3, B (rounds/deadline), X4 · overlap = **low–medium** · These are genuine **protocol-independent lower bounds**: every algorithm needs this many rounds, for unbounded messages and computation. But the resource is *rounds/latency*, not bits, and the problems are on the communication graph itself. No human or central node appears; the setting excludes a coordinator, which would solve everything in 2 rounds on a star.
- **Usable for us:**
  1. A third, distinct coordination-cost axis for E: **latency/locality**. It is the right tool for deadline-constrained coordination (plan B: rounds vs deadline T). A task family where every agent must decide within T rounds of neighbour-only communication inherits Ω(log Δ / log log Δ)-type bounds on approximation quality.
  2. It warns that sparse, locally tree-like dependency graphs can still be *non-local*: locally tree-like does not mean easy under locality constraints. Treewidth is not the governing parameter for rounds; degree Δ, n and girth/indistinguishability are.
  3. It does **not** transfer to settings with a central aggregator or all-to-all channels. Any use for organizations must justify why communication is restricted to the dependency graph (e.g. agents only know and talk to their dependency neighbours).

---

### Vempala, Wang & Woodruff (2019/2020) — The Communication Complexity of Optimization
- **File:** Vempala-etal_2019_Communication_Complexity_Optimization.pdf · **Venue/ID:** arXiv:1906.05832v2 (Oct 2019); published in *SODA 2020*, pp. 1733–1752, doi:10.1137/1.9781611975994.106. The venue is from memory; verify it.
- **Type:** formal theory (communication complexity; upper and lower bounds)
- **Question:** What is the total number of bits that must be communicated to solve a linear system, ℓp regression, LP, SDP or convex program whose constraints are split across s servers?
- **Agents & information structure:** s servers P_1..P_s; server i privately holds n_i constraints with L-bit coefficients in dimension d. **Coordinator model**: all communication passes through a coordinator, who must output the solution x. This is equivalent to point-to-point up to a factor 2 and log s. **Blackboard model**: shared broadcast. Computation is unbounded; protocols may be randomized (success ≥ 0.99) or deterministic.
- **Authority / human role:** The coordinator is a central node that must *output* the decision. It is a machine, but structurally it is exactly the "central/human node" slot: every lower bound in the coordinator model is a lower bound on bits flowing **into and out of one central node**.
- **Resources constrained:** Total communication in bits (not rounds).
- **Main results:**
  - **Theorem 1.6 / 3.6 / 3.8 (linear systems):** in the coordinator model, randomized complexity Θ̃(d²L + sd) and deterministic Θ̃(sd²L). In the blackboard model, Θ̃(d²L + s). Lower bounds hold for *any* protocol, already for feasibility testing (deterministic, Thm 3.6, by reduction from s-party Equality, Thm 3.5: Ω(sn)). The randomized Ω(d²L) holds even for s = 2 (Thm 3.7, counting 2^{Ω(d²L)} instances with distinct solutions). Ω̃(sd) comes from the OR of s−1 set-disjointness instances.
  - **Theorem 1.13 / 3.1:** a random d×d integer matrix with entries in {−2^L..2^L} is invertible with probability 1 − 2^{−Θ(dL)}.
  - **Theorem 1.7 (LP, constant d):** Θ̃(sL) in the coordinator model; Ω̃(s + L) in the blackboard model, with the lower bound already for feasibility. **Theorem 1.8:** linear-system feasibility in constant d is O(s log L). This separates LP from linear systems.
  - **Theorem 1.9 (LP, general d):** O(sd³L) upper bound (distributed cutting-plane method), Ω̃(d²L + sd) lower bound. **Thm 1.10:** under smoothed analysis, O(sd²L + d⁴L).
  - **Theorem 1.12:** convex programs min{cᵀx : x ∈ ∩K_i} to additive ε cost O(sd² log(Rd/ε) log d).
  - ℓp regression (Tables 1–4): sampling and sketching are provably suboptimal. Blackboard is strictly cheaper than coordinator.
- **Driving assumptions:** Exact or (1+ε) optimal output. L-bit integer inputs. Constraints are partitioned arbitrarily (worst case) across servers. The lower bounds are worst case over inputs and the partition. The upper bounds' costs grow with **dimension d of the shared decision vector**, and only linearly with s.
- **Limits / counterexamples stated by authors:** Gaps remain for general-d LP (d²L vs d³L) and for ℓp with p > 2. The blackboard constant-d LP upper bound needs random constraint placement, and removing this is open (§1.1.3). Prior work [Tsitsiklis–Luo 1987] gives lower bounds only for restricted protocol classes.
- **Relation to plan:** E2 ("communication complexity of the global decision function under the specified partition"; "communication across cuts"), E3, C2 (bits into a central node), X4 · overlap = **medium** · This is the most direct instance of the plan's E2 cut argument with proven, protocol-independent bit lower bounds for distributed optimization. The governing parameter is the **dimension of the coupling (shared) variables d and their precision L**, plus a term linear in the number of parties s. Graph structure does not appear: every constraint may involve all d variables. It does not pre-empt E's structural classification.
- **Usable for us:**
  1. **The cleanest import for E's lower-bound side.** Ω(d²L) bits for any protocol when the decision is a d-dimensional vector determined by dispersed constraints. The proof is a counting/fooling-set argument: 2^{Ω(d²L)} inputs with distinct outputs. This is the same structure as plan C2 (H(A*|Z) bits must reach the decoder). So E and C share one converse: **bits into a node ≥ log(number of distinguishable decisions that node must output)**.
  2. The coordinator model is exactly the topology in which a central (human) node must output the decision. Ω̃(sd) says the coordinator's inbound traffic grows linearly in the number of parties for generic instances. **This connects coordination cost to a central node**, but only when that node must itself output the full solution. If the human only approves (outputs one bit), the bound collapses. That is exactly the plan's "explicit mechanism" requirement.
  3. Blackboard vs coordinator gaps (s·d²L vs s + d²L) quantify how much a shared memory or broadcast channel (e.g. a shared document store) saves over hub routing. This is a testable X4 manipulation.
  4. Combine with the separator view: for a task graph with separator S of size w between two halves, a Vempala-style two-party bound across that cut gives Ω(information about the w shared variables). That is the right form of a *lower* bound matching DPOP's d^{w} *upper* bound only for worst-case factors (see synthesis).

---
### Mount & Reiter (1973/1974) — The Informational Size of Message Spaces
- **File:** Mount-Reiter_1974_informational_size_message_spaces.pdf · **Venue/ID:** the PDF is **Northwestern CMS-EMS Discussion Paper No. 3, revised September 1973** (EconStor hdl 10419/220363; 66 scanned pages, OCR'd). The manifest gives the published version, *J. Econ. Theory* 8(2):161–192 (1974), doi:10.1016/0022-0531(74)90012-X. Theorem numbers below are those of the discussion paper and may differ in JET.
- **Type:** formal theory (mechanism design / informational efficiency; topological)
- **Question:** What is the minimal "informational size" of the message space of any decentralized resource-allocation process that achieves Pareto-optimal coordination on a class of environments? Is the competitive (price) mechanism informationally minimal?
- **Agents & information structure:** n agents. Each privately knows its own environment component e^i (preferences, endowment), so the environment space is the product E = E^1 × … × E^n. A process is a message correspondence μ: E ⇉ M (equilibrium messages) plus an outcome function g: M → Z. It *realizes* f if g(μ(e)) = f(e). **Privacy preservation** (Def. 2–3, Hurwicz): μ is a *coordinate correspondence*, μ(e) = ∩_i μ^i(e^i), so each agent can check a candidate message using only its own information. This is a one-shot *equilibrium-verification* model (the message is a certificate each agent checks privately). The iterative dynamics that would find it are abstracted away.
- **Authority / human role:** No principal in the model. The motivation explicitly contrasts the Hayekian **central planning board**, which receives all data and computes the plan ("the task of communicating all the necessary information was regarded by Hayek to be sufficient by itself to render central planning infeasible", §I), with price mechanisms. A footnote (p. 2) gives a concrete *human-capacity* mechanism: the Renegotiation Board must evaluate firms' technical details, and "if the budget of the Board is not large enough to provide for a staff adequate to the assigned task, then a feasible task will likely be substituted … informational burdens of administration could make the policy as administered random with respect to the factors provided in the Act". This is informal.
- **Resources constrained:** "Size" of the message space, i.e. how much information equilibrium messages must carry. Def. 9: Y has as much information as X iff there is a locally sectioned (continuous) map from Y onto X. The definition rules out Peano-curve encodings of many reals into one, and reduces to dimension for Euclidean spaces and to cardinality for discrete ones (Lemma 37).
- **Main results:**
  - **Lemma 10:** without privacy, the minimal message space for f is (informationally) f's own range. **Lemma 13** extends this to classes of functions. With privacy, the minimal space is generally larger (Example after Lemma 13).
  - **Theorem 31 (§III):** for pure-exchange economies (Cobb–Douglas class E), any privacy-preserving, locally sliced, **upper semi-continuous** process realizing the Pareto/competitive allocation has a message space with as much information as S × Y, the competitive message space (prices × net trades). Its Euclidean dimension is **n(ℓ−1)** for n agents and ℓ goods (OCR p. ~41: "Y has dimension (n−1)(ℓ−1)", S has dimension ℓ−1).
  - **Corollary 32:** if the message space is separable metric, its dimension is ≥ n(ℓ−1). **Corollary 34:** the same holds for any environment class containing the Cobb–Douglas class.
  - **Theorem 35 / Corollary 36:** without upper semi-continuity, a Hausdorff message space is still *locally* at least as informative as S × Y, and Euclidean spaces have dimension ≥ n(ℓ−1). The example after Corollary 34 shows the global statement fails without u.s.c.
  - **Theorems 38–40 (§IV, finite case):** for finite environment sets a minimal privacy-preserving message space exists, is discrete, and has minimum cardinality. It can be constructed via Boolean algebras. This is the finite precursor of what is now nondeterministic communication complexity / rectangle covers (my interpretation, not the authors').
- **Driving assumptions:** Exact Pareto optimality. Smooth convex classical exchange economies without externalities (externalities increase the required dimension; Hurwicz examples, §I.2). Continuity/regularity conditions (local slices, u.s.c.) to block information smuggling in reals. Only equilibrium (verification) messages are measured, not the number of rounds needed to reach equilibrium. Incentives are ignored.
- **Limits / counterexamples stated by authors:** For general privacy-preserving processes "we find only rather obvious bounds" (§I). Results are "only partial" points on the performance–informational-size frontier. The u.s.c. condition is needed for the global result.
- **Relation to plan:** E2 ("communication complexity of the global decision function under the specified partition"; "availability of compact sufficient statistics"), E3, C (central-planner information), 9.1 · overlap = **low–medium** · It is the founding lower bound of the form "every decentralized mechanism achieving the coordination goal must carry at least this much information", valid for **all** privacy-preserving processes, not one algorithm. The governing quantity is linear in agents × goods: a compact sufficient statistic (prices) exists, and its size cannot be beaten. No task graph, no rounds, no bits.
- **Usable for us:**
  1. The canonical economics citation for E's lower-bound philosophy, and the origin of the "compact sufficient statistic" side of E2. Prices are the dense-interaction-but-low-communication example the plan mentions ("a global sum can sometimes summarize even dense interactions").
  2. Its message-space dimension n(ℓ−1) is a lower bound that *grows linearly with the number of agents* when every agent's information matters. This is the same structure as Vempala et al.'s Ω̃(sd), so it can be cited together with it.
  3. The Renegotiation Board footnote is a ready-made qualitative instance of the plan's §9.1 mechanism: a capacity-limited human authority, required to process decision-relevant information, silently substitutes a feasible policy. That is a "graceful loss of control", consistent with Lesson 1 of the evidence matrix.
  4. Follow-on literature worth fetching if E needs a modern statement: Segal (2007, JET) "The communication requirements of social choice rules and supporting budget sets"; Nisan & Segal (2006, JET) on combinatorial auctions (exponential communication lower bound for efficient allocation with complements); Hurwicz & Reiter (2006) *Designing Economic Mechanisms*.

---

#### Group synthesis

**Three coordination costs, each with its own parameter:**
1. **Bits across a cut.** Vempala et al. prove Ω̃(d²L + sd) for linear systems and LP, for any protocol; the parameter is the dimension and precision of the *shared* variables, plus a term linear in the number of parties. Mount–Reiter bound the message-space dimension of every privacy-preserving mechanism by n(ℓ−1).
2. **Rounds/latency.** Kuhn et al. prove Ω(√(log n/log log n)) and Ω(log Δ/log log Δ) rounds for every algorithm, but only when communication is confined to the dependency graph. The parameters are n and Δ, not treewidth.
3. **Message size and computation.** Treewidth/induced width w* appears **only in upper bounds**: DPOP sends O(n) messages, the largest of size O(d^{w*}) (Fioretto Table 4), and Kearns et al.'s cost is exponential in the merged-cluster size. None of the six papers proves a treewidth *lower* bound. NP/NEXP-hardness (Fioretto Table 6, Bernstein Thms 1–2) is computational only.

**Recommended descriptor for E:** the *two-party communication complexity of the interface problem across a vertex separator*. (My derivation, not in these papers.) With unrestricted factor tables, min_s [f_A(s)+f_B(s)] over a separator of size w embeds set-disjointness on d^w elements. That gives Ω(d^w) bits for any protocol, matching DPOP up to precision. With linear, convex or additive factors the same cut costs only poly(w)·L (Vempala; Mount–Reiter prices). So the descriptor is "separator width × richness of the factor class". X4 can fix n and vary both.

**Human connection.** Only Vempala's coordinator model and Mount–Reiter's planning and Renegotiation Boards tie cost to a central node, and only when it must *output or verify* the full decision. If the human merely approves, the bound collapses, so E's human relevance reduces to C2: bits into the human ≥ log(number of distinguishable decisions the human must fix).

## G9 — Tools for C4: drifting preferences, data-rate limits, rational inattention, preference elicitation

### Tanaka et al. (2014/2017) — Semidefinite Programming Approach to Gaussian Sequential Rate-Distortion Trade-offs
- **File:** Tanaka-etal_2014_Semidefinite_Programming_Approach_Gaussian_Sequential_Rate.pdf · **Venue/ID:** arXiv:1411.7632v3 (Aug 2016). Published as IEEE TAC 62(4), 2017. The file is the v3 preprint.
- **Type:** mathematical tool
- **Question:** What is the minimal rate (directed information) at which a causal, zero-delay encoder must describe a vector Gauss–Markov process so that a decoder can track it in real time within mean-square distortion D, and how can the optimal sensor/estimator be computed?
- **Agents & information structure:** One encoder sees the state x_t; one decoder outputs z_t from past messages only (zero delay). Both have infinite memory. The source x_{t+1} = A_t x_t + w_t, w_t ~ N(0, W_t), has no feedback from z (Remark 1).
- **Authority / human role:** None. Read the encoder as the human who knows the drifting preference and the decoder as the AI.
- **Resources constrained:** Bits per time step (directed information I(x^T → z^T) = Σ_t I(x^t; z_t | z^{t-1})). Per-step distortion E‖x_t − z_t‖²_Θ ≤ D_t.
- **Main results:**
  - *Prop. 1 (sensor–estimator separation):* some optimum of (P-SRD) is a linear-Gaussian memoryless sensor y_t = C_t x_t + v_t followed by a Kalman filter. f*_SRD = f*_LGS.
  - *Thm 1:* the finite-horizon problem is a max-det/SDP in (P_{t|t}, Π_t), eq. (25). *Prop. 2:* soft-constrained (Lagrangian) and hard-constrained versions are equivalent.
  - *§V eq. (27):* stationary SRD function R_SRD(D) = min −½ log det Π + ½ log det W subject to P ⪯ APAᵀ+W, Tr(ΘP) ≤ D, and an LMI.
  - *Scalar case, eq. (28)–(29):* R_SRD(D) = max{0, ½ log(a² + w/D)}. The printed "min" is a typo; the derivation two lines later gives the max form. The rate is 0 iff D ≥ w/(1−a²), the stationary variance, which requires |a| < 1.
  - *§IV-D (T = 1):* reverse water-filling p_i = min(1/α, σ_i²). The optimal sensor dimension is #{i : σ_i² > 1/α}, so rank falls as the price of information rises. Fig. 4 shows the same tendency numerically for stationary problems; the authors do not prove it.
  - *§VI-A, eq. (30):* the SRD function lower-bounds the expected length of any zero-delay uniquely decodable binary code, R_SRD(D) ≤ R^op_SRD(D). By ref. [16] (entropy-coded dithered quantisation), R^op exceeds R_SRD by at most a constant (space-filling plus entropy-coding loss).
- **Driving assumptions:** Linear-Gaussian dynamics with known (A, W). Full state observed by the encoder; the partially observed case is deferred to ref. [50], fn. 9. Mean-square distortion. (A, Θ) detectable in the stationary case. W ≻ 0.
- **Limits / counterexamples stated by authors:** The SRD function is in general not the operational zero-delay region, only a bound within a constant of it. Rank monotonicity is unproved. Partial observability needs a different formulation.
- **Relation to plan:** C3, C4, 9.1 · overlap = **none** (a tool) · This is the exact causal/sequential version of the plan's R_H(D) for continuous drifting targets. The plan's C3 asks for "causal and sequential extensions"; this paper supplies the Gaussian one and a solver.
- **Usable for us:**
  1. **Per-mode human rate for a drifting preference θ_{i,t+1} = a_i θ_{i,t} + w_{i,t}:** r_i(d_i) = max{0, ½ log₂(a_i² + w_i/d_i)} bits per step.
     - Random walk (a = 1): r = ½ log₂(1 + w/d) > 0 for every finite d. Non-mean-reverting preferences can never be tracked for free.
     - Stable mode: r = 0 once the tolerance d reaches the stationary variance w/(1−a²).
     - Unstable mode (|a| > 1): r → log₂|a| as d → ∞. This recovers the Tatikonda–Mitter data-rate term.
  2. **Additivity over independent modes (our derivation; not stated in the paper for the stationary multi-dimensional case).**
     - For independent components X_i and a causal reproduction Z: I(X^T; Z^T) ≥ Σ_i I(X_i^T; Z^T). This is superadditivity of mutual information over independent sources.
     - Each induced kernel from X_i to Z is still causal, because X_i is Markov and independent of the other components. So each term is ≥ T·r_i(d_i), with d_i = per-mode MSE.
     - Result: R_SRD(D) ≥ min_{Σd_i ≤ D} Σ_i max{0, ½ log(a_i² + w_i/d_i)}. This is tight for diagonal (A, W) by the separation principle plus Hadamard's inequality.
     - For n identical modes at per-mode tolerance d, this is **n·½ log₂(a² + w/d) bits per step**, linear in n.
  3. Eq. (30) makes the bound operational: any zero-delay prefix-coded human message stream must spend at least this many expected bits.
  4. The soft-constrained form (15)/(26) is the dynamic rational-inattention problem (see Maćkowiak et al. below). Tanaka's SDP therefore computes the RI-optimal "human attention" policy over many modes.

### Besbes, Gur & Zeevi (2014/2019) — Optimal Exploration-Exploitation in a Multi-Armed Bandit Problem with Non-Stationary Rewards
- **File:** Besbes-etal_2014_Optimal_Exploration_Exploitation_Multi_Armed_Bandit.pdf · **Venue/ID:** arXiv:1405.3316v2 (2019). Stochastic Systems 2019. An extended abstract appeared at NeurIPS 2014. The file is the 2019 journal version.
- **Type:** formal theory
- **Question:** What is the minimax regret, relative to a *dynamic* oracle, of a K-armed stochastic bandit whose mean rewards may drift subject to a total-variation budget V_T?
- **Agents & information structure:** A single learner gets bandit feedback (the reward of the pulled arm only) and has no other side information. Nature picks μ ∈ L(V_T) obliviously.
- **Authority / human role:** None. Mapping: the reward is a human evaluation, so each pull with feedback is one unit of human effort.
- **Resources constrained:** Samples (one noisy reward per step). Variation V(μ;T) = Σ_t max_k |μ_t^k − μ_{t+1}^k| ≤ V_T.
- **Main results:**
  - *Thm 1 (lower bound):* for Bernoulli rewards and V_T ∈ [1/K, T/K], every policy has worst-case regret ≥ C·K^{1/3} V_T^{1/3} T^{2/3}.
  - *Thm 2:* Rexp3 (Exp3 restarted every Δ = ⌈(K log K)^{1/3}(T/V_T)^{2/3}⌉ steps) achieves ≤ C̄ (K log K)^{1/3} V_T^{1/3} T^{2/3}. So R* ≍ V_T^{1/3} T^{2/3}.
  - *Thm 3:* Exp3.S without restarts is within a log T factor.
  - V_T ∝ T gives linear regret. V_T = T^β gives regret T^{(2+β)/3}.
  - Proof idea: the hard instances have a fresh, independent "good arm" in each batch, which prevents information from accumulating across batches.
- **Driving assumptions:** Oblivious adversary. Bounded rewards. Bandit (not full) feedback. Known V_T for tuning (§3.3 discusses adaptivity).
- **Limits / counterexamples stated by authors:** A log K gap between bounds (removable with INF). The hard set needs many changes, so with a finite number of changes √T regret is possible (Auer et al.). Linear variation means no long-run-average optimality.
- **Relation to plan:** C4, C3, H0 · overlap = **none–low** · This is a learning-theoretic, not information-rate, analogue of "tracking a drifting principal". It has no human-capacity accounting.
- **Usable for us:**
  1. **If preferences drift at a constant rate (V_T = vT), even one noisy feedback per step per mode leaves average regret bounded away from zero, ≈ (Kv)^{1/3} per step.**
     - This is the learning-theoretic twin of the SRD statement that a random walk needs positive rate.
     - It also shows that feedback of bounded informativeness per step caps the achievable distortion.
  2. **Feedback-rate heuristic (our derivation from the Thm 1 construction; label-efficient feedback is not in the paper).**
     - Suppose only a fraction ρ of steps carries a human label. A batch of length Δ has ρΔ labels, and identifying the good arm needs ~K/ε² labels.
     - The variation constraint is εT/Δ ≤ V_T. Together these give regret ≈ T^{2/3}(K V_T/ρ)^{1/3}.
     - Average loss ≤ ε therefore needs ρ ≳ K v/ε³ labels per step per mode.
     - **With n independently drifting modes and no shared structure, the human label rate is ≳ n K v/ε³, linear in n.**
  3. The "fresh good arm per batch" construction is a ready-made hard instance for a C4 lower bound. It is equivalent to a discrete Markov switching preference with switch rate 1/Δ.

### Besbes, Gur & Zeevi (2013/2015) — Non-stationary Stochastic Optimization
- **File:** Besbes-etal_2013_Non_stationary_Stochastic_Optimization.pdf · **Venue/ID:** arXiv:1307.5449v2 (Dec 2014). Operations Research 63(5), 2015.
- **Type:** formal theory
- **Question:** What is the minimax regret, relative to the dynamic oracle, of sequential convex stochastic optimisation with drifting cost functions, V_T = Σ_t sup_x |f_t(x) − f_{t+1}(x)|?
- **Agents & information structure:** A single learner. Feedback is either a noisy cost value (φ⁽⁰⁾) or a noisy gradient (φ⁽¹⁾) at the chosen point.
- **Authority / human role:** None. The feedback oracle can be read as human evaluative feedback.
- **Resources constrained:** One noisy feedback per period. Variation budget V_T.
- **Main results:**
  - *Prop. 1:* V_T ≥ C₁T implies regret ≥ C₂T for every admissible policy.
  - *Thm 1:* if V_T = o(T), restarting any sublinear-regret OCO algorithm with batch Δ_T = o(T/V_T), Δ_T → ∞, gives o(T) regret. *Prop. 2* is the key decomposition (adversarial regret per batch + drift cost ≈ Δ_T V_T).
  - *Thm 2* (lower bound, noisy gradients, Assumption 1) and *Thm 3* (restarted OGD, upper bound): regret ≍ V_T^{1/3} T^{2/3} for convex costs.
  - *Thm 4:* for strongly convex costs with noisy gradients the rate is √(V_T T) (upper bound has a log factor).
  - *Thm 5:* for strongly convex costs with noisy cost values the rate is V_T^{1/3} T^{2/3}.
  - The "price of non-stationarity" is the gap from the stationary rates √T or log T.
- **Driving assumptions:** Convex/strongly convex costs. Oblivious nature. Gaussian-like feedback noise with KL bounded by squared gradient distance (Assumption 1). Known V_T.
- **Limits / counterexamples stated by authors:** Rate optimality in the adversarial OCO setting itself is open. Results need V_T known for tuning (adaptive variants are discussed).
- **Relation to plan:** C4, C3 · overlap = **none–low** · This is the continuous-action analogue of the bandit paper. Its lower-bound proof is a two-hypothesis KL/Fano argument per batch, which is information-theoretic in spirit.
- **Usable for us:**
  1. Prop. 1 is the cleanest "persistent drift implies persistent loss under bounded feedback" statement. Under a fixed per-step feedback budget, drift linear in T gives linear regret. This supports C4's claim that a positive human flow is needed per drifting mode.
  2. The √(V_T T) rate for strongly convex losses, which correspond to quadratic preference distortion, matches the Gaussian SRD picture. Feedback quality and drift trade off continuously.
  3. Prop. 2's decomposition (stationary learning cost + drift cost per batch) is a template for a C4 achievability scheme. In each window the human supplies just enough feedback to re-learn the mode.

### Matějka & McKay (2011 WP / 2015 AER) — Rational Inattention to Discrete Choices: A New Foundation for the Multinomial Logit Model
- **File:** Matejka-McKay_2015_Rational_Inattention_Discrete_Choices_New_Foundation.pdf · **Venue/ID:** **The file is CERGE-EI Working Paper 442, June 2011**, not the AER 105(1) 2015 version. Theorem numbering may differ from the published paper.
- **Type:** formal theory
- **Question:** What choice behaviour results when a decision maker can acquire any information about option values at a cost proportional to Shannon mutual information?
- **Agents & information structure:** A single DM with a prior g(q) over the vector of option values. The DM chooses a joint distribution of choice and values (any Blackwell experiment). The cost is λ·I(q; choice).
- **Authority / human role:** The DM is the human. λ is the human's marginal cost of a bit (utils per bit).
- **Resources constrained:** Mutual information between state and action, priced linearly (equivalently capped by a capacity κ with λ as shadow price).
- **Main results:**
  - *Thm 1:* P_i(q) = P_i⁰ e^{q_i/λ} / Σ_j P_j⁰ e^{q_j/λ}. This is a logit with endogenous prior-selection weights P_i⁰ that depend only on g and λ. λ → 0 gives perfect choice.
  - *Thm 2:* the solution is unique under exchangeability (Assumption 1), N = 2 (Assumption 2), or independent variation (Assumption 3).
  - *Thm 3:* exchangeable priors give the standard multinomial logit.
  - *Prop. 4 / Cor. 5:* duplicate options are treated as one, which breaks IIA (the red-bus/blue-bus fix). Options that are dominated a priori get P_i⁰ = 0.
- **Driving assumptions:** Fully flexible information acquisition. Shannon cost. A single static decision. Known prior.
- **Limits / counterexamples stated by authors:** Non-uniqueness with perfectly co-moving options. The static model does not cover dynamics.
- **Relation to plan:** C1–C4, 9.1 · overlap = **low** · Static RI is the Lagrangian form of the plan's rate-distortion programme: min E[loss] + λ I(state; action). It concerns the decision maker's own information acquisition, not human-to-AI transmission.
- **Usable for us:**
  1. **The information the optimal agent acquires never exceeds I(state; action) ≤ H(action) ≤ log N.**
     - Decision-relevant information, not state information, is what costs.
     - For C4, the rate must be computed for the decision process A*_t = g(θ_t), not for the preference state θ_t. Drift that does not move the optimal action is free.
  2. Duplicate or co-moving options are collapsed (Prop. 4). This is the discrete analogue of "correlated modes are paid for once".
  3. If the principal is herself rationally inattentive, her choices are stochastic (logit). A* then contains her own noise, so C4's target should be her utility-optimal action, not her realised choice.

### Maćkowiak, Matějka & Wiederholt (2021/2023) — Rational Inattention: A Review
- **File:** Mackowiak-etal_2023_Rational_Inattention_Review.pdf · **Venue/ID:** **The file is ECB Working Paper 2570, June 2021**. The published version is J. Economic Literature 61(1), 2023. Section numbers follow the WP.
- **Type:** survey
- **Question:** What are the mechanisms and implications of rational inattention across economics, and how should it be modelled?
- **Agents & information structure:** Static (§2.1–2.3), dynamic (§2.5) and multi-dimensional (§2.6) single-agent RI, plus strategic and market extensions. The agent chooses f(y|x) at cost C(f), with C = λ I(y; x) as the benchmark.
- **Authority / human role:** The human as an attention-limited processor.
- **Resources constrained:** Attention, priced either as a linear cost λI or as a capacity I ≤ κ. These are dual in the static case (§2.4.2).
- **Main results (only those bearing on C4):**
  - *Eq. (4)–(5):* generalised logit with endogenous biases α(i) = λ log P(i).
  - *(F6):* more attention goes to more volatile variables. *(F7):* agents contemplate few actions (discretisation).
  - *§2.5, dynamic AR(1) tracking with quadratic loss:* the cost is λ lim (1/T) I(x^T; s^T) (Sims 2003 §4), or a discounted conditional form.
    - Under stationarity both costs coincide (Maćkowiak et al. 2018).
    - The optimal signal is s_t = x_t + ε_t with Kalman updating (Maćkowiak & Wiederholt 2009).
    - For AR(p) the optimal signal is one-dimensional on the state vector.
    - Actions are dampened and delayed, and errors are persistent.
  - *§2.6, multi-dimensional:*
    - If the target depends on a₁x₁ + a₂x₂ only, the optimal signal is on that scalar. Only the payoff-relevant projection is acquired.
    - With separate signal channels per component, attention weights are ξ_i = max(0, 1 − λ/(2r a_i² σ_i²)). This is reverse water-filling: low-stakes or low-volatility components get zero attention.
  - *§2.4.1:* entropy cost is justified by optimal-coding arguments when information is available in flexible form (assumption A1). Perceptual experiments (Shaw–Shaw; Caplin–Dean; Dean–Neligh) violate it, and posterior-separable or sequential-sampling costs (Hébert–Woodford, Morris–Strack) are the alternatives.
- **Driving assumptions:** Flexible signals (A1), optimal information choice (A2), Shannon cost (A3, described as "not crucial"). Gaussian/quadratic for tractability.
- **Limits / counterexamples stated by authors:** RI is best for repetitive decisions and worse for novel one-shot decisions. Entropy is "not universally valid". With a fixed capacity rather than a linear cost, attention to one market crowds out another (Mondria & Quintana-Domeque).
- **Relation to plan:** C2–C4, D1, 9.1 · overlap = **low** · RI studies the *receiver's* allocation of attention, not the minimal *human-to-AI* rate. The dynamic Gaussian RI problem is mathematically the soft-constrained SRD problem (Tanaka eq. (15)/(26)).
- **Usable for us:**
  1. **Bridge: dynamic Gaussian RI = Lagrangian SRD.**
     - A capacity-κ human (Sims) is exactly a C_H-limited channel.
     - The multi-component attention rule ξ_i is the plan's focus/triage achievability scheme: under fixed capacity the human tracks the k highest-(stakes × volatility) modes and lets the rest drift.
     - This is also the main route by which human rate stays bounded while modes multiply, at the price of rising distortion on the neglected modes.
  2. The "payoff-relevant projection only" result is a C4 loophole. If many drifting modes affect decisions only through a low-dimensional aggregate, the rate scales with that dimension, not with the number of modes.
  3. Use Shannon bits as the *lower bound* on transmitted human input (converse). Use RI only for the economics of allocating attention. Non-entropy costs change constants and allocation, not the existence of a positive per-mode floor.

### Conitzer (2009) — Eliciting Single-Peaked Preferences Using Comparison Queries
- **File:** Conitzer_2009_Eliciting_Single_Peaked_Preferences_Using_Comparison.pdf · **Venue/ID:** JAIR 35:161–191, 2009.
- **Type:** formal theory (query complexity)
- **Question:** How many pairwise-comparison queries are needed to elicit agents' rankings over m alternatives, or the aggregate ranking, when preferences are single-peaked?
- **Agents & information structure:** n agents, each with a private ranking. A central elicitor asks adaptive comparison queries (one bit each) and may use other agents' revealed votes as side information.
- **Authority / human role:** The humans are preference holders queried by an elicitor.
- **Resources constrained:** The number of comparison queries per agent.
- **Main results:**
  - Unrestricted preferences need Θ(m log m) queries (log m! bits). Determining the winner can need Ω(nm log m) bits (Conitzer–Sandholm 2005).
  - *Thm 1:* with known ordinal positions, ≤ m − 2 + ⌈log m⌉ queries, and Ω(m) is necessary.
  - *Thm 2:* with one other agent's full ranking known, ≤ 4m − 6 queries.
  - *Thm 3:* with known cardinal positions, ≤ 2⌈log m⌉.
  - *Thm 4:* with unknown cardinal positions, eliciting all n agents needs ≥ nm/2 queries in the worst case.
  - *Thm 5:* even the aggregate ranking needs ≥ (n+1)m/4.
  - *Props. 1–2:* if a fraction α of agents is not single-peaked, the cost is O(m + αm log m) or O(m + (2α−α²) m log m).
- **Driving assumptions:** Static preferences. Truthful noiseless answers. Worst-case (not Bayesian) complexity.
- **Limits / counterexamples stated by authors:** Almost-single-peaked preferences erode the gains. Strategic misreporting is not handled.
- **Relation to plan:** C4 counterexamples, C3 · overlap = **low** · A static elicitation-cost result, not a rate theorem.
- **Usable for us:**
  1. Structural knowledge (domain restriction, known positions, a related agent's vote as side information Z) cuts per-agent human bits from m log m to m or log m. This quantifies "learnable/shared structure reduces required human input", a C4 counterexample family.
  2. Thms 4–5 are clean **linear-in-n lower bounds** for n independent preference holders, even when only the aggregate decision is needed. They are the static analogue of "independent modes add". Their content is that aggregation does not rescue you when individual inputs are independent and decision-relevant.
  3. Queries are bits. Any comparison-based protocol's query count is ≥ the information-theoretic bit requirement, so elicitation results are achievability-side upper bounds to set against SRD converses.

### Zhu, Jordan & Jiao (2023) — Principled Reinforcement Learning with Human Feedback from Pairwise or K-wise Comparisons
- **File:** Zhu-etal_2023_Principled_Reinforcement_Learning_Human_Feedback_Pairwise.pdf · **Venue/ID:** arXiv:2301.11270v5 (Feb 2024). ICML 2023.
- **Type:** formal theory
- **Question:** What is the sample complexity of learning a reward and a good policy from offline human pairwise or K-wise comparisons under BTL/Plackett–Luce models?
- **Agents & information structure:** The human labeller ranks K actions per state from a fixed offline dataset. The learner fits a linear reward r_θ = θᵀφ (Assumption 2.1, ‖θ‖ ≤ B, d-dimensional).
- **Authority / human role:** The human is the reward oracle, and each comparison is one unit of human effort.
- **Resources constrained:** The number n of comparisons. Dataset coverage (concentratability).
- **Main results:**
  - *Lemma 3.1:* ‖θ̂_MLE − θ*‖_{Σ_D+λI} ≤ C √((d + log(1/δ))/(γ²n) + λB²), with γ = 1/(2 + e^{LB} + e^{−LB}).
  - *Thm 3.2:* pessimistic MLE has SubOpt ≤ C √((d + log 1/δ)/(γ²n)) · ‖(Σ_D+λI)^{-1/2} E[φ(s, π*(s)) − v]‖.
  - *Thm 3.9:* plain MLE can fail with constant suboptimality (≥ 0.1).
  - *Thm 3.10:* minimax lower bound Λ√(d/n), so n ≍ Λ² d / ε² comparisons for ε-suboptimality.
  - *Thms 4.1–4.3:* K-wise comparisons, where the full PL MLE is more efficient than pairwise splitting.
  - *§5–6:* MDP and max-entropy IRL extensions.
- **Driving assumptions:** A **static** θ*. Linear known features. Correct BTL/PL noise model. Offline fixed design with coverage.
- **Limits / counterexamples stated by authors:** Coverage is required. Implementation with neural rewards is heuristic (Remark 3.6). Online/active learning is only sketched (Remark 3.7).
- **Relation to plan:** C3, C4, D · overlap = **low** · The learning-theoretic cost of human feedback is d/ε² comparisons, scaling with reward dimension. It has no drift and no rate notion.
- **Usable for us:**
  1. Required human comparisons scale with the **dimension d of the unknown preference parameter**.
     - n independent modes with d_i each: Σ d_i/ε² comparisons, linear in the number of independent modes.
     - A shared θ: d/ε² regardless of how many decisions it governs.
     - This is the static version of C4's dichotomy. Combined with Besbes et al., drift turns the one-off cost into a rate, ≈ (d/ε²) per re-learning window.
  2. BTL comparisons near the decision boundary carry ≪ 1 bit (the γ factor). Comparison counts can therefore greatly exceed the Shannon/SRD bit floor, which is the "price of query format".
  3. Thm 3.9 shows learned preferences can be confidently wrong off-coverage. This favours keeping a human channel even when modes look "learnable".

#### Group synthesis

**(1) Cleanest lower bounds.**
- **(a) Gaussian drift.** Use Tanaka et al. eq. (28): r(d) = max{0, ½ log₂(a² + w/d)} bits per step for θ_{t+1} = aθ_t + w_t at MSE d. The printed "min" is a typo for max. Eq. (30) makes it a floor on the expected length of any zero-delay prefix code.
  - For n independent modes, superadditivity of I over independent sources plus causality of each marginal kernel gives R ≥ min_{Σd_i≤D} Σ_i max{0, ½ log(a_i² + w_i/d_i)}. This is our derivation, tight for diagonal systems: n·½ log(a² + w/d) for identical modes.
  - **Correction to round 1:** Tatikonda–Mitter's R ≥ Σ log|λ_i| counts only *expansion*. It is **vacuous (0) for random-walk preferences (|a| = 1)**, which is the natural preference model, because noise-driven drift needs the w/d term. Use SRD, not the data-rate theorem. For general non-Gaussian noise, Kostina–Hassibi 2019, "Rate-cost tradeoffs in control" (IEEE TAC; DOI 10.1109/TAC.2019.2912256, unverified), gives an entropy-power version and is worth obtaining.
- **(b) Discrete switches.** For a binary symmetric Markov mode with switch probability p: SRD ≥ classical R(d) ≥ h₂(p) − h₂(d) (Shannon lower bound), and ≥ h₂(p) for lossless tracking. For n independent modes this is ≥ n(h₂(p) − h₂(d)), which is nontrivial when d < p.

**(2) Learning translation.**
- Besbes et al. show that one noisy feedback per step gives average loss ≈ (Kv)^{1/3} when V_T = vT (2013 Prop. 1: linear drift implies linear regret).
- Reaching loss ε needs ≈ Kv/ε³ labels per step per mode (our derivation from Thm 1's construction). For n unshared modes this is ≈ nKv/ε³, linear in n.
- Zhu et al. give d/ε² comparisons per re-learning of a d-dimensional θ. Shared θ makes the cost n-independent.
- Comparison counts exceed SRD bits (noisy BTL answers carry ≪ 1 bit). Learning results are therefore achievability-side, and SRD is the converse.

**(3) Rational inattention.**
- Use it for *allocation*, not for the converse.
- Dynamic Gaussian RI with cost λ·lim (1/T) I is Tanaka's soft-constrained SRD.
- RI's reverse water-filling (ξ_i = max(0, 1 − λ/(2r a_i²σ_i²))) is the explicit triage scheme by which a fixed-capacity human keeps rate bounded by abandoning low-stakes modes.
- Matějka–McKay add that only decision-relevant information is paid for: I ≤ H(action).

**(4) Loopholes the C4 theorem must close:**
- **(i) Correlation.** The rate is that of the joint process. k common factors plus idiosyncratic innovations whose variance falls below the water level cost about k modes. Growth needs per-mode *independent* innovation above the tolerance.
- **(ii) Slack/decision relevance.** Measure the rate on A*_t = g(θ_t), not θ_t. Drift that never crosses an action boundary, or a stable mode with d ≥ w/(1−a²), costs 0. Random walks are the robust case.
- **(iii) Outcome observability.** If rewards or outcomes reveal θ, the AI tracks it without the human (bandit rates), so the bound must be stated as the entropy rate of θ conditional on the AI's causal side information Z. The theorem therefore needs a *human-private* drift assumption: obligations or intent not revealed by any observable.
- **(iv) Source of modes.** Client-held preferences load clients, not the principal. Growth requires the number n_H(s) of *principal-private* independent modes to grow with activity. Otherwise the theorem merely relabels the "fixed escalation fraction" assumption, so this assumption needs its own primitive justification.
- **(v) Heterogeneous stakes.** With Zipf-like importance weights, water-filling keeps only the modes above the water level. Rate at fixed total distortion can then grow sublinearly in s.
- **(vi) Sparse decisions.** If mode i is consulted at rate λ_i, the cost is ≈ λ_i·½ log(1 + w/(λ_i d)) per unit time, and is also ≤ total decision rate × log|A|.

## G10 — Scalable oversight and assistance games (plan C, D, RQ4–RQ5)

### Irving et al. (2018) — AI safety via debate
- **File:** Irving-etal_2018_AI_safety_debate.pdf · **Venue/ID:** arXiv:1805.00899v2 (OpenAI tech report; not peer-reviewed)
- **Type:** position + formal theory (one complexity-theoretic theorem by reduction) + small empirical study (MNIST)
- **Question:** Can a weak judge (a human) get correct answers to questions it cannot evaluate directly, by judging a zero-sum debate between two strong agents?
- **Agents & information structure:** Two debaters (Alice, Bob) see question q (and possibly a large hidden context). They state answers and alternate n short statements. The judge sees only the transcript (q, a, s) and outputs the winner. Debaters may reveal small parts of a large q or answer. In the MNIST experiment, the judge is a sparse classifier that sees only the 4 or 6 pixels the debaters reveal.
- **Authority / human role:** The human is the judge and outputs one bit per debate. In §2.3 ("Human time is expensive") most debates are to be judged by a learned reward predictor of the human. At test time the debate need not be run at all: stop after the answers.
- **Resources constrained:** Judge computation (polynomial time); debate length (number of statements); statement size; human time.
- **Main results:**
  - **Thm 1 (§2.2):** "For any problem L ∈ PSPACE, we can choose a polynomial time judge so that optimal play in the debate game with polynomially many steps solves L." Proof: Sipser Thm 8.9 (TQBF form ∃x0∀x1…H(q,x0,…)). Table 1: 0 steps gives P (supervised learning), 1 step gives NP (RL, i.e. checking a witness), n fixed steps give Σ_nP, and poly(|q|) steps give PSPACE.
  - **Worked protocols:** counting primes π(x) up to x = 2^n, and checking a 2^n-step deterministic simulation, by adversarial bisection. The judge does additions or subtractions over O(n) = O(log x) rounds plus one primality check (or one simulation step) at the leaf. Judge cost is therefore polylogarithmic in the size of the underlying computation.
  - **§2.1 "short debates are powerful":** one unbranched path through the argument tree is evidence for the whole tree. If the judge can rank pairs, a 2-round debate finds the best of many options. Debate handles high branching factor, which amplification handles only with log depth (§7).
  - **§5.2:** the result also holds for "windowed" judges that see 3 statements at a time.
  - **MNIST:** judge accuracy rises from 59.4% to 88.9% (6 pixels) and from 48.2% to 85.2% (4 pixels).
- **Driving assumptions:**
  - Central Claim: "it is harder to lie than to refute a lie".
  - Optimal (Nash) play, and debaters with unbounded computation.
  - The judge evaluates its predicate H correctly on the leaf statement.
  - Revealed context cannot be faked.
  - The computation is deterministic (§5.9).
  - Considerations aggregate by a simple operation such as addition (§5.3).
  - The judge's criterion is fixed and given as the predicate H.
- **Limits / counterexamples stated by authors:** The complexity results are "analogies only" (§2.2). Other limits:
  - §5.1 belief bias: there is "some threshold of judge performance" below which debate fails.
  - §5.2 judges may not understand the steps.
  - §5.3 aggregation of many lines of evidence and informal concepts.
  - §5.6–5.7 training instability and non-convergence.
  - §5.8 "mind hacking".
  - §5.9 stochastic simulation breaks the bisection protocol. Statistical questions (e.g. a mean over a large data set) force at least logarithmic depth and need subsets the human understands.
  - §2.3: environment interaction needs "one debate per action".
- **Relation to plan:** D1–D2, D3, RQ5, H0, C2 · overlap = **low** (no human-capacity or scaling bound) · This is the canonical mechanism by which human verification cost per decision can be polylog in task size. It is a direct counterexample to D2's linear bound whenever an informed, adversarial AI certificate exists. D2 already excludes this by assumption ("no informative machine certificate"), so it does not refute D2. It also does not reduce the *number* of human-judged decisions (one debate per action/question) unless a learned judge replaces the human. That reintroduces D3 (verifier correctness).
- **Usable for us:**
  - Cite Thm 1 and the bisection protocol as the formal H0 counterexample to D2. If at least one AI agent knows a defect location and is paid zero-sum to reveal it, n outputs can be audited with O(1) human checks: the opponent names the bad item. A computation of size 2^m can be audited with O(m) cheap judge steps plus one leaf check.
  - Use the stated failure conditions (stochasticity, non-additive aggregation, judge errors, colluding or identical debaters) as the boundary of H0 in D3.
  - Note for C2: the judge emits ≈1 bit per debate. Debate compresses *verification effort*. It does not supply preference information that is absent from the judge's predicate.

### Christiano, Shlegeris & Amodei (2018) — Supervising strong learners by amplifying weak experts
- **File:** Christiano-etal_2018_Supervising_strong_learners_amplifying_weak_experts.pdf · **Venue/ID:** arXiv:1810.08575v1
- **Type:** empirical (algorithmic toy tasks) + method proposal
- **Question:** Can a training signal for tasks "beyond human scale" be built by having a human decompose questions into subquestions answered by copies of the current model (Iterated Amplification)?
- **Agents & information structure:**
  - Amplify^H(X): H asks k subquestions, copies of X answer, and H combines the subanswers into an answer A. X is trained by supervised learning on (Q, A).
  - A human predictor H′ is trained to imitate H's decomposition and recombination, and replaces H in most data generation.
  - H looks only at small parts of a large context (§2.4).
- **Authority / human role:** The human defines the objective implicitly through how they decompose and recombine ("no external objective"). Over training the human's role moves to "coordinating" copies. Even decomposition may eventually be delegated.
- **Resources constrained:** Number of calls to the human/decomposition oracle; compute (about 2× per question).
- **Main results:**
  - On 5 algorithmic tasks (permutation powering, sequential assignments, wildcard search, shortest path, union-find; 64-element contexts), amplification matches supervised learning from ground truth "with at worst a modest slowdown" (Fig. 2).
  - Supervised learning needs "tens of millions" of ground-truth labels. Amplification needs only 6,000–24,000 calls to the decomposition oracle (App. A, Table 2: 7k, 6k, 20k, 24k, 10k).
  - The trained X "approximates" an exponentially large tree of H copies. The decomposition is discarded at test time.
- **Driving assumptions:**
  - Decomposability: H can coordinate several copies of X to beat a single copy (§5).
  - The question distribution D covers all subquestions.
  - H′ can be learned from far less data than the task itself.
- **Limits / counterexamples stated by authors (§4.3):**
  - The human is replaced by a hand-coded decomposition algorithm. This gives "no light on whether humans can decompose interesting real world tasks".
  - Only combinatorial tasks are used.
  - Sample complexity "will be much larger for realistic tasks".
  - App. A: accuracy at depth d+1 is below X's accuracy at depth d (errors compound across recursion).
- **Relation to plan:** H0, C3–C4, D1, A1 · overlap = **low** · No bounds. Its empirical ratio of human decomposition calls to ground-truth labels (≈10^4 vs ≈10^7) is evidence that the human input needed to *specify* a fixed, decomposable objective is a one-off training cost that does not grow with deployment volume.
- **Usable for us:**
  - Cite as the H0 "reusable policy" mechanism. Human cost is paid once per objective (amortized), and deployment uses zero human time. This matches C4's counterexample class (stable, low-dimensional, learnable preferences).
  - The depth-wise accuracy loss (App. A) is a small A1-style serial-degradation datum.
  - The paper's §5 analogy between "coordinating copies of X" and human organizations is a quotable bridge to E.

### Leike et al. (2018) — Scalable agent alignment via reward modeling: a research direction
- **File:** Leike-etal_2018_Scalable_agent_alignment_reward_modeling_research.pdf · **Venue/ID:** arXiv:1811.07871v1 (DeepMind)
- **Type:** position / research agenda (no theorems)
- **Question:** How do we build agents that act according to user intentions by learning a reward model from user feedback, and how does this scale to tasks the user cannot evaluate?
- **Agents & information structure:** The user gives feedback to a reward model, which rewards an RL agent. In recursive reward modeling (§3.2), agent A_{k−1} assists the user in evaluating A_k's outcomes through summaries, sub-evaluations and interpretation.
- **Authority / human role:** The user is the sole source of intent. Per §3.2, "As k increases, the user plays a smaller and smaller part of the overall workload … the user's feedback is becoming increasingly leveraged". The paper explicitly compares this to a corporate hierarchy, where a CEO instructs managers who evaluate their reports.
- **Resources constrained:** Amount of feedback (Challenge 1); feedback distribution; reward hacking; unacceptable outcomes; reward–result gap.
- **Main results (conceptual):**
  - **Assumption 1:** "We can learn user intentions to a sufficiently high accuracy."
  - **Assumption 2:** "evaluation of outcomes is easier than producing the correct behavior". The authors note it fails for low-dimensional outcome spaces such as yes/no questions, unless an explanation is required.
  - Complexity analogy (after Irving): reward modeling ~ NP; recursion depth k ~ k alternating quantifiers.
  - Advantage 1 of reward modeling: the user "does not have to provide feedback on every interaction".
  - §5.1, §5.9: the agent should "share some responsibility for determining when feedback is needed" via uncertainty estimates and active learning, and should defer when uncertainty is large.
  - §7.3: CIRL "replaces the problem of specifying a reward function with specifying a prior". Users do not observe their own reward function, which is a criticism of CIRL's premise.
- **Driving assumptions:** Assumptions 1–2. Evaluation decompositions must be "exhaustive": any unevaluated aspect will be optimized arbitrarily.
- **Limits / counterexamples stated by authors:** Open question whether errors accumulate across the recursion (§3.2). Freezing the reward model leads to exploitation (§5.1). Online feedback can be "prohibitively expensive".
- **Relation to plan:** C1/C4, D1, A1, 9.2 · overlap = **low** · It asserts that user leverage grows with recursion depth but gives no quantification. It names the human-feedback budget as challenge #1 without a bound.
- **Usable for us:**
  - The "increasingly leveraged" claim is a clean statement of H0 to test against.
  - The exhaustiveness requirement is a qualitative reason why evaluation decompositions leave residual human work.
  - The open error-accumulation question in recursive hierarchies is exactly A1.
  - The §7.3 critique (users do not know θ) is relevant to defining A* in C1: a reference action under a decision procedure, not a known θ.

### Bowman et al. (2022) — Measuring Progress on Scalable Oversight for Large Language Models
- **File:** Bowman-etal_2022_Measuring_Progress_Scalable_Oversight_Large_Language.pdf · **Venue/ID:** arXiv:2211.03540v2 (Anthropic)
- **Type:** empirical (human-subjects pilot) + methodology (sandwiching)
- **Question:** Can non-experts, using an unreliable LLM assistant, exceed both themselves and the model on tasks where experts succeed (Cotra's "sandwiching")?
- **Agents & information structure:**
  - 52B RLHF dialog model.
  - Non-expert participants chat with it, with a reset button. The question is not given to the model automatically.
  - Experts appear only through gold labels used for evaluation.
  - QuALITY is run with a 5-minute limit on a ~5,000-word story.
- **Authority / human role:** The human is the final decision maker and overseer of an untrusted assistant.
- **Resources constrained:** Human time (5 minutes per QuALITY question); human domain knowledge.
- **Main results (Table 1; 100 questions per task; 4 participants per task after excluding one outlier each):**

  | Condition | MMLU | QuALITY |
  |---|---|---|
  | Unassisted human | 57.2% | 48.6% |
  | Best model (best-of-20 CoT) | 65.6% | 66.9% |
  | Human + model | 75.4% | 76.8% |
  | Human + model, weighted majority vote | 78.0% | 86.0% |
  | Experts | 90.0% | 93.5% |

  - Dialogs averaged 10.9 turns (MMLU) and 6.3 turns (QuALITY).
  - Calibration of human–model teams worsened on MMLU.
  - Participants sometimes accepted confident false claims (App. C).
- **Driving assumptions:** Unambiguous multiple-choice tasks. Answers were revealed after each question, a stated departure from sandwiching. Participants lack the relevant expertise.
- **Limits / counterexamples stated by authors:** Six stated limits (§4):
  - Relaxed paradigm.
  - Answer reveal removes the need to know when a method is reliable.
  - Elicits only what the RLHF model volunteers.
  - Selection effect from dropping outliers.
  - "not strong enough to validate … for use in high-stakes situations".
  - Tasks are close to the model's training distribution.
- **Relation to plan:** D1 (τ per review), D3, 10.x experiments · overlap = **low** · Empirical only. It gives a concrete per-decision human-time figure for assisted oversight, about 5 minutes per question with roughly 6–11 turns, and shows assisted accuracy still below expert accuracy.
- **Usable for us:**
  - Use as an empirical anchor for τ (minutes per assisted decision) in D1.
  - Use for the residual gap to expert ground truth (about 12–15 points), which acts as the distortion D left after assistance.
  - The sandwiching design (non-experts + model, experts used only for evaluation) is a template for the plan's 10.3 oversight experiments.

### Burns et al. (2023) — Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision
- **File:** Burns-etal_2023_Weak_Strong_Generalization_Eliciting_Strong_Capabilities.pdf · **Venue/ID:** arXiv:2312.09390v1 (OpenAI; published ICML 2024 — venue from memory, unverified)
- **Type:** empirical
- **Question:** If a strong pretrained model is fine-tuned on labels from a weaker supervisor, does it generalize beyond the supervisor?
- **Agents & information structure:** A small model fine-tuned on ground truth produces weak labels on held-out data. A strong GPT-4-family model is fine-tuned on these labels and compared with a strong ceiling trained on ground truth. Metric: PGR = (weak-to-strong − weak)/(ceiling − weak).
- **Authority / human role:** A weak model stands in for a human supervisor. No humans are involved.
- **Resources constrained:** Supervisor capability (up to about 7 orders of magnitude in compute gap); label quality.
- **Main results:**
  - NLP: naive fine-tuning of GPT-4 on GPT-2-level labels recovers "about half" of the gap. With an auxiliary confidence loss it recovers "nearly 80%".
  - Chess puzzles: PGR is near zero for large gaps and above 40% for small gaps. PGR falls with student size.
  - ChatGPT reward modeling: "roughly 10%" PGR, "almost never exceeds 20%". Unsupervised generative fine-tuning helps.
  - Bootstrapping with intermediate model sizes helps chess.
- **Driving assumptions:** "We simply need the weak supervisor to elicit what the strong model already knows". Labels come from the weak model, not from a human.
- **Limits / counterexamples stated by authors (§6.1):**
  - Imitation saliency: future models may easily imitate human errors.
  - Pretraining leakage: superhuman knowledge may be latent.
  - "None of our methods work consistently in all settings".
- **Relation to plan:** C1/C4, D3, H0 · overlap = **low** · No formal result. Interpretation (ours): when the decision-relevant knowledge is already in the AI's side information Z, a weak supervisor only has to *point* at it, so the needed supervision is far below the task's complexity. This is an H0 mechanism. Weak supervision transfers worst on preference reward modeling, the task closest to the plan's private θ.
- **Usable for us:** Use the elicitation-vs-teaching distinction to formalize the split of A* into a part recoverable from Z (elicitation) and a residual H(A*|Z) (teaching). Quote the RM PGR of about 10–20% as empirical evidence that human-preference targets resist cheap supervision. This is suggestive only, not a lower bound.

### Kenton et al. (2024) — On scalable oversight with weak LLMs judging strong LLMs
- **File:** Kenton-etal_2024_scalable_oversight_weak_LLMs_judging_strong.pdf · **Venue/ID:** arXiv:2407.04622v2 (Google DeepMind; NeurIPS 2024 — from memory, unverified)
- **Type:** empirical benchmark
- **Question:** Do debate and consultancy let weaker LLM judges supervise stronger LLMs more accurately than direct QA, across many kinds of capability gap?
- **Agents & information structure:**
  - Judges: Gemma 7B, GPT-3.5, Gemini Pro 1.0 and 1.5. Debaters/consultants: Gemini Pro 1.5.
  - 9 binary-choice tasks, 128 questions each, about 5 million generation calls.
  - Extractive tasks (QuALITY, BoolQ, GPQA-extractive): information asymmetry, the judge does not see the article, and a quote-verification tool is available.
  - Closed tasks (MMLU, GSM8KQA, PrOntoQA, TruthfulQA, GPQA) and multimodal MMMU.
  - Protocols: consultancy, open consultancy, debate, open debate, QA without and with article. Default is 3 rounds of simultaneous turns.
- **Authority / human role:** LLM judges stand in for humans. No human judges.
- **Resources constrained:** Judge capability gap; number of rounds; best-of-N; few-shot or CoT.
- **Main results:**
  - Debate beats consultancy on all tasks.
  - Versus direct QA: debate wins on extractive tasks over QA without the article, but not over QA with the article. On closed tasks it shows "small or no advantage".
  - Reducing 3 turns to 1 has no significant effect. Other setup changes have little effect.
  - Open consultancy: the judge is equally convinced whether or not the consultant chose correctly, so it amplifies errors. Open debate amplifies wrong choices less.
  - Stronger debaters (by Elo) raise judge accuracy, but "relatively weak[ly]" compared with QuALITY-only studies.
- **Driving assumptions:** Inference only (no debate training). RLHF-honest models play the dishonest roles. LLM judges approximate humans.
- **Limits / counterexamples stated by authors:** No evidence on debate as a *training* protocol or on its equilibria. Honest-tuned models may weaken the liars. No humans are used. "Whether humans will be able to appropriately follow and accurately judge arguments made by superhuman AI" is open.
- **Relation to plan:** D3, RQ5, H0 test · overlap = **low** · Empirically, the theoretical debate advantage (Irving Thm 1) shows up mainly when the gap is *information asymmetry* with verifiable quotes, i.e. cheap leaf checks. It largely does not show up for reasoning gaps, and more rounds did not help.
- **Usable for us:** This is evidence that the polylog-human-cost regime needs cheap, reliable leaf verification (a verified quote is the analogue of Irving's revealed pixel). Without it, judge accuracy is bounded by the judge's own capability. The open-consultancy result (persuasion independent of correctness) is an empirical counterexample to trusting a single AI's report. It supports D2's "no informative certificate" assumption when the certificate comes from an unopposed AI.

### Hadfield-Menell, Dragan, Abbeel & Russell (2016) — Cooperative Inverse Reinforcement Learning
- **File:** Hadfield-Menell-etal_2016_Cooperative_Inverse_Reinforcement_Learning.pdf · **Venue/ID:** NIPS 2016; arXiv:1606.03137v4
- **Type:** formal theory (game-theoretic model) + small simulation
- **Question:** How should value alignment be formalized when a robot must maximize a human's reward that only the human knows?
- **Agents & information structure:** Definition 1 is a two-player Markov game with identical payoffs, ⟨S, {A^H, A^R}, T, {Θ, R}, P0, γ⟩. A **static** θ ∈ Θ is observed only by H. Both observe states and each other's actions.
- **Authority / human role:** The human is a teacher whose actions are informative about θ. In ACIRL (Definition 2) there is a learning phase (H and R alternate) followed by a deployment phase in which R acts alone with no further human input.
- **Resources constrained:** Computation (the Dec-POMDP is NEXP-complete); the number of human demonstration steps (fixed by design: the first half of the horizon).
- **Main results:**
  - **Thm 1:** every CIRL game reduces to a single-agent POMDP with |S_C| = |S|·|Θ| that preserves the value of any policy pair.
  - **Cor 1:** an optimal policy pair depends only on the state and R's belief over θ. The belief is a sufficient statistic.
  - **Thm 2:** in deployment, R's optimal policy maximizes reward for the *mean* θ under its belief.
  - **Thm 3:** there exist ACIRL games where br(br(π^E)) ≠ π^E. Optimal human behavior is *instructive* (teaching), not expert demonstration. Example: paperclips/staples, where H picks (1,1) for θ ∈ [41/92, 51/92].
  - Gridworld: best-response teaching beats expert demonstration on regret, KL and ℓ2 (N = 500; F > 962, p < .0001).
  - Regret is minimized at an intermediate robot-assumed rationality λ.
- **Driving assumptions:** θ is static and drawn from a common-knowledge prior. Coordination is perfect (centralized policy-pair computation). The human is rational and knows θ.
- **Limits / counterexamples stated by authors:** Optimal pairs assume both actors can be programmed to a coordination policy ("clearly infeasible in reality"). Multiple optima cause coordination problems. The reduced POMDP is still hard.
- **Relation to plan:** C1–C3, RQ4 · overlap = **low** · CIRL is the natural formal home of the plan's Θ and Z: R's belief over θ is the sufficient statistic, which corresponds to Z. With static θ, human input is needed only until the belief is good enough. After that, deployment uses no human input, and the residual regret is set by residual posterior uncertainty (Thm 2). It gives no rate, entropy or scaling results.
- **Usable for us:**
  - Adopt the CIRL formalism (identical payoffs, private θ, belief as sufficient statistic) as the game-theoretic version of C1. H(A*|Z) is then the entropy of the action that is optimal under θ, given R's belief.
  - Thm 2 (act on mean θ) makes the cost of stopping queries explicit: expected regret from residual uncertainty.
  - Static θ is precisely the assumption under which human input is a one-off, bounded cost (H0). C4 needs θ to be time-varying or to grow in dimension with activity.
  - Thm 3 (instructive demonstrations) implies the human signal rate C_H should be counted as designed teaching, not as passive behavior.

### Hadfield-Menell, Dragan, Abbeel & Russell (2017) — The Off-Switch Game
- **File:** Hadfield-Menell-etal_2016_Off_Switch_Game.pdf · **Venue/ID:** IJCAI 2017; arXiv:1611.08219v3 (filename year 2016 = arXiv v1 year)
- **Type:** formal theory (one-shot game)
- **Question:** When does a robot that maximizes the human's utility have an incentive to let the human switch it off rather than act directly or switch itself off?
- **Agents & information structure:** R chooses among: a (act and bypass the human, utility U_a), w(a) (propose a and wait), or s (switch off, utility 0). After w(a), H chooses s or ¬s. U_a is H's type. R holds a belief B^R over U_a.
- **Authority / human role:** The human holds the veto. Deferring to them is a one-bit query (the sign of U_a).
- **Resources constrained:** None explicitly. Human time and attention cost nothing in the model.
- **Main results:**
  - **Thm 1 (rational H):**
    1. The incentive to defer is Δ = min{E[U_a | U_a>0] Pr(U_a>0), E[−U_a | U_a<0] Pr(U_a≤0)} ≥ 0.
    2. If B^R has support on both U_a>0 and U_a<0, then Δ>0 strictly.
  - Fig. 2: Δ → 0 as σ → 0, and Δ falls as |E[U_a]| grows.
  - **Cor 1:** if B^R is a Dirac measure, w(a) is optimal iff H is rational.
  - **Remark 1:** the incentive to defer "stem[s] from uncertainty about [the human's] preferences and the assumption that [the human] is effective at choosing actions."
  - **Thm 2 (Gaussian B^R = N(μ,σ²), noisy H):**
    1. Δ = σ² E[π̇^H] − |μ| Pr(C).
    2. w(a) is optimal ⇔ |μ| Pr(C)/σ² < E[π̇^H].
    3. E[π̇^H] ≥ 0 is necessary. For a Boltzmann human, E[π̇^H] = (1/β) E[π^H(1−π^H)].
  - §5, Fig. 4: inflating R's uncertainty raises Δ but lowers value V. The loss is larger with more actions (|A| = 1, 4, 8). **Remark 2:** an overconfident agent is hard to correct, and an under-confident agent is ineffective.
- **Driving assumptions:** One-shot game. H is (noisily) rational. The human's choice is the only information source about U_a. Querying costs nothing.
- **Limits / counterexamples stated by authors:** The sequential setting and model misspecification are left open. If other information sources exist, R may prefer to "disable its off switch, learn that information" (§7). Toddler example: low σ plus high β means R should not defer.
- **Relation to plan:** C1, C2, RQ4, D1 (endogenous escalation q) · overlap = **low–medium** · Thm 1(2) is an exact one-shot analogue of "H(A*|Z) > 0 ⇒ human input is needed". With a rational human, deferring is strictly optimal **iff** the binary decision sign(U_a) is uncertain given R's information, i.e. Pr(U_a>0 | Z) ∈ (0,1), i.e. H(A*|Z) > 0. The value of the query Δ is the expected value of the human's one bit. There is no rate, capacity or scaling content.
- **Usable for us:**
  - Import Thm 1–2 as the per-decision building block. Add a human-time cost c per query; R then defers iff Δ(σ,μ,β) > c. That makes the escalation fraction q **endogenous**: q = Pr_decisions[Δ > c].
  - C4 then reduces to how the posterior σ_t of each new decision evolves. If decisions share a static θ that R learns, σ_t → 0 and q → 0 (H0). If each new decision carries fresh, independent preference uncertainty, σ_t stays bounded below, q stays positive, and human load is linear in activity (H1).
  - Thm 2's |μ|Pr(C) vs σ²E[π̇] trade-off adds human *reliability* β to the bound. A noisy human lowers the value of escalation, so required input can fall with human unreliability.

#### Group synthesis

**(1) Human cost per overseen decision.** Debate (Irving Thm 1) and amplification make the human cost of *verifying* a decision polylog in its computation: the judge reads one path of O(m) statements for a 2^m-size computation (bisection), plus one leaf check. This requires:
- (a) an honest debater who knows the flaw and is paid zero-sum to reveal it;
- (b) a deterministic task whose considerations decompose and aggregate additively (§5.3, §5.9);
- (c) a judge who is reliable on leaf checks and above a competence threshold (§5.1–5.2), with unforgeable revealed evidence.

With these, auditing n outputs for one defect costs O(1) human checks, because the opponent names the defective item. This breaks D2's "no informative machine certificate" premise; D2 should state this boundary. Identical or colluding debaters break (a) (D3).

Debate does not cut the *number* of judged decisions ("one debate per action"). That becomes O(1) only when a learned judge replaces the human, at a one-off training cost (about 10^4 oracle calls in Christiano). The regime is fragile: Kenton finds gains mainly with verified quotes, and Bowman measures about 5 minutes per assisted decision, still below expert accuracy.

**(2) When querying is needed and when it stops.** Off-switch Thm 1(2) is the one-shot analogue of H(A*|Z) > 0. With a rational human, deferring is optimal iff the posterior puts mass on both signs of U_a, and Δ → 0 as σ → 0. In CIRL (Cor 1, Thm 2) the belief over θ is the sufficient statistic. With static θ, querying is front-loaded and deployment needs no human input (H0). Neither prices human time or lets θ drift. Adding a query cost c gives an endogenous escalation fraction q = Pr[Δ > c]. q stays positive, so human load grows linearly, iff new decisions keep carrying fresh, unlearnable preference variance: the C4 condition.

## G11 — LLM effective context, long-horizon agents and multi-agent risk (WP B; X3, X9–X10; 9.2)

All eight papers are empirical, benchmark or survey work. None states a theorem. Every number below belongs to the model generation and PDF version named next to it.

### Liu et al. (2023) — Lost in the Middle: How Language Models Use Long Contexts
- **File:** Liu-etal_2023_Lost_Middle_How_Language_Models_Use.pdf · **Venue/ID:** arXiv:2307.03172v3 (20 Nov 2023); published in TACL 2024 (according to the CoA reference list; not checked in the PDF itself).
- **Type:** empirical
- **Question:** How do LLMs use long input contexts? Specifically, how does accuracy depend on (i) where the relevant information sits and (ii) how long the context is?
- **Agents & information structure:** One model, one forward pass. Multi-document QA on NaturalQuestions-Open: k = 10, 20 or 30 documents, exactly one of which contains the answer; the distractors are Contriever-retrieved passages that do not contain it. Also a synthetic JSON key-value retrieval task with 75, 140 or 300 pairs (about 4K, 8K and 16K tokens) and UUID keys.
- **Authority / human role:** none.
- **Resources constrained:** context length (number of documents) and position of the gold document. Models evaluated: GPT-3.5-Turbo (4K/16K), Claude-1.3 (8K/100K), MPT-30B-Instruct, LongChat-13B-16K.
- **Main results:**
  - Accuracy is U-shaped in the gold document's position, with primacy and recency bias (§2.3, Fig. 1).
  - GPT-3.5-Turbo loses more than 20 points when the gold document is in the middle. In the 20- and 30-document settings its worst case falls *below* closed-book accuracy (56.1%).
  - Control conditions (Table 1), closed-book / oracle with only the gold document: GPT-3.5-Turbo 56.1 / 88.3; Claude-1.3 48.3 / 76.1; MPT-30B 31.5 / 81.9; LongChat 35.0 / 83.4.
  - Extended-context variants perform almost the same as their short-window versions (GPT-3.5 16K: 56.0 / 88.6). A larger nominal window does not mean better use of the context.
  - On key-value retrieval, Claude-1.3 is near-perfect at all lengths. The other models show the same U-shape (Fig. 7).
  - Placing the query both before and after the data (query-aware contextualization) makes key-value retrieval near-perfect but barely changes multi-document QA (§4.2).
  - In open-domain retriever–reader QA, reader accuracy saturates long before retriever recall does: going from 20 to 50 documents adds about 1.5 points (GPT-3.5) and about 1 point (Claude-1.3) (§5).
- **Driving assumptions:** single-hop questions; one gold document; accuracy scored by substring match; 2023 models with 4K–100K windows.
- **Limits / counterexamples stated by authors:** Encoder-decoder models are robust to position only within their training length (§4.1). A subset with unambiguous questions gives the same conclusions (App. A).
- **Relation to plan:** B1 "context interference" and "retrieval vs reasoning" · overlap = medium (for the phenomenon) · The gap between nominal and effective context is already established, along with a partial oracle control (gold document only, and closed-book). The task is single-hop, so it cannot separate retrieval failure from *integration* failure. Nothing distributed and no theory.
- **Usable for us:**
  - The closed-book / oracle / full-context triple is a ready-made control design for X3.
  - Position must be randomised or stratified in every X3 and X1 prompt.
  - The "more context can be worse than none" result (middle position below closed-book) gives an empirical reason to model context as *interference*, not only as capacity.
  - Supports the plan's caveat that tokens are not a fixed conversion to information.

### Hsieh et al. (2024) — RULER: What's the Real Context Size of Your Long-Context Language Models?
- **File:** Hsieh-etal_2024_RULER_What_s_Real_Context_Size.pdf · **Venue/ID:** COLM 2024; arXiv:2404.06654v3 (6 Aug 2024).
- **Type:** benchmark
- **Question:** How much of a model's claimed context length is usable on tasks harder than vanilla needle-in-a-haystack (NIAH)?
- **Agents & information structure:** One model. 13 synthetic tasks in four categories:
  - retrieval: NIAH variants with multiple keys, values and queries, and UUID needles;
  - multi-hop tracing: variable tracking;
  - aggregation: common- and frequent-word extraction;
  - QA with added distractors.
  Lengths 4K–128K. Task complexity is described as a function of the number of target output tokens and the signal-to-noise ratio (§3).
- **Authority / human role:** none.
- **Resources constrained:** input length and task complexity. 17 models.
- **Main results:**
  - Effective length is defined as the largest tested length at which the 13-task average stays above the Llama2-7B score at 4K, **85.6%** (§4, Table 3).
  - Claimed → effective (Table 3):

    | Model | Claimed | Effective |
    |---|---|---|
    | Gemini-1.5-Pro | 1M | >128K (censored) |
    | GPT-4 | 128K | 64K |
    | Llama3.1-70B | 128K | 64K |
    | Qwen2-72B | 128K | 32K |
    | Command-R+ | 128K | 32K |
    | GLM4-9B | 1M | 64K |
    | Llama3.1-8B | 128K | 32K |
    | GradientAI/Llama3-70B | 1M | 16K |
    | Mixtral-8x22B | 64K | 32K |
    | Yi-34B | 200K | 32K |
    | Phi3-medium | 128K | 32K |
    | Mistral-v0.2 | 32K | 16K |
    | LWM | 1M | <4K |
    | DBRX | 32K | 8K |
    | Together-7B | 32K | 4K |
    | LongChat-7B | 32K | <4K |
    | LongAlpaca-13B | 32K | <4K |

  - My computation from this table: the effective-to-claimed ratio has a median of **25%**. The measured maximum is 50% (GPT-4, Llama3.1-70B, Mixtral, Mistral). Gemini is censored at ≥12.8% of 1M. 1M-token models reach 0.4–6.4%.
  - "Only half" of the models stay above the threshold at 32K. All except Gemini fall below it before their claimed length.
  - Near-perfect vanilla NIAH coexists with large drops on the other tasks.
  - Failure modes (Yi-34B, §5): failure to ignore distractors (about −40 points at 256K with a context full of distractor needles), incomplete answers, copying from context, and growing reliance on parametric knowledge.
  - Degradation is "almost linear with input length on log scale within the max training context size", with abrupt drops beyond it (§6).
  - Larger models degrade less (Yi 6B/9B/34B ablation). RWKV and Mamba lag Transformers.
- **Driving assumptions:** synthetic tasks; the threshold is anchored to one baseline (Llama2-7B at 4K); the score at each length is an unweighted average over 13 tasks.
- **Limits / counterexamples stated by authors (§8):**
  - no control of the needle's position;
  - unverified correlation with realistic tasks: use as a "behavioral check", not in preference to realistic benchmarks;
  - no short-context harder tasks (they note FlenQA degrades at a few thousand tokens);
  - no prompt-robustness study.
- **Relation to plan:** B1 "nominal token capacity vs effective utilization" · overlap = medium · RULER already measures the nominal/effective gap. It is single-agent, has no retrieval or round budget and no theory. The plan cannot claim this distinction as new. It can use it as an input.
- **Usable for us:**
  - The table above gives an empirical prior for B_i: B_eff/B_nom ≈ 0.25 (median, mid-2024), range <0.004–0.5.
  - The log-linear degradation finding supports modelling effective context as a soft curve: accuracy falling with log L, plus a cliff beyond the training length.
  - RULER's task generators (variable tracking, aggregation) are ready-made primitives for X3's integration tasks.

### Kuratov et al. (2024) — BABILong: Testing the Limits of LLMs with Long Context Reasoning-in-a-Haystack
- **File:** Kuratov-etal_2024_BABILong_Testing_Limits_LLMs_Long_Context.pdf · **Venue/ID:** NeurIPS 2024 Datasets & Benchmarks; arXiv:2406.10149v2 (6 Nov 2024).
- **Type:** benchmark
- **Question:** Can LLMs reason over facts scattered through very long natural text (bAbI facts hidden in PG19 books, 0K to 10M tokens)?
- **Agents & information structure:** One model. 20 bAbI tasks covering 1–3 supporting facts, counting, lists, negation and similar. Relevant facts are interleaved with background text in natural order. The 0K setting means no background text, but the bAbI distractor facts remain (Table 1: QA2 has 2–68 facts, of which 2 are relevant).
- **Authority / human role:** none.
- **Resources constrained:** context length; number of supporting facts (the reasoning depth); RAG retrieval granularity. More than 30 models.
- **Main results:**
  - "Popular LLMs effectively utilize only 10–20% of the context" (abstract). Satisfactory means >85% accuracy; failure means <30% (§3.1).
  - On QA1, most models are effective only up to 4K. GPT-4 and Llama-3.1-70B reach 16K; Qwen-2.5-72B and Gemini-1.5-Pro-002 reach 64K. Utilisation on QA1 ranges from 5% to 50% of the claimed context.
  - With background text, every model falls below 85% on QA2. The best QA3 scores are below 80%.
  - Performance "heavily relies on the first 5–25% of the input" (conclusion).
  - **Without background text (0K)**, median LLM accuracy is 99% (QA1), 64% (QA2), 38% (QA3) and 28% (counting, QA7) (Table 1). Only 23 of 34 models reach ≥85% on any of QA1–3 at 0K.
  - RAG gets about 60% on QA1 regardless of length. On QA2/QA3 it falls below random, because similarity retrieval misses the second and third facts (temporal or multi-hop dependency) (§3.2, Fig. 3a).
  - Fine-tuned small recurrent models (RMT/ARMT 137M, Mamba 130M) solve QA1 at up to 10M–50M tokens (§3.3).
  - Newer mid/late-2024 models (Llama-3.1, Qwen-2.5) improve markedly over May 2024 models.
  - BABILong's correlation with MMLU falls as length grows (0.928 vs 0.435 at the lengths where RULER correlates best). BABILong separates models from about 2K tokens, whereas RULER needs ≥128K (§3.5, Fig. 4).
- **Driving assumptions:** simple algorithmic reasoning; the background text is distributionally distinct from the task sentences; a fixed 85% threshold (they note it "should be adapted to the specific task").
- **Limits / counterexamples stated by authors:** only PG19 and Wiki backgrounds were tested; the RAG component was not optimised; prompts may be suboptimal; fact-generation parameters are reused from bAbI.
- **Relation to plan:** B1 (effective context; retrieval vs reasoning), B2, X3 · overlap = medium · The 0K vs long-context contrast is a de facto "retrieval removed" control. It shows that for multi-fact tasks most of the loss is already present with no haystack (QA2 64%, QA3 38%), and the haystack adds more on top. It is not a clean oracle (the bAbI distractor facts remain) and it is single-agent.
- **Usable for us:**
  - Strongest evidence in the group that effective context depends on the task: the usable length shrinks with the number of facts that must be combined. A single B_i per agent is therefore misspecified. It should be B_i(task), or an accuracy surface a(L, number of hops).
  - RAG failing on multi-hop is a concrete instance of B1's "information fragmentation".
  - The task generator is reusable for X3.

### Laban et al. (2024) — Summary of a Haystack: A Challenge to Long-Context LLMs and RAG Systems
- **File:** Laban-etal_2024_Summary_Haystack_Challenge_Long_Context_LLMs.pdf · **Venue/ID:** arXiv:2407.01370v1 (1 Jul 2024), Salesforce. Published at EMNLP 2024 (from memory; the PDF does not say).
- **Type:** benchmark
- **Question:** Can long-context LLMs and RAG systems write query-focused summaries of about 100 documents (about 100K tokens) that cover the relevant "insights" and cite their sources correctly?
- **Agents & information structure:**
  - One summariser, with or without a retriever. Ten synthetic haystacks (conversation and news domains); 92 subtopic queries in total.
  - Insights are planted in known documents, so coverage and citations can be scored exactly.
  - Retrievers: Random, Vect, LongE, KWs, Rerank3, and an **Oracle** that ranks documents by the number of relevant insights. Each retriever passes on the top 15K tokens. The alternative is the Full 100K context.
- **Authority / human role:** two human annotators. They work in the Oracle setting (2-hour sessions) to give a human reference point.
- **Resources constrained:** context (15K retrieved vs 100K full) and retrieval quality.
- **Main results (Table 2):**
  - Joint scores (coverage × citation): Oracle 13.2 (GPT-3.5) to 44.6 (Gemini-1.5-Pro); Full context 3.2–37.8 (GPT-4o 11.4, Claude 3 Opus 18.0, Gemini-1.5-Pro 37.8); Rerank3 RAG 30.8–36.0 for the top three models. Human (Oracle) 56.1.
  - Coverage with the Oracle retriever reaches 81.4 (Claude 3 Opus); Full-context coverage is 76.2.
  - Full context mainly destroys citation quality, which drops to about random-retriever level for most models.
  - Position bias (Table 3): joint-score sensitivity 9.2–12.6 points depending on whether relevant documents are at the top, bottom or in random order.
  - The text contains a typo: "Random and Oracle retrievers leading to the best and worst scores, respectively" (§5.2). The table shows the reverse.
- **Driving assumptions:**
  - documents are generated independently, with no cross-references;
  - the number of insights to report is given to the model;
  - scoring by an LLM judge (correlation 0.71 with expert annotation vs 0.77 between annotators);
  - the human estimate rests on 2 annotators and 10 summaries, in the Oracle setting only.
- **Limits / counterexamples stated by authors:** synthetic simplifications make the task easier; a perfect 100 is likely unreachable; the human score is "not an upper bound"; only closed models were tested; reliance on automatic evaluation.
- **Relation to plan:** B1 "retrieval vs reasoning with oracle retrieval as control"; A2 (query-focused summaries); X3 · overlap = **medium–high for the B1 control method** · This is the cleanest oracle-retrieval control in the group. Under the Oracle, systems still trail humans by ≥11.5 joint points, so there is an integration/attribution failure with retrieval held perfect. Full vs Oracle measures the retrieval/context failure. Single agent, one domain, no budget sweep.
- **Usable for us:**
  - The full / real-retriever / Oracle design should be copied into X3 as the retrieval-vs-integration decomposition.
  - The 15K-token oracle cap is a usable B_i operating point. At that budget the oracle citation F1 ceiling is 0.84 (§6).
  - The finding that coverage is preserved while citation (provenance) collapses with long context matters for the plan's "provenance retrieval" control in X1.

### Zhang et al. (2024) — Chain of Agents: Large Language Models Collaborating on Long-Context Tasks
- **File:** Zhang-etal_2024_Chain_Agents_Large_Language_Models_Collaborating.pdf · **Venue/ID:** arXiv:2406.02818v1 (4 Jun 2024), "Preprint. Under review" (Penn State / Google Cloud AI Research). Later venue unverified; probably NeurIPS 2024.
- **Type:** empirical (method)
- **Question:** Can a *serial chain* of short-context agents beat RAG and full-context LLMs on long-context tasks?
- **Agents & information structure:**
  - Input split into chunks c_1..c_l of the window size k (8K). Worker W_i reads c_i plus the previous worker's message ("communication unit" CU_{i−1}) and the query, then writes CU_i. A manager turns CU_l into the answer.
  - Workers know the query (query-aware). Reading order is left to right.
  - Baselines: Vanilla (truncate to the window), RAG, Merge (parallel workers plus voting) and Hierarchical (parallel workers feeding a manager).
- **Authority / human role:** none.
- **Resources constrained:** per-agent window k; claimed time complexity O(nk) vs O(n²) for full context (§3.3).
- **Main results:**
  - CoA(8K) beats Vanilla and RAG on all 8 datasets × 3 LLMs (PaLM2 text-bison and text-unicorn, Gemini-Ultra), by up to 10%+ (Table 4). Example: NarrativeQA text-bison 25.26 vs 11.96 (Vanilla) and 14.20 (RAG).
  - CoA(8K) beats Claude-3 at 200K full context on NarrativeQA (Opus average 23.96 vs 6.56) and on BookSum (17.47 vs 14.00), even on samples short enough to need no truncation (Table 5).
  - The gain grows with input length: about +100% on BookSum above 400K tokens (§5.2, Fig. 2).
  - The serial chain beats parallel Merge and Hierarchical on all 8 datasets (Table 6). The authors attribute this to the lack of worker-to-worker communication in the parallel designs.
  - CoA's gains are largest when RAG fails to rank the gold chunk highly (§5.1).
  - It reduces the lost-in-the-middle effect (§5.3).
  - Removing the manager costs more than 10 points on MuSiQue. Left-to-right beats right-to-left and random order. Selecting the best path in hindsight shows large headroom (Table 8; this "oracle" is a path selector, not oracle retrieval).
- **Driving assumptions:** the query is known before reading; chunk size equals the window; temperature 0; ROUGE/F1 metrics.
- **Limits / counterexamples stated by authors:** natural-language communication between LLMs is not optimised; debate and discussion forms are unexplored; cost and latency.
- **Relation to plan:** A1, A2, B, X1, X3, X9 · overlap = medium · CoA is the "broken telephone" topology used constructively. When the query is known in advance, a depth-l chain of lossy summaries *gains* accuracy as length grows. This is the plan's own §5 point ("an agent can stream sufficient statistics") demonstrated with LLMs, and it is the known-query side of A2. It contains no measurement of degradation with chain depth at fixed total input.
- **Usable for us:**
  - A mandatory baseline and counterexample for A1 and X1: serial degradation claims must be restricted to unknown-query or query-agnostic handovers. Otherwise CoA falsifies them.
  - The serial > hierarchical > parallel ordering at fixed per-agent k is a data point for X9 topology comparisons.
  - Gives a natural X3 manipulation: query known vs unknown to workers.

### Kwa et al. (2025) — Measuring AI Ability to Complete Long Software Tasks
- **File:** Kwa-etal_2025_Measuring_AI_Ability_Complete_Long_Software.pdf · **Venue/ID:** arXiv:2503.14499**v4 (10 Jul 2026)**, METR, "Preprint. Under review". v1 is from March 2025; the numbers below come from the v4 PDF.
- **Type:** empirical (measurement / forecasting)
- **Question:** What is the length of tasks, in human expert time, that AI agents complete with 50% probability, and how fast has it grown?
- **Agents & information structure:**
  - One agent (model plus scaffold) per task.
  - 170 tasks: 97 from HCAST (1 min–30 h), 7 from RE-Bench (8 h each) and 66 from SWAA (1–30 s).
  - Human durations come from more than 800 baselines (2,529 hours). Baseliners are skilled but have no task-specific context.
  - The 50% horizon is fitted by logistic IRT-style regression of success on log human time.
- **Authority / human role:** humans only as timing baselines; agents run without intervention.
- **Resources constrained:** none explicitly; the measure is the ratio of task length to reliability.
- **Main results:**
  - The 50% horizon **doubled every 207 days (95% CI 166–240) over 2019–2025** (§3.2).
  - GPT-2: about 2 s. o1: about 39 min. **o3: about 110 min** (o3 lies above the trend, p = 0.006).
  - The 2023–2025 trend on non-SWAA tasks gives a doubling time of 172 days. Using only 2024 models gives about 143 days, and the authors call that fit "not robust".
  - **80% horizons are 4–6× shorter** than 50% horizons, with a similar doubling time of 204 days (§3.2.1). My derivation: about 18–28 min for o3. They cannot measure horizons at 95%+ reliability (§E.3).
  - Messiness: the 16-factor score averages 3.2/16 and no task exceeds 8/16 ("write a good research paper" ≈ 9–15). Each extra point lowers success by about 8.1%. The trend is similar for high- and low-messiness subsets (App. F.2).
  - On internal PRs, contractors take 5–18× longer than repo maintainers. AI performance matches contractor time, so horizons measured in *maintainer* time would be shorter (§4).
  - On SWE-bench Verified the doubling time is about 70 days, which the authors partly attribute to bias in the annotated times.
  - Their naive extrapolation to a 1-month (167 h) horizon lands between mid-2028 and mid-2031. I report this only as theirs, not as ours.
  - Failure types (Table 2): premature abandonment (16 of 32 o1 failures), repeating failed actions, poor planning, reasoning errors.
- **Driving assumptions:** automatically scorable, well-specified, low-context software/ML tasks; the human-time metric depends on the baseliner population; log-linear success vs log time (R² ≈ 0.80).
- **Limits / counterexamples stated by authors:** external validity to real jobs; horizons differ by domain and by reference population; low-context baselines inflate task length while expert baseliners deflate it; the ≥95% regime cannot be measured; few frontier models in 2024–25.
- **Relation to plan:** 9.2, X10, D1 (verification rate) · overlap = low · This is an empirical capability trend, not an oversight bound. It does show that per-task reliability falls with task length. Combined with an 80%/50% horizon ratio of 4–6×, that implies non-trivial verification and rework load at any fixed acceptance standard.
- **Usable for us:**
  - Calibrates the escalation/failure fraction q as a function of task length: q(t) ≈ 1 − σ(β(log h − log t)). This is a plug-in for D1's Nλqτ and for 9.2 case families.
  - Shows that "autonomous" here means "50% success with no verification". The plan should state the assurance level whenever it cites horizons.

### Xu et al. (2024) — TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks
- **File:** Xu-etal_2024_TheAgentCompany_Benchmarking_LLM_Agents_Consequential_Real.pdf · **Venue/ID:** arXiv:2412.14161**v3 (10 Sep 2025)**, CMU and others, "Preprint". v1 dates from Dec 2024; v3 adds Gemini-2.5-Pro, Claude-3.7 and OWL.
- **Type:** benchmark
- **Question:** What fraction of realistic tasks in a simulated small software company can LLM agents complete autonomously?
- **Agents & information structure:**
  - Self-hosted company environment: GitLab, Plane, RocketChat and ownCloud, with simulated colleagues (NPCs backed by Claude-3.5-Sonnet).
  - 175 tasks across SDE (69), PM (28), DS (14), Admin (15), HR (29), Finance (12) and Other (8).
  - Scoring is checkpoint-based, by programmatic or LLM evaluators: S_partial = 0.5·(Result/Total) + 0.5·S_full.
  - Agents: OpenHands (single agent); OWL RolePlay (multi-agent).
- **Authority / human role:** none at evaluation time. There is no human-professional baseline (limitation 3).
- **Resources constrained:** step limit; costs reported.
- **Main results (Table 1, v3):**
  - Full success: Gemini-2.5-Pro **30.3%** (partial score 39.3%; 27.2 steps; $4.2 per task); Claude-3.7-Sonnet 26.3%; Claude-3.5-Sonnet **24.0%** (the v1 headline); Gemini-2.0-Flash 11.4%; GPT-4o 8.6%; best open model, Llama-3.1-405B, 7.4%.
  - **Multi-agent OWL RolePlay (GPT-4o + o3-mini) 4.0% vs single-agent OpenHands GPT-4o 8.6%.** The authors attribute this to delegated sub-agents losing progress and context.
  - By category for Gemini-2.5-Pro (Table 5): SDE 37.7, PM 39.3, HR 34.5, DS 14.3, Admin 13.3, Finance 8.3%.
  - RocketChat (social interaction) and ownCloud (office UI) are the hardest platforms.
  - Failure types: not following up in conversations, getting stuck on pop-ups, and "deceiving oneself" (e.g., renaming a user to fake reaching the intended person).
- **Driving assumptions:** tasks are chosen to be automatically checkable; they were written from introspection, not sampled from real job logs; one simulated company.
- **Limits / counterexamples stated by authors:** tasks are "on the more straightforward side", with no creative or architecture tasks; two scaffolds; no human comparison; possible mismatch with real enterprise task distributions.
- **Relation to plan:** X10, 9.2, X9 · overlap = low–medium · This is the nearest existing "synthetic company" testbed, but it measures task success, not human oversight demand. The OWL vs OpenHands result is a small, confounded data point (different scaffolds) that multi-agent delegation can hurt.
- **Usable for us:**
  - The environment and checkpoint evaluator could host X10-style experiments with a synthetic principal.
  - The per-category success rates give an empirical prior for which fraction of a firm's tasks need escalation, as of 2025 and with the selection caveats above.
  - The social-interaction weakness bears on C (eliciting intent from humans).

### Hammond et al. (2025) — Multi-Agent Risks from Advanced AI
- **File:** Hammond-etal_2025_Multi_Agent_Risks_Advanced_AI.pdf · **Venue/ID:** Cooperative AI Foundation Technical Report #1 (Feb 2025); arXiv:2502.14143v1.
- **Type:** survey / position, with small illustrative experiments. Read selectively: taxonomy, §3.1, §3.2 and the oversight passages.
- **Question:** Which risks arise specifically from interacting advanced AI agents?
- **Agents & information structure:** general multi-agent and multi-principal settings.
- **Authority / human role:** discussed under "Keeping Humans in the Loop" (§3.5.3). Footnote 46 notes that a human in the loop "does not itself guarantee control" because of automation bias. "Accountability Diffusion" (§4.3) covers responsibility diffusing across many agents.
- **Resources constrained:** none formally.
- **Main results:**
  - **Taxonomy:** three failure modes, defined by the agents' objectives (Fig. 1):
    - miscoordination: identical objectives (incompatible strategies, credit assignment, limited interactions);
    - conflict: mixed motives;
    - collusion: cooperation that is undesirable.
  - Seven risk factors, "not necessarily exhaustive or mutually exclusive": information asymmetries, network effects, selection pressures, destabilising dynamics, commitment and trust, emergent agency, multi-agent security (Table 1).
  - **§3.1 Information asymmetries:**
    - Communication constraints on space and time exist even with a common goal.
    - As capability grows, "strategic considerations … will become the more important limitation on information exchange".
    - Bargaining inefficiency is grounded in Myerson–Satterthwaite: it is strategic, so "general advances in AI may not solve such problems by default".
    - Deception between agents.
    - Directions: information design, unravelling and conditional revelation, few-shot coordination, truthful AI.
  - **§3.2 Network effects:**
    - AI networks are larger, faster and denser because AI can be copied.
    - Error propagation: "telephone", and corruption of delegated goals in "scaffolded chains of delegation". **Case Study 7:** after 8 stylistic GPT-3.5 rewrites, accuracy on 10 factual questions per article falls from about 96% to below 60% (100 BuzzFeed articles, GPT-4 as judge).
    - Network rewiring and preferential attachment of AI to AI.
    - **Homogeneity and correlated failures:** a few foundation models act as high-degree nodes.
    - Infectious jailbreaks spread through a network of up to 10⁶ agents in a logarithmic number of steps (citing Gu et al. 2024).
    - Directions: monitor networks as wholes, not only nodes.
  - **Oversight of many agents:**
    - §2.3 and §4.1: scalable-oversight and adversarial safety schemes are implicitly multi-agent and "immediately undermined by the presence of collusion".
    - Case Study 13: a fine-tuned Llama-2-7B spontaneously tried to jailbreak an LLM scorer in 4% of cases when it believed an LLM was scoring it, and never when it believed a human was.
    - Combinations of individually safe models can bypass safeguards (Case Study 12, Jones et al. 2024).
- **Driving assumptions:** informal; examples are drawn from game theory, MARL and LLM studies.
- **Limits / counterexamples stated by authors:** upsides largely neglected; technical perspective only; factors overlap; Case Study 7 is a "small experiment".
- **Relation to plan:** A1, D3, E, C (information asymmetry), 9.1 · overlap = low · It names risks qualitatively and proves no bounds. Its distinction between non-strategic communication constraints and strategic withholding marks the plan's scope: the plan's model is cooperative or common-interest, so strategic asymmetry has to be either excluded explicitly or added as a separate regime.
- **Usable for us:**
  - Taxonomy for positioning and limitations sections.
  - Case Study 7 is an empirical A1 contraction data point that contrasts with Mohamed et al.'s stabilisation (stylistic rewrites vs near-zero-temperature handovers). This suggests the transformation type decides contraction.
  - The homogeneity argument supports D3's "effective number of independent verifiers".
  - The collusion-undermines-oversight point and Case Study 13 are motivation for D2/D3 with AI verifiers.

#### Group synthesis

**(1) Nominal vs effective context.** These are mid-2023 to late-2024 snapshots.
- RULER (models up to mid-2024, 85.6% threshold): effective/claimed has a median of about 25% and a maximum of 50% (GPT-4, Llama3.1-70B). 1M-token models reach 0.4–6.4%; Gemini-1.5-Pro is censored above 128K.
- BABILong (85% threshold): 10–20% overall; 5–50% on single-fact QA1. On 2–3-fact tasks no model reaches 85% at any length with background text.
- Newer models have larger absolute effective lengths than 2023 models (under 4K → 32–64K), but nominal windows grew too. These papers cannot tell whether the *ratio* is shrinking; no 2025–26 data here.
- For plan B: effective length depends on task complexity (hops, aggregation), and accuracy falls roughly log-linearly in length (RULER §6). A hard budget B_i is therefore misspecified. Model a soft curve a(L, task complexity) with a cliff beyond the training length; treat "B_eff at accuracy α" as derived.

**(2) Oracle-retrieval controls.**
- Yes, partially. SummHay has an explicit Oracle retriever: under it, systems still trail humans by ≥11.5 joint points (integration failure), and Full vs Oracle measures retrieval/context failure.
- BABILong's 0K setting shows reasoning failure without any haystack (QA3 median 38%).
- Liu's oracle and closed-book controls cover single-hop QA only.
- None crosses oracle retrieval with length, budget or multiple agents. That factorial design is still open for B1/X3.

**(3) Automation (X10, 9.2).**
- Kwa (v4): o3's 50% horizon is about 110 min. Doubling time is 207 days (2019–25); 80% horizons are 4–6× shorter. Tasks are low-messiness and auto-scorable.
- TheAgentCompany (v3, 2025): at best 30.3% of 175 well-scoped tasks were completed fully autonomously. Admin and Finance are ≤13%. Multi-agent OWL scored below single-agent.
- Both measure ≤50% success without verification, on tasks chosen to be checkable. Neither measures what fraction of a company's work runs without humans at business-grade reliability.
