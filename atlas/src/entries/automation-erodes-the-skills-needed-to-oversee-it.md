---
id: automation-erodes-the-skills-needed-to-oversee-it
title: Automation erodes the skills needed to oversee it
source: structural
---
Experts are made by doing the work that automation takes over. When juniors no longer do it, fewer people learn to judge it, and practitioners lose skills they no longer use. People who only approve what AI made also report less ownership and less motivation, which weakens the very checks that remain; active collaboration with AI avoids most of this. The checking that AI work requires then rests on a shrinking pool of people able and willing to do it, and the shortage shows only years later. This entry covers the ability to do and judge the work without the AI, not lapses of attention with the skill intact.

## Example

At four endoscopy centres in Poland that began using AI to spot polyps, doctors found fewer adenomas when they worked without it: their detection rate fell from 28.4% before the AI arrived to 22.4% a few months later [@budzyn2025endoscopist].

Programmers lose skills the same way. In a preregistered trial with 52 mostly professional programmers, those who learned a new library with an AI assistant scored 15.4% lower (two grade points, d = 0.74) on a later quiz without AI, and they were not significantly faster [@shen2026ai].

So do pupils. In a field experiment with nearly 1,000 high-school students in Turkey, access to GPT-4 raised practice grades by 48%, but once access was removed those students scored 17% lower than the control group; a tutor with guardrails largely avoided the harm [@bastani2025generative].

## Tests

1. **untested** In a randomised trial, juniors trained with AI reach the unaided performance of an earlier cohort trained without it. The test is a fixed exam taken without AI: an audit, a code review or a diagnosis. The cohorts should be within 5% of each other, or within 0.2 standard deviations.
   - Basis: No randomised study has followed a cohort trained with AI into unaided expert performance. The short-horizon proxies disagree: in a randomised trial, learners who used AI scored 15.4% (d = 0.74) lower without AI (Shen et al.), while in a retrospective single-centre comparison of 3 CADe-trained with 3 conventionally trained endoscopists (6,000 patients) the AI-trained group's later unaided ADR was 5.3 points higher, 35.5% vs 30.3% (Orzeszko et al., p. 5280).
   - Sources: @shen2026ai, @orzeszko2025implementation
2. **untested** In clinical field data, practitioners' unaided detection rates (for example the adenoma detection rate in colonoscopy) stay level after two or more years of routine AI assistance.
   - Basis: Untested: no study read in full covers two years or more of routine AI assistance. Budzyn et al. compare unaided detection in the months before and after AI arrived at four Polish centres (28.4% to 22.4%), and Pedersen et al.'s Norwegian trial measures detection after a single period of AI use within the trial (no deskilling, OR 1.03, 0.79-1.34, possibly underpowered); both cover far less than two years. Merged from the twin test under the vigilance entry, which had marked the proxy 'partly met'.
   - Sources: @budzyn2025endoscopist, @pedersen2026learning
3. **untested** People who use AI passively, accepting what it produces, catch errors in AI output no less often than people who draft first and then refine with AI. The test uses errors seeded into the AI output.
   - Basis: No study compares error-catching on seeded errors between passive and active users; Lee et al. measure ownership and motivation, not error detection.
   - Sources: @lee2026relying, @shen2026ai

## Research so far

Deskilling is now measured, not only argued. In the programming trial in the example, the loss covered conceptual understanding, code reading and debugging, the skills needed to check AI output. Three of six ways of using the assistant went with high quiz scores; all three involved asking for explanations or conceptual help, not only for code [@shen2026ai]. In an EEG study, 83% of students who wrote essays with a chatbot (15 of 18) could not correctly quote their own essay minutes later, against 11% (2 of 18) of those who wrote with search or unaided [@kosmyna2025your]. The endoscopy study in the example is observational, a before-and-after comparison over a few months. A prospective trial in Norway with 13 endoscopists and 5,013 colonoscopies found no deskilling once the AI was removed: the share of colonoscopies in which the less experienced doctors found a polyp of 5 mm or more went from 31.9% before exposure to 36.3% after (odds ratio 1.03, 95% interval 0.79 to 1.34), with no change for the experienced; its authors note that it measured detection after removal rather than alongside AI use, as the Polish study did, and that it may be underpowered [@pedersen2026learning]. Doctors trained with AI from the start may even do better without it: in a retrospective comparison of three such trainees with three trained conventionally, in 6,000 patients, the AI-trained group's later unaided adenoma detection rate was 35.5% against 30.3% [@orzeszko2025implementation]. Both are single-centre observational studies, and the second has only six doctors.

Passive use also drains motivation. In a preregistered experiment, copying AI output lowered self-efficacy, ownership and meaning. The losses in efficacy and meaning persisted when people returned to manual work, while drafting first and refining with AI preserved them [@lee2026relying]. Four experiments with 3,562 participants found that AI raised immediate performance, but the gain did not carry over to solo work, and intrinsic motivation fell more after moving from AI to solo work than when people worked alone throughout [@wu2025human].

The pipeline is shrinking. Firms hire fewer young workers into AI-exposed occupations, so fewer future checkers learn the work [@brynjolfsson2025canariesb]. At one AI developer, the junior share of technical hires fell from 27% to 9% [@wilmers2026employment].

How far from the criterion: no randomised study has followed a cohort trained with AI into unaided expert performance. The existing trials cover hours or weeks, not years. On the second criterion, the Polish study compares a few months before and after the AI arrived [@budzyn2025endoscopist], and the Norwegian trial measures detection after a single period of AI use within the trial, not after two years of routine use [@pedersen2026learning]; and one centre's three-year record, read so far only as an abstract, shows unaided detection holding; the test stays untested until a study of two years or more is read in full. The strongest counter-evidence is that the loss depends on how AI is used: engaged use preserves learning [@shen2026ai; @lee2026relying]. And AI tutoring designed for learning beat active learning in class [@kestin2025ai]. So deskilling depends largely on how AI is used, which firms can design against, though at a cost in speed.
