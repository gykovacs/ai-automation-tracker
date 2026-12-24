# 15. Human work is AI's raw material

*Part VIII. What happens when everyone does it?*

A system can be kept working and still lose what feeds it.
AI learns from human work and then competes with it, so its supply of fresh knowledge depends on people continuing to produce it.

**Entries**

- [AI needs the human work it displaces](#ai-needs-the-human-work-it-displaces)
- [The law may restrict what AI learns from](#the-law-may-restrict-what-ai-learns-from)

## AI needs the human work it displaces

*Source of the limit: structural.*

AI learns from human creative and intellectual work and then competes with it.
If creators earn less, fewer new works are made.
For knowledge that keeps changing and cannot be checked automatically, AI then loses the fresh material it needs, and the labelling, rating and correcting that adapt it to each new task are ongoing human work too.
So rewarding creators and raters is a condition for AI staying current there, not only a matter of fairness.
Where answers can be checked automatically, AI can learn without them.

**Example.** Six months after ChatGPT was released, activity on Stack Overflow, the question-and-answer site and a source of the public data on which language models are trained, had fallen by about a quarter relative to its Russian- and Chinese-language counterparts, where access to ChatGPT is limited, and to mathematics forums, where ChatGPT is weaker ([del Rio-Chanona et al., 2024](https://doi.org/10.1093/pnasnexus/pgae400)).

On Wikipedia the first step, readers going elsewhere, is already visible.
After ChatGPT’s launch in November 2022, popular new articles whose content overlapped with its answers lost views relative to dissimilar articles, with weaker, not statistically significant signs of fewer edits; the authors note that some editors may lose motivation as their readers go ([Lyu et al., 2025](https://arxiv.org/abs/2503.00757)).

**Tests: what would show the limit giving way**

- **15.1a** · untested · checked 2026-12 — † A frontier model trained without new human-written data or human preference labels after a cut-off date stays within 2 points of a human-fed counterpart on a dated benchmark of new events and practices (questions about facts arising after the cut-off) for 18 months.
- **15.1b** · partly met · checked 2026-12 — † In non-verifiable domains (writing quality, advice, law), AI-feedback reward models match human-feedback ones on blinded human preference over a fresh, dated test set. *Evidence:* AI-feedback reward models matched human-feedback ones on summarisation and dialogue, but not on a fresh, dated test set or in advice or law ([Lee et al., 2023](https://arxiv.org/abs/2309.00267)); Constitutional AI removed human labels for harmlessness but still needed them for helpfulness ([Bai et al., 2022](https://arxiv.org/abs/2212.08073)); on writing quality most leading LLM judges barely beat random, and the reward model that worked was trained on expert edits ([Chakrabarty et al., 2025](https://arxiv.org/abs/2504.07532)).
- **15.1c** · not met · checked 2026-12 — Public contributions to knowledge platforms stabilise while AI use keeps rising. *Evidence:* Stack Overflow activity fell by about a quarter against comparison platforms within six months of ChatGPT, and weekly posts kept falling, from about 60,000 in May 2022 to 30,000 in May 2024 ([del Rio-Chanona et al., 2024](https://doi.org/10.1093/pnasnexus/pgae400)); ChatGPT sped up a decline already under way ([Helic and Santos, 2025](https://arxiv.org/abs/2509.05879)); popular new Wikipedia articles close to ChatGPT output lost views, with weaker, not significant signs of fewer edits ([Lyu et al., 2025](https://arxiv.org/abs/2503.00757)). Against this, Wikipedia’s aggregate engagement did not fall, though it grew less ([Reeves et al., 2024](https://arxiv.org/abs/2405.10205)), and Reddit’s developer communities showed no decline ([Burtch et al., 2024](https://doi.org/10.1038/s41598-024-61221-0)).

**Research so far.** The commons is thinning.
The fall in Stack Overflow activity in the example came with no change in post quality ([del Rio-Chanona et al., 2024](https://doi.org/10.1093/pnasnexus/pgae400)).
A second study of the same period confirms that ChatGPT sped up a decline already under way, but finds that the remaining questions became longer and somewhat harder ([Helic and Santos, 2025](https://arxiv.org/abs/2509.05879)).
Where people are bound by more than the exchange of answers, the effect is absent: while daily visits to Stack Overflow fell by about 1 million, roughly 12%, Reddit’s developer communities showed no detectable decline, which the authors attribute to their social fabric ([Burtch et al., 2024](https://doi.org/10.1038/s41598-024-61221-0)).
Weekly posts kept falling, more slowly, from about 60,000 in May 2022 to 30,000 in May 2024 ([del Rio-Chanona et al., 2024](https://doi.org/10.1093/pnasnexus/pgae400)).
On Wikipedia the picture is mixed: beyond the articles of the example, across twelve language editions page views, visitors, edits and editors did not fall in the period studied, though they grew less where ChatGPT was available ([Reeves et al., 2024](https://arxiv.org/abs/2405.10205)).
Between April 2023 and April 2024, the share of C4 tokens from websites whose robots.txt fully blocks at least one AI crawler rose from about 1% to more than 5%, and to more than 28% among its largest and most actively maintained sources ([Longpre et al., 2024](https://arxiv.org/abs/2407.14933)).
Training only on generated data collapses models, but accumulating it alongside real data avoids collapse ([Gerstgrasser et al., 2024](https://arxiv.org/abs/2404.01413)).
Verifying synthetic data before use, even with imperfect verifiers, prevented collapse in two tasks (matrix eigenvalues and news summarisation) ([Feng et al., 2024](https://arxiv.org/abs/2406.07515)).

On feedback, AI labels can replace human labels where an AI can judge.
Reward models trained on AI preferences matched RLHF (reinforcement learning from human feedback) on summarisation and dialogue ([Lee et al., 2023](https://arxiv.org/abs/2309.00267)).
Constitutional AI removed human labels for harmlessness but still used human labels for helpfulness ([Bai et al., 2022](https://arxiv.org/abs/2212.08073)).
On writing quality, most leading LLM judges barely beat random, while a reward model trained on expert edits chose revisions that experienced writers preferred 66% of the time ([Chakrabarty et al., 2025](https://arxiv.org/abs/2504.07532)).
Where answers can be checked, models learn without fresh human data: by reinforcement learning on checkable rewards ([Guo et al., 2025](https://doi.org/10.1038/s41586-025-09422-z)), even by proposing their own tasks ([Zhao et al., 2025](https://arxiv.org/abs/2505.03335)).
Self-improvement is bounded by the gap between generating and verifying ([Song et al., 2024](https://arxiv.org/abs/2412.02674)).

How far from the criterion: in verifiable domains, close; in changing, non-verifiable knowledge, untested.
No study measures a model’s currency after a cut-off without fresh human data.
The strongest counter is RLAIF (reinforcement learning from AI feedback) and verifiable rewards.
They narrow the entry to knowledge of a changing world that no checker can judge.

<details><summary>References (14)</summary>

- R. Maria del Rio-Chanona, Nadzeya Laurentsyeva, and Johannes Wachs. Large language models reduce public knowledge sharing on online Q&A platforms. PNAS Nexus, 2024. doi:10.1093/pnasnexus/pgae400. https://doi.org/10.1093/pnasnexus/pgae400
- Liang Lyu et al. Wikipedia Contributions in the Wake of ChatGPT. arXiv:2503.00757, 2025. URL https://arxiv.org/abs/2503.00757. https://arxiv.org/abs/2503.00757
- Harrison Lee et al. RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback. arXiv:2309.00267, 2023. URL https://arxiv.org/abs/2309.00267. https://arxiv.org/abs/2309.00267
- Yuntao Bai et al. Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073, 2022. URL https://arxiv.org/abs/2212.08073. https://arxiv.org/abs/2212.08073
- Tuhin Chakrabarty, Philippe Laban, and Chien-Sheng Wu. AI-Slop to AI-Polish? Aligning Language Models through Edit-Based Writing Rewards and Test-time Computation. arXiv:2504.07532, 2025. URL https://arxiv.org/abs/2504.07532. https://arxiv.org/abs/2504.07532
- Denis Helic and Tiago Santos. Stack Overflow Is Not Dead Yet: Crowd Answers Still Matter. arXiv:2509.05879, 2025. URL https://arxiv.org/abs/2509.05879. https://arxiv.org/abs/2509.05879
- Neal Reeves, Wenjie Yin, and Elena Simperl. Exploring the Impact of ChatGPT on Wikipedia Engagement. arXiv:2405.10205, 2024. URL https://arxiv.org/abs/2405.10205. https://arxiv.org/abs/2405.10205
- Gordon Burtch, Dokyun Lee, and Zhichen Chen. The consequences of generative AI for online knowledge communities. Scientific Reports, 2024. doi:10.1038/s41598-024-61221-0. https://doi.org/10.1038/s41598-024-61221-0
- Shayne Longpre et al. Consent in Crisis: The Rapid Decline of the AI Data Commons. arXiv:2407.14933, 2024. URL https://arxiv.org/abs/2407.14933. https://arxiv.org/abs/2407.14933
- Matthias Gerstgrasser et al. Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data. arXiv:2404.01413, 2024. URL https://arxiv.org/abs/2404.01413. https://arxiv.org/abs/2404.01413
- Yunzhen Feng et al. Beyond Model Collapse: Scaling Up with Synthesized Data Requires Verification. arXiv:2406.07515, 2024. URL https://arxiv.org/abs/2406.07515. https://arxiv.org/abs/2406.07515
- Daya Guo et al. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 2025. doi:10.1038/s41586-025-09422-z. https://doi.org/10.1038/s41586-025-09422-z
- Andrew Zhao et al. Absolute Zero: Reinforced Self-play Reasoning with Zero Data. arXiv:2505.03335, 2025. URL https://arxiv.org/abs/2505.03335. https://arxiv.org/abs/2505.03335
- Yuda Song et al. Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models. arXiv:2412.02674, 2024. URL https://arxiv.org/abs/2412.02674. https://arxiv.org/abs/2412.02674

</details>

## The law may restrict what AI learns from

*Source of the limit: institutional.*

Courts, copyright law, licensing and opt-outs may restrict what AI can learn from, and at what price.
Two United States trial courts have found training on books to be fair use, one on bought copies and one on pirated ones.
But an appeals court found that training a competing tool on copied material was not fair use.
Settlements and European rules are putting a price on access ([The Next Web, 2026](https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved); [European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).
Where they do, those who own fresh human work gain bargaining power, and AI’s access to new knowledge depends on paying them.

**Example.** Anthropic agreed to pay \$1.5 billion, about \$3,000 a book, to the rightsholders, authors and publishers, of some 500,000 books it had downloaded from pirate libraries to train its models; training on bought books had been held fair use, so the payment was for how the books were acquired; a court gave final approval in July 2026 ([The Next Web, 2026](https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved); [U.S. Copyright Office, 2025a](https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf)).

Where the AI competes with its source, a court has already stopped the copying.
ROSS Intelligence trained a legal search tool, meant to compete with Westlaw, on Westlaw’s headnotes, the editors’ notes on the points of law in each opinion.
On 29 September 2026 the Third Circuit held that this was not fair use, noting that ROSS’s AI was not generative and only returned passages from existing opinions ([United States Court of Appeals for the Third Circuit, 2026](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)).

**Tests: what would show the limit giving way**

- **15.2a** · not met · checked 2026-12 — Appellate courts in the United States and the EU hold that training generative models on lawfully acquired works is non-infringing, and licence prices for training data fall rather than rise. *Evidence:* No appellate court has held generative training non-infringing: the only US appellate ruling, on non-generative ROSS, rejected fair use ([United States Court of Appeals for the Third Circuit, 2026](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)); in the EU, Hamburg’s court held dataset building lawful without deciding on training ([Hanseatisches Oberlandesgericht Hamburg, 2025](https://www.cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/germany-robert-kneschke-v-laion-e.v)), and an Advocate General proposed the training questions be declared inadmissible ([Court of Justice of the European Union, 2026](https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250-25-like-company)). Two trial courts found training on books fair use, below appellate level ([U.S. Copyright Office, 2025a](https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf); [U.S. Copyright Office, 2025b](https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf)). Licence prices are unmeasured; Anthropic’s \$1.5 billion settlement paid for pirated acquisition ([The Next Web, 2026](https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved)).

**Research so far.** The first appellate ruling found on AI training, the Ross case of the example, went against fair use; the court distinguished Bartz and the pending OpenAI litigation because ROSS’s AI was not generative ([United States Court of Appeals for the Third Circuit, 2026](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)).
Two district courts had found training on books to be fair use ([U.S. Copyright Office, 2025a](https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf); [U.S. Copyright Office, 2025b](https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf)); the Kadrey ruling was expressly narrow.
In England, the High Court held that Stable Diffusion’s weights do not store the training images and are not an “infringing copy”, so Getty’s secondary-infringement claim failed ([High Court of England and Wales, 2025](https://www.judiciary.uk/judgments/getty-images-v-stability-ai/)).
The court did not decide the legality of training itself: Getty abandoned that claim for lack of evidence that training took place in the United Kingdom ([High Court of England and Wales, 2025](https://www.judiciary.uk/judgments/getty-images-v-stability-ai/)).

The converse would confirm the limit: a final appellate ruling or statute that requires licences for training generative models on copyrighted text.
No such ruling or statute existed in 2026.
In the EU, the Hamburg Higher Regional Court held in December 2025 that downloading images to build a training dataset was covered by the text and data mining exception, without deciding on training itself, and allowed a further appeal ([Hanseatisches Oberlandesgericht Hamburg, 2025](https://www.cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/germany-robert-kneschke-v-laion-e.v)).
In November 2026 an Advocate General proposed that the Court of Justice declare the training questions before it inadmissible, while reading that exception as covering, in principle, the use of works to train language models ([Court of Justice of the European Union, 2026](https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250-25-like-company)).
How far from the criterion: neither branch is settled.
The law now draws a line between generative and competing non-generative uses, and leaves generative training open on appeal.
The strongest counter to “the law will stop it” is Getty and the two district rulings.
The strongest support is Ross: where AI competes directly with its source, copying is not fair.

<details><summary>References (8)</summary>

- The Next Web. Anthropic \$1.5 billion copyright settlement approved. https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved, 2026. https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- U.S. Copyright Office. Bartz v. Anthropic PBC, 787 F. Supp. 3d 1007 (N.D. Cal. 2025) (fair use summary). https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf, 2025a. URL https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf. https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf
- United States Court of Appeals for the Third Circuit. Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc. (3d Cir. 2026). https://www2.ca3.uscourts.gov/opinarch/252153p.pdf, 2026. https://www2.ca3.uscourts.gov/opinarch/252153p.pdf
- Hanseatisches Oberlandesgericht Hamburg. Kneschke v. LAION e.V., Hanseatisches Oberlandesgericht Hamburg, 5 U 104/24, judgment of 10 December 2025. https://www.cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/germany-robert-kneschke-v-laion-e.v, 2025. URL https://www.cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/germany-robert-kneschke-v-laion-e.v. https://www.cms.law/en/int/publication/artificial-intelligence-and-copyright-case-tracker/germany-robert-kneschke-v-laion-e.v
- Court of Justice of the European Union. Opinion of Advocate General Szpunar in Case C-250/25 Like Company v Google Ireland. https://curia.europa.eu/site/jcms/p1\_1000088866/en/opinion-case-c-250-25-like-company, 2026. URL https://curia.europa.eu/site/jcms/p1\_1000088866/en/opinion-case-c-250-25-like-company. https://curia.europa.eu/site/jcms/p1_1000088866/en/opinion-case-c-250-25-like-company
- U.S. Copyright Office. Kadrey v. Meta Platforms, Inc., 788 F. Supp. 3d 1028 (N.D. Cal. 2025) (fair use summary). https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf, 2025b. URL https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf. https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf
- High Court of England and Wales. Getty Images v Stability AI \[2025\] EWHC 2863 (Ch). https://www.judiciary.uk/judgments/getty-images-v-stability-ai/, 2025. https://www.judiciary.uk/judgments/getty-images-v-stability-ai/

</details>

## Where the chapter stands

AI depends on human work that it also displaces, and that work is already declining in some public forums.
Synthetic and verifiable rewards narrow the dependence to knowledge of a changing world that no checker can judge.
The law has not closed the tap, but where AI competes directly with its source, copying has been held unfair.

## Where the ideas come from

The commons argument has strong recent evidence.
Public posting on a large question-and-answer platform fell after ChatGPT ([del Rio-Chanona et al., 2024](https://doi.org/10.1093/pnasnexus/pgae400)).
The supply of training data responds to AI ([Peukert et al., 2024](https://arxiv.org/abs/2404.18445)), and consent to crawling has declined sharply ([Longpre et al., 2024](https://arxiv.org/abs/2407.14933)).
Training on generated data degrades models ([Shumailov et al., 2024](https://doi.org/10.1038/s41586-024-07566-y)), unless real data are kept ([Gerstgrasser et al., 2024](https://arxiv.org/abs/2404.01413)).
Weak copyright lowers the incentive to create human content where AI output substitutes for it ([Gans, 2024](https://www.nber.org/papers/w32106)) and can shrink it over time ([Yang and Zhang, 2024](https://doi.org/10.2139/ssrn.4716233)), though for large models weak copyright can give higher welfare when the harm to creators is low ([Gans, 2024](https://www.nber.org/papers/w32106)).
Designs beyond the binary of copyright have been proposed, such as liability for realised harm after training ([Gans, 2024](https://www.nber.org/papers/w32106)) and market designs ([Dai et al., 2026](https://arxiv.org/abs/2606.12260)).
Human text may run out ([Villalobos et al., 2022](https://arxiv.org/abs/2211.04325)).
LLM output can raise individual creativity while reducing collective diversity ([Doshi and Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290)).
The human work behind AI systems is largely hidden ([Gray and Suri, 2019](https://search.worldcat.org/title/1052904468)).

The strongest counter is learning without fresh human work: reinforcement learning on checkable rewards ([Guo et al., 2025](https://doi.org/10.1038/s41586-025-09422-z)) and synthetic data that are verified before use ([Feng et al., 2024](https://arxiv.org/abs/2406.07515)).
These work where answers can be checked automatically, which limits the commons argument to knowledge of a changing world, for which no automatic checker exists.

The legal picture as of late 2026 does not support “the law will stop it”, but it is moving.
In two prominent United States trial rulings, training was found to be fair use, though in Bartz keeping pirated copies in a library was not, and one court said that AI outputs diluting the market for human works could change the result ([U.S. Copyright Office, 2025a](https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf); [U.S. Copyright Office, 2025b](https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf)).
In September 2026 an appeals court found that copying a legal publisher’s headnotes to train a competing, non-generative tool was not fair use ([United States Court of Appeals for the Third Circuit, 2026](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)).
In the United Kingdom, the High Court found that a trained image model’s weights are not an infringing copy of the works it was trained on ([High Court of England and Wales, 2025](https://www.judiciary.uk/judgments/getty-images-v-stability-ai/)).
Settlements and European rules are putting a price on the supply of human work and narrowing it ([The Next Web, 2026](https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved); [European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).

<details><summary>References (19)</summary>

- R. Maria del Rio-Chanona, Nadzeya Laurentsyeva, and Johannes Wachs. Large language models reduce public knowledge sharing on online Q&A platforms. PNAS Nexus, 2024. doi:10.1093/pnasnexus/pgae400. https://doi.org/10.1093/pnasnexus/pgae400
- Christian Peukert et al. AI and the Dynamic Supply of Training Data. arXiv:2404.18445, 2024. URL https://arxiv.org/abs/2404.18445. https://arxiv.org/abs/2404.18445
- Shayne Longpre et al. Consent in Crisis: The Rapid Decline of the AI Data Commons. arXiv:2407.14933, 2024. URL https://arxiv.org/abs/2407.14933. https://arxiv.org/abs/2407.14933
- Ilia Shumailov et al. AI models collapse when trained on recursively generated data. Nature, 2024. doi:10.1038/s41586-024-07566-y. https://doi.org/10.1038/s41586-024-07566-y
- Matthias Gerstgrasser et al. Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data. arXiv:2404.01413, 2024. URL https://arxiv.org/abs/2404.01413. https://arxiv.org/abs/2404.01413
- Joshua S. Gans. Copyright Policy Options for Generative Artificial Intelligence. Technical Report w32106, National Bureau of Economic Research, 2024. URL https://www.nber.org/papers/w32106. https://www.nber.org/papers/w32106
- S. Alex Yang and Angela Huyue Zhang. Generative AI and Copyright: A Dynamic Perspective. SSRN Electronic Journal, 2024. doi:10.2139/ssrn.4716233. https://doi.org/10.2139/ssrn.4716233
- Yan Dai et al. Market Design for AI: Beyond the Copyright Binary. arXiv:2606.12260, 2026. URL https://arxiv.org/abs/2606.12260. https://arxiv.org/abs/2606.12260
- Pablo Villalobos et al. Will we run out of data? Limits of LLM scaling based on human-generated data. arXiv:2211.04325, 2022. URL https://arxiv.org/abs/2211.04325. https://arxiv.org/abs/2211.04325
- Anil Rajnikant Doshi and Oliver P. Hauser. Generative AI enhances individual creativity but reduces the collective diversity of novel content. Science Advances, 2024. doi:10.1126/sciadv.adn5290. https://doi.org/10.1126/sciadv.adn5290
- Gray and Suri. Ghost Work: How to Stop Silicon Valley from Building a New Global Underclass. https://search.worldcat.org/title/1052904468, 2019. https://search.worldcat.org/title/1052904468
- Daya Guo et al. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. Nature, 2025. doi:10.1038/s41586-025-09422-z. https://doi.org/10.1038/s41586-025-09422-z
- Yunzhen Feng et al. Beyond Model Collapse: Scaling Up with Synthesized Data Requires Verification. arXiv:2406.07515, 2024. URL https://arxiv.org/abs/2406.07515. https://arxiv.org/abs/2406.07515
- U.S. Copyright Office. Bartz v. Anthropic PBC, 787 F. Supp. 3d 1007 (N.D. Cal. 2025) (fair use summary). https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf, 2025a. URL https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf. https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf
- U.S. Copyright Office. Kadrey v. Meta Platforms, Inc., 788 F. Supp. 3d 1028 (N.D. Cal. 2025) (fair use summary). https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf, 2025b. URL https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf. https://www.copyright.gov/fair-use/summaries/Kadrey-v-Meta-Platforms-Inc-788-F-Supp-3d-1028-ND-Cal-2025.pdf
- United States Court of Appeals for the Third Circuit. Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc. (3d Cir. 2026). https://www2.ca3.uscourts.gov/opinarch/252153p.pdf, 2026. https://www2.ca3.uscourts.gov/opinarch/252153p.pdf
- High Court of England and Wales. Getty Images v Stability AI \[2025\] EWHC 2863 (Ch). https://www.judiciary.uk/judgments/getty-images-v-stability-ai/, 2025. https://www.judiciary.uk/judgments/getty-images-v-stability-ai/
- The Next Web. Anthropic \$1.5 billion copyright settlement approved. https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved, 2026. https://thenextweb.com/news/anthropic-1-5-billion-copyright-settlement-approved
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

</details>

---

[← 14. Competition pushes automation too far, too fast](14-competition-pushes-automation-too-far-too.md) · [Contents](../README.md#contents) · [16. Shared models make everyone alike →](16-shared-models-make-everyone-alike.md)
