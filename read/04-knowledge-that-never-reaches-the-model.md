# 4. Knowledge that never reaches the model

*Part II. What?*

Where data exist, they often do not reach the model.
The knowledge that matters most is often local, tacit or private, and a model sees only what reached its training data or what someone puts before it.
Much of this never reaches it.

**Entries**

- [In a niche, the experience builds up in people, not in data](#in-a-niche-the-experience-builds-up-in-people-not-in-data)
- [Local language is the least written down](#local-language-is-the-least-written-down)
- [Text leaves out sound†](#text-leaves-out-sound)
- [Tacit knowledge reaches AI only through its holders’ time](#tacit-knowledge-reaches-ai-only-through-its-holders-time)
- [Some data cannot be shared](#some-data-cannot-be-shared)
- [Someone must choose what the model sees](#someone-must-choose-what-the-model-sees)

## In a niche, the experience builds up in people, not in data

*Source of the limit: structural.*

A team that has done a task a hundred times has met the exceptions that general data rarely contain, and has learned which of them matter; some of this cannot be put into words.
General capability does not supply it; repetition with feedback in the niche does.
Where those repetitions happen only to people, as in surgery or field service, those people stay needed.
Where an AI system gathers them in use, the advantage passes to whoever runs it, not to AI in general.
This entry covers who has met the niche’s exceptions, not whether a model could learn them in use.

**Example.** In a study of 7,765 prostate cancer patients operated on by 72 surgeons, the cancer came back within five years in 18% of patients whose surgeon had done 10 earlier operations, against 11% for surgeons with 250; the gain did not level off until about 250 operations, and the authors could not yet say which techniques made the difference ([Vickers et al., 2007](https://doi.org/10.1093/jnci/djm060)).

Such skill is specific and fades.
In hip replacements at one US university hospital, even experienced surgeons took at least 32.4% longer the first time they used certain new versions of a device, and when the gap between uses of one version grew from its median to its 75th percentile, operations took about 3.4% longer ([Ramdas et al., 2017](https://doi.org/10.1287/mnsc.2016.2721)).

Where the repetitions are recorded, they can be passed on, and the gain goes to whoever holds the record.
At a large software firm’s customer support, an assistant fine-tuned on the conversations of the firm’s top agents, including how they calmed tense customers and asked clarifying questions, raised the issues resolved per hour by 15% on average and by about 30% for less skilled and less experienced agents; with it, agents of two months did as well as agents of more than six months without it ([Brynjolfsson et al., 2025](https://doi.org/10.1093/qje/qjae044)).

**Tests: what would show the limit giving way**

- **4.1a** · untested · checked 2026-12 — An autonomous system performs a niche procedure in vivo (on a living patient or in the field), for example surgery or field repair, after learning from its own repetitions. Complication or failure rates match those of experienced specialists across the full mix of real cases, including the rare exceptions.

**Research so far.** Experience in the niche matters for people, and systems are starting to capture it in narrow settings.
Surgeons’ experience with the same task improves their performance more than related experience, and it is more specific to the firm ([KC and Staats, 2012](https://doi.org/10.1287/msom.1120.0385)).
On the machine side, an autonomous surgical system trained on 16,000 trajectories (about 17 hours) from 34 ex vivo gallbladders (removed from the body) completed all 17 tasks of the clipping-and-cutting step of gallbladder removal on 8 unseen ex vivo gallbladders without intervention in its decisions, after a person had dissected the tissue and with a person reloading the clips ([Kim et al., 2025](https://arxiv.org/abs/2505.10251)).
This is strong counter-evidence, but it is ex vivo and covers eight cases.
The customer-service assistant of the example spread the tacit practice of the best workers in the same way ([Brynjolfsson et al., 2025](https://doi.org/10.1093/qje/qjae044)).
In both cases, the depth comes from repetitions in the niche that someone collected, which supports the scope of the entry: the advantage passes to whoever runs the system.

For learning from one’s own practice, the best system on the 2026 Continual Learning Exam cleared under half of its levels ([Zhao et al., 2026](https://arxiv.org/abs/2610.33956)).
The in-vivo criterion is untested: the surgical system worked on eight gallbladders outside the body.

<details><summary>References (6)</summary>

- Andrew Julian Vickers et al. The Surgical Learning Curve for Prostate Cancer Control After Radical Prostatectomy. JNCI Journal of the National Cancer Institute, 2007. doi:10.1093/jnci/djm060. https://doi.org/10.1093/jnci/djm060
- Kamalini Ramdas et al. Variety and Experience: Learning and Forgetting in the Use of Surgical Devices. Management Science, 2017. doi:10.1287/mnsc.2016.2721. https://doi.org/10.1287/mnsc.2016.2721
- Erik Brynjolfsson, Danielle Li, and Lindsey Raymond. Generative AI at Work. The Quarterly Journal of Economics, 2025. doi:10.1093/qje/qjae044. https://doi.org/10.1093/qje/qjae044
- Diwas Singh KC and Bradley R. Staats. Accumulating a Portfolio of Experience: The Effect of Focal and Related Experience on Surgeon Performance. Manufacturing & Service Operations Management, 2012. doi:10.1287/msom.1120.0385. https://doi.org/10.1287/msom.1120.0385
- Ji Woong Kim et al. SRT-H: A Hierarchical Framework for Autonomous Surgery via Language Conditioned Imitation Learning. arXiv:2505.10251, 2025. URL https://arxiv.org/abs/2505.10251. https://arxiv.org/abs/2505.10251
- Haoyu Zhao et al. Continual Learning Exam: Benchmarking Long-Horizon RSI and Experiential Learning in LLM Agents. arXiv:2610.33956, 2026. URL https://arxiv.org/abs/2610.33956. https://arxiv.org/abs/2610.33956

</details>

## Local language is the least written down

*Source of the limit: structural.*

Language varies by time, region, profession, firm and team, and the local varieties are the least written down, so a model trained mostly on public text fits them worst.
Intent reaches the AI through language, so misreading what “urgent” or “done” means in a team is a mistake about what is wanted, not only about words.
Only the people who use a local variety can tell the AI what its words mean there.
Whether communities also drift away from AI’s style on purpose, which would keep the gap open, is contested.

**Example.** In 2017 a Palestinian construction worker posted a photo of himself by a bulldozer captioned, in colloquial Arabic, “good morning”.
Facebook’s machine translation rendered it “hurt them” in English and “attack them” in Hebrew, and Israeli police arrested and questioned him for hours; no Arabic-speaking officer had read the post ([Hern, 2017](https://www.theguardian.com/technology/2017/oct/24/facebook-palestine-israel-translates-good-morning-attack-them-arrest)).

**Tests: what would show the limit giving way**

- **4.2a** · not met · checked 2026-12 — † On dialect, low-resource language and culturally specific benchmarks, such as VALUE, EnDive and Global-MMLU’s culturally sensitive subset, the gap between the best model’s scores on standard and on non-standard or low-resource varieties falls below 2 points. *Evidence:* Gaps exceed 2 points: Claude 3.5 Sonnet scored 88.45% on standard and 67.18% on Jamaican English Winograd items ([Gupta et al., 2025](https://arxiv.org/abs/2504.07100)); GPT-4o scored 0.832 against 0.716 on AAVE ([Lin et al., 2024](https://arxiv.org/abs/2410.11005)), and the VALUE benchmark documents dialect gaps ([Ziems et al., 2022](https://arxiv.org/abs/2204.03031)).
- **4.2b** · not met · checked 2026-12 — † When rewriting workplace text, models preserve dialect and cultural markers at the rate human editors do, with an identity erasure rate near zero. *Evidence:* When professionalising Indian, Singaporean and Nigerian English, models erased 10.26% of cultural markers on average (3.5–20.5% by model), far from near zero; no human-editor rate has been reported ([Navneet et al., 2026](https://arxiv.org/abs/2602.22145)).

**Research so far.** Gaps on dialects are documented ([Ziems et al., 2022](https://arxiv.org/abs/2204.03031); [Lin et al., 2024](https://arxiv.org/abs/2410.11005); [Gupta et al., 2025](https://arxiv.org/abs/2504.07100)), and so is the Western tilt of evaluation itself. 28% of MMLU questions need culturally sensitive knowledge, and 84.9% of its geographic questions concern North America or Europe ([Singh et al., 2024](https://arxiv.org/abs/2412.03304)).
When models “professionalise” text written in Indian, Singaporean and Nigerian English, they erase 10.26% of cultural markers on average (3.5% to 20.5% by model), while keeping the meaning ([Navneet et al., 2026](https://arxiv.org/abs/2602.22145)).
Rewriting by language models reduces the variance of writing complexity by 21–50% ([Sourati et al., 2025](https://arxiv.org/abs/2502.11266)).
These results measure how far models fit public varieties.
No benchmark tests firm- or team-specific usage, which is the entry’s core case.

<details><summary>References (7)</summary>

- Hern. Facebook translates 'good morning' into 'attack them', leading to arrest. https://www.theguardian.com/technology/2017/oct/24/facebook-palestine-israel-translates-good-morning-attack-them-arrest, 2017. https://www.theguardian.com/technology/2017/oct/24/facebook-palestine-israel-translates-good-morning-attack-them-arrest
- Abhay Gupta et al. EnDive: A Cross-Dialect Benchmark for Fairness and Performance in Large Language Models. arXiv:2504.07100, 2025. URL https://arxiv.org/abs/2504.07100. https://arxiv.org/abs/2504.07100
- Fangru Lin et al. Assessing Dialect Fairness and Robustness of Large Language Models in Reasoning Tasks. arXiv:2410.11005, 2024. URL https://arxiv.org/abs/2410.11005. https://arxiv.org/abs/2410.11005
- Caleb Ziems et al. VALUE: Understanding Dialect Disparity in NLU. arXiv:2204.03031, 2022. URL https://arxiv.org/abs/2204.03031. https://arxiv.org/abs/2204.03031
- Satyam Kumar Navneet, Joydeep Chandra, and Yong Zhang. When AI Writes, Whose Voice Remains? Quantifying Cultural Marker Erasure Across World English Varieties in Large Language Models. arXiv:2602.22145, 2026. URL https://arxiv.org/abs/2602.22145. https://arxiv.org/abs/2602.22145
- Shivalika Singh et al. Global MMLU: Understanding and Addressing Cultural and Linguistic Biases in Multilingual Evaluation. arXiv:2412.03304, 2024. URL https://arxiv.org/abs/2412.03304. https://arxiv.org/abs/2412.03304
- Zhivar Sourati et al. The Shrinking Landscape of Linguistic Diversity in the Age of Large Language Models. arXiv:2502.11266, 2025. URL https://arxiv.org/abs/2502.11266. https://arxiv.org/abs/2502.11266

</details>

## Text leaves out sound†

*Source of the limit: capability.*

Text models see tokens, not syllables, stress or tone.
Their tokens often cut across syllable boundaries, and words cut that way are encoded worse for syllable counting and rhyme ([Liao and Shi, 2026](https://doi.org/10.18653/v1/2026.acl-long.634)); models also lag well behind people at counting syllables and finding rhymes.
Where meaning rides on sound, as in lyrics, verse and speech, the check that matters is hearing the result.
Models translating songs miss the syllable counts on most lines even when they are given them ([Cho et al., 2025](https://arxiv.org/abs/2505.18614)).
Some languages add difficulties of their own, Hungarian among them.
Its stress falls on the first syllable of every word ([Goedemans and van der Hulst, 2013](https://wals.info/chapter/14)), which a melody must respect, and it builds words by adding suffixes ([Dryer, 2013](https://wals.info/chapter/26)).
It is also split more finely: the GPT-4 tokenizer needs 2.15 times as many tokens as English for the same text in Hungarian, against 1.64 in Italian ([Petrov et al., 2023](https://arxiv.org/abs/2305.15425)).
A singer hears the misfit at once.
Models that work on bytes or audio, or that check their output with a syllable counter, narrow this gap ([Belouadi and Eger, 2022](https://arxiv.org/abs/2212.10474); [Cho et al., 2025](https://arxiv.org/abs/2505.18614); [Chiu et al., 2026](https://doi.org/10.18653/2026.findings-emnlp.1174)), so it is partly one of design, not of principle.
Where the meaning is all in the text, this limit does not apply.

**Example.** When GPT-4o translated songs from animated films into Spanish, French, Korean and Japanese, it missed the syllable count of the original on 68–94% of lines even when it was given the counts, against 35–61% for the professional dubbed versions ([Cho et al., 2025](https://arxiv.org/abs/2505.18614)).

**Tests: what would show the limit giving way**

- **4.3a** · not met · checked 2026-12 — † On phonology benchmarks such as syllable counting and rhyme generation, text models reach the accuracy of people, on rare words as well as common ones. *Evidence:* The best model counted syllables correctly 55.3% of the time against 90.0% for people, and GPT-4 found rhymes for 69.1% of common and 46.1% of rare words against 86.4% and 60.4%; these are early-2024 models ([Suvarna et al., 2024](https://arxiv.org/abs/2404.02456)).
- **4.3b** · untested · checked 2026-12 — † In blind tests with professional singers or lyricists, lyrics that models write or translate to fit a given melody, including in languages with fixed initial stress such as Hungarian, are judged as singable as professional work.

**Research so far.** The best language model counted syllables correctly 55% of the time on a benchmark of English phonology, against 90% for people, and GPT-4 found rhymes for 69.1% of common and 46.1% of rare words, against 86.4% and 60.4% for people; the models were tested in early 2024, before reasoning models ([Suvarna et al., 2024](https://arxiv.org/abs/2404.02456)).
GPT-4 misaligns prominent words with prominent notes and drops syllables when fitting lyrics to a melody.
A dedicated revision model beat GPT-4 by 25% in musicality and text quality ([Zhao et al., 2024](https://arxiv.org/abs/2409.00292)).
This is English-only and judged against baselines rather than professionals.
Speech-native models narrow the gap of modality: Moshi models speech directly and is designed to keep the emotion and non-speech sounds that a text pipeline loses, with a latency of 200 ms in practice ([Défossez et al., 2024](https://arxiv.org/abs/2410.00037)).
No benchmark was found that tests singability in low-resource languages against professional lyricists.
In the dubbing study of the example, the authors’ own model, which also sees the audio and video and reasons about syllables step by step, missed 22–60%, fewer than the dubbed versions in Spanish, Korean and Japanese ([Cho et al., 2025](https://arxiv.org/abs/2505.18614)).
Without tools, three Claude models left about four lines in five off-count when translating English lyrics into Chinese.
Asked to count for itself, one model still left about one in four.
With a deterministic syllable counter in the loop the error fell below 1% of the counts on completed items ([Chiu et al., 2026](https://doi.org/10.18653/2026.findings-emnlp.1174)).
In listeners’ ratings of sung translations, the syllable-count distance did not predict how singable the lyrics were judged, while a measure of consonant clusters and vowel openness did ([Liu et al., 2026](https://doi.org/10.18653/v1/2026.eacl-srw.42)).
So counting can be fixed by tools; what remains is stress and sound.
None of these studies measures whether stressed syllables fall on strong beats, and none covers Hungarian; for Czech, which also stresses the first syllable, GPT-4 is reported to struggle with the structure of strophes, though without numbers ([Chudoba and Rosa, 2024](https://arxiv.org/abs/2407.12790)).

How far from the criteria: the first is not met for the models tested, and the second is untested.
The strongest counter is design: token-free and speech-native models narrow the gap, and a syllable counter in the loop nearly removes counting errors, so the limit is partly one of how text models are built and used.
It holds most firmly for stress and for how the result sounds.

<details><summary>References (12)</summary>

- Disen Liao and Freda Shi. How Tokenization Limits Phonological Knowledge Representation in Language Models and How to Improve Them. Proceedings of the 64th Annual Meeting of the ACL (Volume 1: Long Papers), pp. 13921-13938, 2026. doi:10.18653/v1/2026.acl-long.634. https://doi.org/10.18653/v1/2026.acl-long.634
- Woohyun Cho et al. MAVL: A Multilingual Audio-Video Lyrics Dataset for Animated Song Translation. arXiv:2505.18614, 2025. URL https://arxiv.org/abs/2505.18614. https://arxiv.org/abs/2505.18614
- Rob Goedemans and Harry van der Hulst. Fixed Stress Locations. The World Atlas of Language Structures Online (Dryer and Haspelmath, eds.), chapter 14, 2013. URL https://wals.info/chapter/14. https://wals.info/chapter/14
- Matthew S. Dryer. Prefixing vs. Suffixing in Inflectional Morphology. The World Atlas of Language Structures Online (Dryer and Haspelmath, eds.), chapter 26, 2013. URL https://wals.info/chapter/26. https://wals.info/chapter/26
- Aleksandar Petrov et al. Language Model Tokenizers Introduce Unfairness Between Languages. arXiv:2305.15425, 2023. URL https://arxiv.org/abs/2305.15425. https://arxiv.org/abs/2305.15425
- Jonas Belouadi and Steffen Eger. ByGPT5: End-to-End Style-conditioned Poetry Generation with Token-free Language Models. arXiv:2212.10474, 2022. URL https://arxiv.org/abs/2212.10474. https://arxiv.org/abs/2212.10474
- Guan-Ming Chiu, Chiao-Chih Cheng, and Kuan-Wei Lee. IPA-Verified Singable Lyrics Translation with LLM Agents. Findings of the Association for Computational Linguistics: EMNLP 2026, pp. 24826-24841, 2026. doi:10.18653/2026.findings-emnlp.1174. https://doi.org/10.18653/2026.findings-emnlp.1174
- Ashima Suvarna, Harshita Khandelwal, and Nanyun Peng. PhonologyBench: Evaluating Phonological Skills of Large Language Models. arXiv:2404.02456, 2024. URL https://arxiv.org/abs/2404.02456. https://arxiv.org/abs/2404.02456
- Songyan Zhao et al. REFFLY: Melody-Constrained Lyrics Editing Model. arXiv:2409.00292, 2024. URL https://arxiv.org/abs/2409.00292. https://arxiv.org/abs/2409.00292
- Alexandre Défossez et al. Moshi: a speech-text foundation model for real-time dialogue. arXiv:2410.00037, 2024. URL https://arxiv.org/abs/2410.00037. https://arxiv.org/abs/2410.00037
- Hanze Liu, Yusuke Sakai, and Taro Watanabe. Towards Singable Lyrics Translation Using Large Language Models. Proceedings of the 19th Conference of the European Chapter of the ACL (Volume 4: Student Research Workshop), pp. 544-554, 2026. doi:10.18653/v1/2026.eacl-srw.42. https://doi.org/10.18653/v1/2026.eacl-srw.42
- Michal Chudoba and Rudolf Rosa. GPT Czech Poet: Generation of Czech Poetic Strophes with Language Models. arXiv:2407.12790, 2024. URL https://arxiv.org/abs/2407.12790. https://arxiv.org/abs/2407.12790

</details>

## Tacit knowledge reaches AI only through its holders’ time

*Source of the limit: structural.*

Which supplier can be trusted, what a customer meant last time: much of this is never written down, and some of it cannot be, because people know more than they can say.
Much trust and business is built in rooms, through tone and pauses that no record keeps.
Logs and sensors capture part of it.
The rest reaches an AI only if someone writes it down, which takes the time of exactly the people who hold it.
Here it is the knowledge of a whole team, not of a single request.
This entry covers knowledge that was never written, not what stops when the written process is automated or the choice among what is written.

**Example.** When the United States had to make Fogbank, a secret material for a nuclear warhead, again around 2000, it found that it had kept few records of how it was made in the 1980s and that almost all the staff who knew had retired or left.
Problems in making it again contributed to \$69 million in cost overruns and delayed the programme by at least a year ([U.S. Government Accountability Office, 2009](https://www.gao.gov/assets/a286696.html)).

Writing about a practice does not hand it over either.
More than 300 books and thousands of articles have been written about Toyota, yet for years many car makers had great difficulty imitating its practices.
Gibbons and Henderson trace such failures to practices that cannot be specified in advance, such as asking line workers to become “active problem solvers” without being able to say which problems they will find or how to solve them ([Gibbons and Henderson, 2011](https://doi.org/10.1287/orsc.1110.0715)).

**Tests: what would show the limit giving way**

- **4.4a** · untested · checked 2026-12 — † AI-led interviews capture the tacit knowledge of experts so well that an AI using the transcripts performs the experts’ task, such as supplier choice or troubleshooting, as well as the experts. The interviews should take less expert time than writing the knowledge down.
- **4.4b** · untested · checked 2026-12 — In live meetings and negotiations, multimodal agents read tone, pauses and mood well enough that human participants rate their reading as accurate as a skilled human participant’s, and they build trust at a comparable rate. Trust could be measured by repeat business or agreement rates.

**Research so far.** AI can draw out what people have not written down, such as their reasons and views, but only by taking their time.
AI-led qualitative interviews were graded by trained sociologists as “approaching the performance of human experts”, and respondents wrote 142% more words than in open text fields ([Geiecke and Jaravel, 2025](https://conference.nber.org/conf_papers/f221279.pdf)).
That is evidence that elicitation can scale.
Each interview still takes the respondent’s time, which is the point of the entry.
In business use, an analysis of API traffic concludes that “context constrains sophisticated use”.
For some firms, the costly investment in eliciting contextual information may be the bottleneck for adoption ([Appel et al., 2025](https://arxiv.org/abs/2511.15080)).
For the room, speech-native models are designed to keep emotion and non-speech sounds, though this has not been measured ([Défossez et al., 2024](https://arxiv.org/abs/2410.00037)).
No benchmark was found that tests how well AI reads a meeting, or builds trust there, against human participants.
The second criterion is therefore unmeasured.

<details><summary>References (5)</summary>

- U.S. Government Accountability Office. Nuclear Weapons: NNSA and DOD Need to More Effectively Manage the Stockpile Life Extension Program (GAO-09-385). https://www.gao.gov/assets/a286696.html, 2009. https://www.gao.gov/assets/a286696.html
- Robert S. Gibbons and Rebecca Marta Henderson. Relational Contracts and Organizational Capabilities. Organization Science, 2011. doi:10.1287/orsc.1110.0715. https://doi.org/10.1287/orsc.1110.0715
- Geiecke and Jaravel. Conversations at Scale: Robust AI-led Interviews. https://conference.nber.org/conf\_papers/f221279.pdf, 2025. https://conference.nber.org/conf_papers/f221279.pdf
- Ruth Appel et al. Anthropic Economic Index report: Uneven geographic and enterprise AI adoption. arXiv:2511.15080, 2025. URL https://arxiv.org/abs/2511.15080. https://arxiv.org/abs/2511.15080
- Alexandre Défossez et al. Moshi: a speech-text foundation model for real-time dialogue. arXiv:2410.00037, 2024. URL https://arxiv.org/abs/2410.00037. https://arxiv.org/abs/2410.00037

</details>

## Some data cannot be shared

*Source of the limit: institutional.*

Privacy law, trade secrets, confidentiality agreements and rules against exchanging information with rivals keep much of a firm’s information away from outside models.
Models run inside the firm, or trained without moving the data, can use some of it, but someone inside must then prepare the data, adapt and check the model, and answer for its use.
Where neither is possible, the work that needs the data stays with the people allowed to see it.

**Example.** In 2023 Samsung found that staff had put confidential company material, including source code, into ChatGPT, and temporarily banned generative AI on company devices while it built an in-house tool for its own staff ([Moore, 2023](https://www.techradar.com/news/samsung-bans-chatgpt-use-after-employee-leak)).

Hospitals meet the same limit.
Under an agreement from September 2015, the Royal Free London NHS Foundation Trust let DeepMind process about 1.6 million partial patient records, not pseudonymised, to test Streams, an app for detecting acute kidney injury ([Information Commissioner's Office, 2017](https://ico.org.uk/media/action-weve-taken/undertakings/2014353/undertaking-cover-letter-revised-04072017-to-first-person.pdf)).
In 2017 the Information Commissioner found that patients would not reasonably have expected their data to go to a third party to test a new app, that processing so many records was not necessary and proportionate, and that the processing did not fully comply with data protection law, and asked the trust to sign an undertaking ([Information Commissioner's Office, 2017](https://ico.org.uk/media/action-weve-taken/undertakings/2014353/undertaking-cover-letter-revised-04072017-to-first-person.pdf)).
Data the trust held for patients’ care could reach an outside developer only on terms the law allowed, and the trust had to answer for them.

**Tests: what would show the limit giving way**

- **4.5a** · not met · checked 2026-12 — † Models trained with formal privacy guarantees, such as differential privacy (a bound on how much any one record can change the model; a smaller *ε* is stricter) with *ε* *≤* 2, or federated across firms, perform within 2 points of non-private models of the same size and vintage on standard and domain benchmarks. *Evidence:* VaultGemma (*ε ≤ 2*) scored 11.24 against 39.75 for the non-private Gemma3 1B on TriviaQA and 26.45 against 38.31 on ARC-C, gaps of about 12–29 points against the 2 allowed ([Sinha et al., 2025](https://arxiv.org/abs/2510.15001)).
- **4.5b** · untested · checked 2026-12 — In regulated sectors, AI tasks that need confidential data run from start to finish with no insider who prepares the data, adapts the model or answers for its use, and regulators accept them.

**Research so far.** Private training works, but at a large cost in capability.
VaultGemma, a 1-billion-parameter model trained from scratch with sequence-level differential privacy (*ε* *≤* 2.0), performs about like non-private models of five years earlier ([Sinha et al., 2025](https://arxiv.org/abs/2510.15001)).
On TriviaQA it scores 11.24, against 39.75 for the non-private Gemma3 1B, and on ARC-C 26.45 against 38.31 ([Sinha et al., 2025](https://arxiv.org/abs/2510.15001)).
Federated learning can bring models to data that cannot be moved ([Kairouz et al., 2019](https://arxiv.org/abs/1912.04977)), but it still needs the data holder to prepare the data and answer for its use.
The answer firms most often choose is neither: they run a model inside their own cloud or premises under confidentiality contracts, as Samsung did in the example.
The inside work that needs is set up once for a firm and a system, not repeated for each case, so where a model can run inside the firm this limit is small, and that tells against the entry.
The first criterion is far from met.
The second is a matter of law as much as of capability.

<details><summary>References (4)</summary>

- Moore. Samsung bans ChatGPT use after employee leak. https://www.techradar.com/news/samsung-bans-chatgpt-use-after-employee-leak, 2023. https://www.techradar.com/news/samsung-bans-chatgpt-use-after-employee-leak
- Information Commissioner's Office. Royal Free: provision of patient data to DeepMind (RFA0627721), letter to the Royal Free London NHS Foundation Trust. https://ico.org.uk/media/action-weve-taken/undertakings/2014353/undertaking-cover-letter-revised-04072017-to-first-person.pdf, 2017. URL https://ico.org.uk/media/action-weve-taken/undertakings/2014353/undertaking-cover-letter-revised-04072017-to-first-person.pdf. https://ico.org.uk/media/action-weve-taken/undertakings/2014353/undertaking-cover-letter-revised-04072017-to-first-person.pdf
- Amer Sinha et al. VaultGemma: A Differentially Private Gemma Model. arXiv:2510.15001, 2025. URL https://arxiv.org/abs/2510.15001. https://arxiv.org/abs/2510.15001
- Peter Kairouz et al. Advances and Open Problems in Federated Learning. arXiv:1912.04977, 2019. URL https://arxiv.org/abs/1912.04977. https://arxiv.org/abs/1912.04977

</details>

## Someone must choose what the model sees

*Source of the limit: structural.*

A model sees only what is put before it at each step, and today it uses long inputs less reliably than short ones†: facts in the middle of a long input are often missed.
So someone, or something, has to choose what the model sees at the moment of decision.
A retrieval system can choose by similarity, but choosing by relevance means knowing what the decision is for.
Larger windows ease the limit of size, not the limit of relevance.
This entry covers written knowledge that must be selected, not knowledge that was never written.

**Example.** When the document holding the answer was placed in the middle of 20 retrieved documents, GPT-3.5-Turbo answered worse than when it was given no documents at all.
Giving it more than 20 documents hardly helped ([Liu et al., 2023](https://arxiv.org/abs/2307.03172)).

Choosing by relevance is harder than choosing by size.
The leading retriever on a standard benchmark scored 59.0 there but 18.3 on real questions from sites such as StackExchange, where the useful documents were those an expert answer had cited and could be found only by reasoning about what the question needed, not by matching its words ([Su et al., 2024](https://arxiv.org/abs/2407.12883)).

**Tests: what would show the limit giving way**

- **4.6a** · not met · checked 2026-12 — † Size: on non-literal long-context tests such as NoLiMa, models keep at least 90% of their short-context score at 128,000 tokens and more, and their effective context equals the claimed one. *Evidence:* On NoLiMa, GPT-4o fell from 99.3% to 69.7% already at 32,000 tokens, about 70% of its short-context score against the 90% required ([Modarressi et al., 2025](https://arxiv.org/abs/2502.05167)); of models claiming at least 32,000 tokens, only half held up at that length ([Hsieh et al., 2024](https://arxiv.org/abs/2404.06654)); and a 2026 benchmark of 46 models still found effective context shorter than claimed, though its top model was nearly length-insensitive on natural documents ([Chen et al., 2026](https://arxiv.org/abs/2601.02872)).
- **4.6b** · not met · checked 2026-12 — † Relevance: on reasoning-intensive retrieval, where relevance depends on the need and not on surface similarity, retrievers reach the scores they reach on ordinary retrieval (about 0.6 nDCG@10, a standard score from 0 to 1 for the quality of the top ten results). Context compacted for one question still serves the questions that come later, better than random deletion. *Evidence:* On BRIGHT the leading retriever scored 18.3 nDCG@10 against 59.0 on a standard benchmark ([Su et al., 2024](https://arxiv.org/abs/2407.12883)), and the best 2026 pipeline reached 46.8, still short of about 0.6 ([Sun et al., 2025](https://arxiv.org/abs/2508.07995)); compacted context served later questions no better than random deletion on text corpora ([Yao et al., 2026](https://arxiv.org/abs/2610.27301)).
- **4.6c** · untested · checked 2026-12 — † Over a realistic sample of firm tasks, the share of tasks that fail for lack of context falls below 5% without people curating the context. Business deployment reports would show this as context no longer constraining use.

**Research so far.** Size is improving but not solved.
Of models claiming at least 32,000 tokens, only half held up at 32,000 ([Hsieh et al., 2024](https://arxiv.org/abs/2404.06654)).
When the answer is not a literal match, 11 models fell below half their short-context score at 32,000 tokens, and GPT-4o fell from 99.3% to 69.7% ([Modarressi et al., 2025](https://arxiv.org/abs/2502.05167)).
On realistic long tasks, the best model answering directly scored 50.1%, against 53.7% for experts with 15 minutes; a reasoning model reached 57.7% ([Bai et al., 2024](https://arxiv.org/abs/2412.15204)).
A 2026 benchmark of 46 models still found effective context shorter than claimed ([Chen et al., 2026](https://arxiv.org/abs/2601.02872)).

Relevance is the structural half, and the evidence supports it.
On the benchmark of the example, reasoning about the query added up to 12.2 points ([Su et al., 2024](https://arxiv.org/abs/2407.12883)).
By 2026 a pipeline that rewrites queries with a language model and reranks the results reached 46.8, and 31.9 on the original queries, still well short of the standard-benchmark level ([Sun et al., 2025](https://arxiv.org/abs/2508.07995)).
When agents kept the sentences needed for the question at hand, the result served later questions no better than random deletion on text corpora.
On recorded agent trajectories it did better, by about 22 points, but stayed far below the full context ([Yao et al., 2026](https://arxiv.org/abs/2610.27301)).
What matters later depends on ends not yet known, so choosing context means knowing what the work is for.
On the third criterion, an analysis of business API traffic concludes that “context constrains sophisticated use” ([Appel et al., 2025](https://arxiv.org/abs/2511.15080)), but no study counts the share of firm tasks that fail for lack of context, so it is untested.

<details><summary>References (9)</summary>

- Nelson F. Liu et al. Lost in the Middle: How Language Models Use Long Contexts. arXiv:2307.03172, 2023. URL https://arxiv.org/abs/2307.03172. https://arxiv.org/abs/2307.03172
- Hongjin Su et al. BRIGHT: A Realistic and Challenging Benchmark for Reasoning-Intensive Retrieval. arXiv:2407.12883, 2024. URL https://arxiv.org/abs/2407.12883. https://arxiv.org/abs/2407.12883
- Ali Modarressi et al. NoLiMa: Long-Context Evaluation Beyond Literal Matching. arXiv:2502.05167, 2025. URL https://arxiv.org/abs/2502.05167. https://arxiv.org/abs/2502.05167
- Cheng-Ping Hsieh et al. RULER: What's the Real Context Size of Your Long-Context Language Models? arXiv:2404.06654, 2024. URL https://arxiv.org/abs/2404.06654. https://arxiv.org/abs/2404.06654
- Ziyang Chen et al. LongBench Pro: A More Realistic and Comprehensive Bilingual Long-Context Evaluation Benchmark. arXiv:2601.02872, 2026. URL https://arxiv.org/abs/2601.02872. https://arxiv.org/abs/2601.02872
- Duolin Sun et al. DIVER: A Multi-Stage Approach for Reasoning-intensive Information Retrieval. arXiv:2508.07995, 2025. URL https://arxiv.org/abs/2508.07995. https://arxiv.org/abs/2508.07995
- Junwei Yao et al. Evaluating Context Compaction on the Questions That Come Later. arXiv:2610.27301, 2026. URL https://arxiv.org/abs/2610.27301. https://arxiv.org/abs/2610.27301
- Yushi Bai et al. LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks. arXiv:2412.15204, 2024. URL https://arxiv.org/abs/2412.15204. https://arxiv.org/abs/2412.15204
- Ruth Appel et al. Anthropic Economic Index report: Uneven geographic and enterprise AI adoption. arXiv:2511.15080, 2025. URL https://arxiv.org/abs/2511.15080. https://arxiv.org/abs/2511.15080

</details>

## Where the chapter stands

The gaps are well measured where benchmarks exist: on low-resource varieties of language, on sound, and on long inputs, where facts in the middle are often missed.
What is missing is a human baseline for local, tacit and unshared knowledge.
The structural point stands either way: someone must decide what reaches the model.

## Where the ideas come from

That knowledge is dispersed and local is Hayek’s classic point ([von Hayek, 2009](https://doi.org/10.1017/cbo9780511817410.007)), and tacit knowledge is Polanyi’s ([Autor, 2014](https://www.nber.org/papers/w20485)).
Much trade between firms rests on informal relationships rather than written contracts ([Macaulay, 1963](https://doi.org/10.2307/2090458); [Baker et al., 2002](https://doi.org/10.1162/003355302753399445); [Gibbons and Henderson, 2011](https://doi.org/10.1287/orsc.1110.0715)).
Among mathematicians, specialisation pays more in fast-moving fields ([Teodoridis et al., 2018](https://doi.org/10.1177/0001839218793384)).
In a model of jagged capability, scaling raises average quality without removing the jaggedness, so its reliability must be learned locally ([Gans, 2026](https://arxiv.org/abs/2601.07573)).
The strongest counter-evidence comes from general models fed local data, such as foundation models for tabular data that adapt to drift in context ([Helli et al., 2024](https://arxiv.org/abs/2411.10634)).
In that case the advantage moves to whoever owns the fresh local flow, which limits generality rather than AI.

On language, a language model is a model of one variety of a language, and change over time and adaptation to a domain are mismatches between varieties ([Grieve et al., 2025](https://doi.org/10.3389/frai.2024.1472411)).
Performance gaps on dialects are documented, though some are small ([Ziems et al., 2022](https://arxiv.org/abs/2204.03031); [Lin et al., 2024](https://arxiv.org/abs/2410.11005); [Gupta et al., 2025](https://arxiv.org/abs/2504.07100)), and alignment training can hide dialect bias rather than remove it ([Hofmann et al., 2024](https://doi.org/10.1038/s41586-024-07856-5)).
Firms develop their own codes ([Wernerfelt, 2004](https://doi.org/10.1111/j.1430-9134.2004.00019.x)).
AI assistance homogenises ideas and style ([Doshi and Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290); [Anderson et al., 2024](https://arxiv.org/abs/2402.01536)), and this has been modelled as linguistic monoculture ([Thejaswi et al., 2026](https://arxiv.org/abs/2607.27134)).
Whether people deliberately diverge from AI style is little studied: corpus data hint at it, and in one experiment people asked to sound human could keep diverging, though mostly by simplifying their vocabulary ([Mezeklieva, 2026](https://eprints.illc.uva.nl/id/document/13805)).
On sound, models see tokens rather than letters and struggle with tasks that manipulate characters ([Edman et al., 2024](https://arxiv.org/abs/2409.15452)), and they lag far behind people at counting syllables and rhyming ([Suvarna et al., 2024](https://arxiv.org/abs/2404.02456)).
Token-free models rhyme better than models built on word pieces, though on metre all models score about the same ([Belouadi and Eger, 2022](https://arxiv.org/abs/2212.10474)), lyric translation constrained for singability raises singability ([Ou et al., 2023](https://arxiv.org/abs/2305.16816)), and speech models model prosody directly ([Défossez et al., 2024](https://arxiv.org/abs/2410.00037)).

That expertise needs a valid environment with timely feedback is established ([Kahneman and Klein, 2009](https://doi.org/10.1037/a0016755); [Hogarth et al., 2015](https://doi.org/10.1177/0963721415591878)).
Experts often decide by recognising a situation and simulating one course of action ([Klein, 1998](https://openlibrary.org/isbn/9780262611466)).
That bodily signals warn people of bad options before they can say why ([Bechara et al., 1997](https://doi.org/10.1126/science.275.5304.1293)) is contested: participants may know more than first thought ([Maia and McClelland, 2004](https://doi.org/10.1073/pnas.0406666101); [Dunn et al., 2005](https://doi.org/10.1016/j.neubiorev.2005.07.001)).
Fast, wordless pattern recognition is also what neural networks do well, so what is specific to people is the niche repetitions it is learned from.

Federated and private learning can bring outside models to data that cannot be shared ([Kairouz et al., 2019](https://arxiv.org/abs/1912.04977)), which weakens the entry on unshared data, though not the entries on tacit knowledge and late feedback.

The labour-market evidence fits this chapter: early-career employment grew more slowly in occupations that rely on written-down knowledge, while experienced workers in jobs learned through practice grew faster; the authors call this descriptive, and the first gradient fades once education is controlled for ([Brynjolfsson et al., 2025](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine)).

Models use long inputs less reliably than short ones ([Liu et al., 2023](https://arxiv.org/abs/2307.03172)).

<details><summary>References (32)</summary>

- Friedrich August von Hayek. The use of knowledge in society. Cambridge University Press eBooks, 2009. doi:10.1017/cbo9780511817410.007. https://doi.org/10.1017/cbo9780511817410.007
- David Autor. Polanyi's Paradox and the Shape of Employment Growth. Technical Report w20485, National Bureau of Economic Research, 2014. URL https://www.nber.org/papers/w20485. https://www.nber.org/papers/w20485
- Stewart Macaulay. Non-Contractual Relations in Business: A Preliminary Study. American Sociological Review, 1963. doi:10.2307/2090458. https://doi.org/10.2307/2090458
- George Pierce Baker, Robert S. Gibbons, and Kevin J. Murphy. Relational Contracts and the Theory of the Firm. The Quarterly Journal of Economics, 2002. doi:10.1162/003355302753399445. https://doi.org/10.1162/003355302753399445
- Robert S. Gibbons and Rebecca Marta Henderson. Relational Contracts and Organizational Capabilities. Organization Science, 2011. doi:10.1287/orsc.1110.0715. https://doi.org/10.1287/orsc.1110.0715
- Florenta Teodoridis, Michael Alexandre Bikard, and Keyvan Vakili. Creativity at the Knowledge Frontier: The Impact of Specialization in Fast- and Slow-paced Domains. Administrative Science Quarterly, 2018. doi:10.1177/0001839218793384. https://doi.org/10.1177/0001839218793384
- Joshua Gans. A Model of Artificial Jagged Intelligence. arXiv:2601.07573, 2026. URL https://arxiv.org/abs/2601.07573. https://arxiv.org/abs/2601.07573
- Kai Helli et al. Drift-Resilient TabPFN: In-Context Learning Temporal Distribution Shifts on Tabular Data. arXiv:2411.10634, 2024. URL https://arxiv.org/abs/2411.10634. https://arxiv.org/abs/2411.10634
- Jack Grieve et al. The sociolinguistic foundations of language modeling. Frontiers in Artificial Intelligence, 2025. doi:10.3389/frai.2024.1472411. https://doi.org/10.3389/frai.2024.1472411
- Caleb Ziems et al. VALUE: Understanding Dialect Disparity in NLU. arXiv:2204.03031, 2022. URL https://arxiv.org/abs/2204.03031. https://arxiv.org/abs/2204.03031
- Fangru Lin et al. Assessing Dialect Fairness and Robustness of Large Language Models in Reasoning Tasks. arXiv:2410.11005, 2024. URL https://arxiv.org/abs/2410.11005. https://arxiv.org/abs/2410.11005
- Abhay Gupta et al. EnDive: A Cross-Dialect Benchmark for Fairness and Performance in Large Language Models. arXiv:2504.07100, 2025. URL https://arxiv.org/abs/2504.07100. https://arxiv.org/abs/2504.07100
- Valentin Hofmann et al. AI generates covertly racist decisions about people based on their dialect. Nature, 2024. doi:10.1038/s41586-024-07856-5. https://doi.org/10.1038/s41586-024-07856-5
- Birger Wernerfelt. Organizational Languages. Journal of Economics & Management Strategy, 2004. doi:10.1111/j.1430-9134.2004.00019.x. https://doi.org/10.1111/j.1430-9134.2004.00019.x
- Anil Rajnikant Doshi and Oliver P. Hauser. Generative AI enhances individual creativity but reduces the collective diversity of novel content. Science Advances, 2024. doi:10.1126/sciadv.adn5290. https://doi.org/10.1126/sciadv.adn5290
- Barrett R. Anderson, Jash Hemant Shah, and Max Kreminski. Homogenization Effects of Large Language Models on Human Creative Ideation. arXiv:2402.01536, 2024. URL https://arxiv.org/abs/2402.01536. https://arxiv.org/abs/2402.01536
- Suhas Thejaswi, Juhi Kulshreshta, and Lutz Oettershagen. Linguistic Monoculture in LLM-Assisted Language Use. arXiv:2607.27134, 2026. URL https://arxiv.org/abs/2607.27134. https://arxiv.org/abs/2607.27134
- Mezeklieva. Machine Speech, Human Speech. https://eprints.illc.uva.nl/id/document/13805, 2026. URL https://eprints.illc.uva.nl/id/document/13805. MSc thesis, Institute for Logic, Language and Computation, University of Amsterdam. https://eprints.illc.uva.nl/id/document/13805
- Lukas Edman, Helmut Schmid, and Alexander Fraser. CUTE: Measuring LLMs' Understanding of Their Tokens. arXiv:2409.15452, 2024. URL https://arxiv.org/abs/2409.15452. https://arxiv.org/abs/2409.15452
- Ashima Suvarna, Harshita Khandelwal, and Nanyun Peng. PhonologyBench: Evaluating Phonological Skills of Large Language Models. arXiv:2404.02456, 2024. URL https://arxiv.org/abs/2404.02456. https://arxiv.org/abs/2404.02456
- Jonas Belouadi and Steffen Eger. ByGPT5: End-to-End Style-conditioned Poetry Generation with Token-free Language Models. arXiv:2212.10474, 2022. URL https://arxiv.org/abs/2212.10474. https://arxiv.org/abs/2212.10474
- Longshen Ou et al. Songs Across Borders: Singable and Controllable Neural Lyric Translation. arXiv:2305.16816, 2023. URL https://arxiv.org/abs/2305.16816. https://arxiv.org/abs/2305.16816
- Alexandre Défossez et al. Moshi: a speech-text foundation model for real-time dialogue. arXiv:2410.00037, 2024. URL https://arxiv.org/abs/2410.00037. https://arxiv.org/abs/2410.00037
- Daniel J. Kahneman and Gary A. Klein. Conditions for intuitive expertise: A failure to disagree. American Psychologist, 2009. doi:10.1037/a0016755. https://doi.org/10.1037/a0016755
- Robin M. Hogarth, Tomás Lejarraga, and Emre Soyer. The Two Settings of Kind and Wicked Learning Environments. Current Directions in Psychological Science, 2015. doi:10.1177/0963721415591878. https://doi.org/10.1177/0963721415591878
- Gary Klein. Sources of Power: How People Make Decisions. MIT Press, 1998. URL https://openlibrary.org/isbn/9780262611466. https://openlibrary.org/isbn/9780262611466
- Antoine Bechara et al. Deciding Advantageously Before Knowing the Advantageous Strategy. Science, 1997. doi:10.1126/science.275.5304.1293. https://doi.org/10.1126/science.275.5304.1293
- Tiago V. Maia and James L. McClelland. A reexamination of the evidence for the somatic marker hypothesis: What participants really know in the Iowa gambling task. Proceedings of the National Academy of Sciences, 2004. doi:10.1073/pnas.0406666101. https://doi.org/10.1073/pnas.0406666101
- Barnaby D. Dunn, Tim Dalgleish, and Andrew David Lawrence. The somatic marker hypothesis: A critical evaluation. Neuroscience & Biobehavioral Reviews, 2005. doi:10.1016/j.neubiorev.2005.07.001. https://doi.org/10.1016/j.neubiorev.2005.07.001
- Peter Kairouz et al. Advances and Open Problems in Federated Learning. arXiv:1912.04977, 2019. URL https://arxiv.org/abs/1912.04977. https://arxiv.org/abs/1912.04977
- Brynjolfsson, Chandar, and Chen. Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine, 2025. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine
- Nelson F. Liu et al. Lost in the Middle: How Language Models Use Long Contexts. arXiv:2307.03172, 2023. URL https://arxiv.org/abs/2307.03172. https://arxiv.org/abs/2307.03172

</details>

---

[← 3. Decisions no data can settle](03-decisions-no-data-can-settle.md) · [Contents](../README.md#contents) · [5. Human work is AI's raw material →](05-human-work-is-ai-s-raw.md)
