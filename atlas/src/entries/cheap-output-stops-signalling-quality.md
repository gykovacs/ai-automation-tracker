---
id: cheap-output-stops-signalling-quality
title: Cheap output stops signalling quality
source: structural
---
When applications, reports and reviews cost little to produce, their number and polish say less about the effort and quality behind them. Polished but empty work passes the cost of checking to whoever receives it. Quality must then be judged by reading the work closely, or by signals that stay costly, such as reputation, track record and liability, and both take people's time. This entry covers the receiver losing a signal, not the contest that follows when the receiver answers with tools of its own.

## Example

In January 2026 the curl project ended its bug bounty. As AI-written reports flooded in, the share of reports that were real fell from above 15% to below 5%, and maintainers spent their time disproving the rest [@stenberg2026end].

Job applications lost their signal the same way. On a large freelance platform, employers paid more for tailored applications before ChatGPT, but not after [@galdin2025making]. Reviews are written with the same tools: between 6.5% and 16.9% of peer-review text at major AI conferences may have been substantially modified by language models [@liang2024monitoring].

## Tests

1. **untested** † An AI screen of AI-assisted applications predicts later job performance or contract completion as well as cover letters predicted it before language models.
   - Basis: No study tests an AI screen of AI-assisted applications against later performance; Galdin and Silbert show human-read signals stopped predicting completion, not an AI screen.
   - Sources: @galdin2025making
2. **untested** After LLM adoption, hiring markets show no fall in how often top-ability workers are hired.
   - Basis: Untested: the evidence is proxies. After ChatGPT employers no longer paid more for tailored applications (observed), but the 19% fall in hires of top-fifth workers is a structural-model estimate, not an observed fall (galdin2025making); experiments show ChatGPT made screening less accurate (cowgill2026does). The nearest observed evidence (Ramani and Zhang, Dec 2026; nearly 10,000 firms): AI-written edits cut the incremental R2 of profile text for next-job wage by 17.5% (p. 3); for entry-level roles one SD more exposed, firms raised defensive screening by 0.28 SD and kept hire quality (promotion unchanged, retention +0.9%), while hires fell 5.7%, insignificant after multiple-testing correction (pp. 32-33). This measures mean quality and number of hires, not how often top-ability workers are hired, so no study observes the test's quantity.
   - Sources: @galdin2025making, @cowgill2026does, @ramani2026adversarial
3. **untested** † Provenance or AI-detection tools reliably separate effortful from generated work at scale, so that effort can again serve as a signal.
   - Basis: No cited study measures instance-level separation of effortful from generated work; Liang et al. estimate LLM share only at corpus level.
   - Sources: @liang2024monitoring

## Research so far

Why the cost lands on the receiver follows from an older account of communication. Clark and Brennan treat it as a joint activity in which people try to minimise the work both sides do, from the start of each message to its being understood, not only their own. Of the costs they list, formulating and producing a message fall on the sender, and receiving and understanding it on the addressee. Where the addressee cannot ask back at once, as in email and letters, repairs by others are very costly, so senders revise before sending, and a fault is less excusable because the sender had the chance to revise; with a group of readers, the costs of reading, of faults and of repairs all rise (pp. 135–136, 142–147) [@clark1991grounding]. A language model cuts the sender's cost of formulating and producing to almost nothing and leaves the reader's cost where it was, so the sender's effort no longer rises with what a message asks of its readers. The chapter, from 1991, concerns two-way personal media and leaves books and other one-way media aside (p. 141); applying it to AI-written work is the atlas's reading, not the authors'.

How large the shifted cost is has been measured so far only by asking the receivers. In an online survey of 1,150 full-time US desk workers in September 2025 by BetterUp and the Stanford Social Media Lab, 40% said they had received “workslop” in the past month: AI-generated work that looks good but lacks the substance to move a task forward. They put it at about 15% of the work they receive and spent on average 1 hour 56 minutes dealing with each instance, which the researchers value at \$186 per employee a month from self-reported salaries. About half saw the sender as less creative, capable and reliable afterwards, and about a third were less willing to work with them [@liu2025ai; @betterup2025workslop]. The figures are self-reported, the survey's method has not been published in detail, and they leave out the time the tools saved those who sent the work.

For the freelance platform in the example, a structural model estimates that if written applications stop signalling ability, workers in the top fifth are hired 19% less often and those in the bottom fifth 14% more often [@galdin2025making]. Theory predicts pooling once cheap artefacts look as good as costly ones. In simulation, the high-quality seller's premium collapsed from 0.20 of the problem's value to zero, and participation by high types fell from 88% to 68% [@bauer2026last].

The strongest counter is in the same paper: an outcome-based warranty, with damages at least as large as the value at stake and collectible, restores separation at any level of AI capability [@bauer2026last]. That matches the entry's “signals that stay costly”. None of the criteria above has been decided. For the second, the evidence is proxies. The fall in what employers paid for tailored applications is observed, but the 19% fall in top-fifth hires is a model estimate, not an observed fall. The nearest observed evidence comes from nearly 10,000 firms: AI-written edits cut how much profile text predicts later pay by 17.5%, and in entry-level roles more exposed to this, firms screened harder (by 0.28 standard deviations) and kept the quality of those they hired, with unchanged promotion and 0.9% higher retention, while hiring fell 5.7%, a fall not significant after correction for multiple tests (pp. 3, 32–33) [@ramani2026adversarial]. That measures the average quality and number of hires, not how often top-ability workers are hired, so the test is untested. Liability, reputation and close reading remain the substitutes, and all take people's time or an answerable party.
