---
id: every-artefact-needs-someone-who-can-say-why-it-is-as-it-is
title: Every artefact needs someone who can say why it is as it is
source: structural
---
Code, reports and models are relied on, changed and audited only if someone can be asked why they are as they are. Work without such an owner is harder to trust and more often wrong. As AI multiplies what is made, it multiplies the need for people who engaged with it closely enough to answer. This entry covers answering for the work before anything goes wrong, not liability after harm and not the cost of keeping the work running.

## Example

At Microsoft, in Office, Exchange, Office365 and Windows, files without a strong owner had on average six times as many bugs as files with one. The authors' explanation is that code without a strong owner “might have no champion who will take responsibility to maintain and test” it [@greiler2015code]. An earlier study of Windows Vista and Windows 7 found the same: parts of the code with more minor contributors had more failures, both before and after release [@bird2011don].

## Tests

1. **untested** In a field study lasting at least six months, questions about code or reports made mainly by AI agents with no single human owner (“why is this so?”) are answered as quickly, and escalated as rarely, as questions about comparable work with a human owner.
   - Basis: No study compares time-to-answer or escalations for owned and unowned AI-made work.
2. **untested** † In a blinded study with recorded design decisions as ground truth, reviewers judge an AI's explanation of why an artefact is as it is to be accurate and sufficient at least as often as the explanation of its human author.
   - Basis: No study checks an AI's account of design rationale against recorded decisions.
3. **not met** People understand code they generated with an AI as well as code they wrote themselves, measured by how fast they find seeded errors in a controlled experiment.
   - Evidence: In a crossover experiment with 35 participants, errors took 32.5 seconds each to find in self-written code, 41.6 seconds in code produced with a language model and 87.2 seconds in code never seen before [@oertel2026comprehension].
   - Basis: Errors were found significantly faster in self-written than in AI-produced code (p = 0.043); the study is small (Oertel et al., Section IV.A).
   - Sources: @oertel2026comprehension

## Research so far

The software evidence predates AI and is consistent within Microsoft. In Windows Vista and Windows 7, adding the number of minor contributors to the usual predictors of size, complexity and churn markedly improved the prediction of failures [@bird2011don]. A replication across four further products confirmed that ownership goes with quality, while noting that a study of open-source projects did not replicate it [@greiler2015code]. Its authors add that when several engineers edit one file, “accountability can be unclear” [@greiler2015code].

The AI-specific evidence is early. People who prompted and reviewed AI code understood it less well than code they wrote, but far better than code nobody they could ask had looked at, and those who relied heavily on the AI chat while engaging little understood significantly less [@oertel2026comprehension]. So the need is for someone who engaged with the work, not necessarily for a human writer.

The law already demands an answer for some AI. For high-risk AI systems, the EU AI Act requires technical documentation of “the key design choices including the rationale and assumptions made”, to be kept for ten years, and gives affected people a right to “clear and meaningful explanations” of the system's role in a decision [@parliament2024regulation].

How far from the criterion: untested for AI-made work in the field. The strongest counter is AI that records and explains its own reasoning; if its explanations prove accurate against recorded decisions, it could answer many of the questions now put to an owner.
