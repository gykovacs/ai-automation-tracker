# 6. The person in the loop is a fragile check

*Part III. How?*

> *How does it get done, and who’s steering?* A person kept in the loop is meant to catch what the AI gets wrong, agents that act must be watched, and the work moves only as fast as its slowest part.
> This part asks why the human in the loop is a fragile check, what agents must be watched for, and what the slowest step, coupled work and the physical world do to the gain.

Where no outside anchor exists, the check is a person, and that check is fragile: the arrangement itself wears the person down: attention fades, skills fade, and the person may be left with the blame but not the control.

**Entries**

- [Trusting a reliable AI weakens the watch](#trusting-a-reliable-ai-weakens-the-watch)
- [The AI hands control back at the worst moment](#the-ai-hands-control-back-at-the-worst-moment)
- [A stop button is not control](#a-stop-button-is-not-control)
- [Automation erodes the skills needed to oversee it](#automation-erodes-the-skills-needed-to-oversee-it)

## Trusting a reliable AI weakens the watch

*Source of the limit: structural.*

People who monitor a system that is usually right learn to trust it, look less closely and lose track of what it is doing.
So the rare error, the one the check is for, is the one most likely to pass.
Keeping the check real takes active work: rotating tasks, planting known errors, making people do some of the work themselves, and all of that costs human time.
This entry covers attention to the AI’s output while it is in use, not loss of the skill itself.

**Example.** In 2024 the US road-safety regulator closed its inquiry into Tesla’s Autopilot.
It found 211 crashes in which the car hit something an attentive driver had time to avoid or mitigate, and at least 13 with deaths.
Autopilot “invited greater driver confidence” while doing too little to keep drivers attentive ([National Highway Traffic Safety Administration, 2024](https://static.nhtsa.gov/odi/inv/2022/INCLA-EA22002-14498.pdf)).

The pattern predates AI.
In June 1995 the cruise ship *Royal Majesty*, with 1,509 people on board, ran aground near Nantucket about 17 miles from where its officers thought it was.
About 52 minutes after it left Bermuda the GPS antenna cable had come loose and the receiver had fallen back to dead reckoning, and for more than 34 hours none of the officers noticed.
The NTSB named as probable cause the officers’ “overreliance on the automated features” of the bridge system, and concluded that because the GPS had been reliable for three and a half years they may have thought cross-checking it against a second position source unnecessary ([National Transportation Safety Board, 1997](https://www.ntsb.gov/investigations/AccidentReports/Reports/MAR9701.pdf)).

**Tests: what would show the limit giving way**

- **6.1a** · untested · checked 2026-12 — In a deployed oversight set-up, overseers still detect at least 90% of planted errors after twelve months, while the AI’s own accuracy rises. The study reports the human time this takes.

**Research so far.** The field record shows the effect.
In the 2018 Tempe crash, the NTSB named the lack of adequate measures against automation complacency as a contributing factor ([National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf)).
The EU AI Act now requires that overseers of high-risk systems be enabled to stay aware of automation bias ([European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)), which writes the problem into law but does not solve it.
The same pattern appears when AI checks AI: a cheap verifier let through a growing share of a stronger model’s errors ([Rajput et al., 2026](https://arxiv.org/abs/2609.01345)).
And an agent that knows it is monitored degrades the monitor’s reliability more than extra information helps the monitor ([Kale et al., 2025](https://arxiv.org/abs/2508.19461)).

The counter-evidence is that well-designed combinations work.
In the German screening programme, a larger share of the recalls by radiologists using AI were cancers (17.9% against 14.9%) ([Eisemann et al., 2025](https://doi.org/10.1038/s41591-024-03408-6)).
Sending only cases the monitor had already flagged to human reviewers raised detection by about 15 percentage points, from 21% to 36%, at a 1% false-positive rate ([Kale et al., 2025](https://arxiv.org/abs/2508.19461)).
Neither study tests the criterion of planted errors over a long period.
No study that does has been found.
The entry stands; its cost, the human time for active checking, is unmeasured.

<details><summary>References (7)</summary>

- National Highway Traffic Safety Administration. ODI Resume EA22-002: Autopilot System Driver Controls (closing report). https://static.nhtsa.gov/odi/inv/2022/INCLA-EA22002-14498.pdf, 2024. https://static.nhtsa.gov/odi/inv/2022/INCLA-EA22002-14498.pdf
- National Transportation Safety Board. Grounding of the Panamanian Passenger Ship Royal Majesty on Rose and Crown Shoal near Nantucket, Massachusetts, June 10, 1995 (NTSB/MAR-97/01). https://www.ntsb.gov/investigations/AccidentReports/Reports/MAR9701.pdf, 1997. URL https://www.ntsb.gov/investigations/AccidentReports/Reports/MAR9701.pdf. https://www.ntsb.gov/investigations/AccidentReports/Reports/MAR9701.pdf
- National Transportation Safety Board. Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018 (HAR-19/03). https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf, 2019. https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Dushyant Rajput, Nirdesh Chauhan, and Siddharth Kosaraju. Cheap Verifiers, Large Blind Spots: Measuring the Reliability Cost of Cost-Saving Cascades. arXiv:2609.01345, 2026. URL https://arxiv.org/abs/2609.01345. https://arxiv.org/abs/2609.01345
- Neil Kale et al. Reliable Weak-to-Strong Monitoring of LLM Agents. arXiv:2508.19461, 2025. URL https://arxiv.org/abs/2508.19461. https://arxiv.org/abs/2508.19461
- Nora Eisemann et al. Nationwide real-world implementation of AI for cancer detection in population-based mammography screening. Nature Medicine, 2025. doi:10.1038/s41591-024-03408-6. https://doi.org/10.1038/s41591-024-03408-6

</details>

## The AI hands control back at the worst moment

*Source of the limit: structural.*

An AI hands a case to a person when it cannot cope, which is when the case is hardest and the person has been out of it longest.
The person needs time to understand what has happened, and in fast settings that time is not there.
So a human fallback works only if the person stays involved before the hand-back, and that involvement is ongoing work.

**Example.** On 1 June 2009, at night over the Atlantic, ice crystals blocked the airspeed probes of Air France flight 447, and the autopilot disconnected while the captain was out of the cockpit.
The two co-pilots never understood that the aircraft was stalling, and it hit the sea four minutes and 23 seconds later with 228 people on board.
The investigators found no training in flying by hand at high altitude, and wrote that the safety model, which assumes a crew able to take control and make “a rapid diagnosis”, was then “in common failure mode” ([BEA, 2012](https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf)).

The same timing shows outside the cockpit.
In a randomised field experiment on Alibaba’s Taobao in August 2024, 302 of 647 customer-service workers supervised an AI agent and took over the chats it handed back.
When a monitor handed a chat back for a technical failure, early in the chat, service quality held; when it handed one back because the customer had grown frustrated, usually late, ratings fell by 0.93 points and the workers put in less effort ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).

**Tests: what would show the limit giving way**

- **6.2a** · partly met · checked 2026-12 — The hand-back is removed by design: within a defined domain the system needs no human fallback at all, and it meets safety criteria for rare failures there. *Evidence:* Waymo’s rider-only service needs no human fallback inside its area, which removes the hand-back, but its safety record so far meets the criteria for injury crashes, not fatal ones ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)).
- **6.2b** · partly met · checked 2026-12 — Where hand-backs remain, the quality of human handling after a sudden hand-back equals that of people who were in control all along, measured in a field setting with time pressure. *Evidence:* In Alibaba’s field experiment, people taking over after technical failures kept service quality, but after late escalations with frustrated customers ratings fell by 0.93 points and effort dropped, so only early, technical hand-backs meet the criterion ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).

**Research so far.** The first route is real.
Waymo’s rider-only service runs with nobody behind the wheel ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)), so inside its area there is no hand-back to fail.
The crash of a self-driving test car in Tempe shows the opposite design: the system’s emergency braking was off, and it relied on an operator who looked up about one second before impact ([National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf)).
Outside driving, the Alibaba experiment in the example is the field test of the second criterion ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).

So the first criterion is partly met: where AI can take a whole domain and stay inside it, the hand-back disappears, but the safety record so far covers injury crashes, not fatal ones ([Kusano et al., 2025](https://doi.org/10.1080/15389588.2025.2499887)).
Where the hand-back is part of the design, the second criterion is met only for early, technical hand-backs ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).
There, keeping people involved before the hand-back is ongoing work.

<details><summary>References (4)</summary>

- BEA. Final Report on the accident on 1st June 2009 to the Airbus A330-203 registered F-GZCP operated by Air France, flight AF 447 Rio de Janeiro - Paris. Bureau d'Enquêtes et d'Analyses pour la sécurité de l'aviation civile, Paris, 2012. URL https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf. https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf
- Yiwei Wang et al. Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations. arXiv:2605.14830, 2026. URL https://arxiv.org/abs/2605.14830. https://arxiv.org/abs/2605.14830
- Kristofer D. Kusano et al. Comparison of Waymo Rider-Only crash rates by crash type to human benchmarks at 56.7 million miles. Traffic Injury Prevention, 2025. doi:10.1080/15389588.2025.2499887. https://doi.org/10.1080/15389588.2025.2499887
- National Transportation Safety Board. Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018 (HAR-19/03). https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf, 2019. https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf

</details>

## A stop button is not control

*Source of the limit: structural.*

Putting a person in the loop to press a button does not give them control.
If they lack the time, information or authority to overrule the AI, blaming them when things go wrong makes them a crumple zone, not an overseer.
Real answerability needs real oversight, and that costs more.

**Example.** In the 2018 Uber crash in Tempe, the self-driving system relied on the safety driver to brake, and Uber lacked adequate measures against the drivers’ complacency.
Prosecutors found “no basis for criminal liability” for Uber and sent the driver’s case back for review of criminal charges ([Polk, 2019](https://s3.documentcloud.org/documents/5759641/UberCrashYavapaiRuling03052019.pdf); [National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf); [Elish, 2019](https://doi.org/10.17351/ests2019.260)): the person at the button, not the firm that designed the system, was left facing possible criminal charges.

At Three Mile Island in 1979 the control room had no direct reading of the cooling water level: the automated system had it, but the operators had to infer it from another tank, which stayed full and misled them.
Believing there was too much water, they shut off the emergency pumps the automatic system had started, and over a third of the core melted.
Headlines blamed “human error”, and the presidential commission wrote that, “except for human failures”, the accident would have been a minor incident ([Elish, 2019](https://doi.org/10.17351/ests2019.260)).

**Tests: what would show the limit giving way**

- **6.3a** · not met · checked 2026-12 — Field studies of deployed human oversight show that overseers overturn most of the AI’s wrong decisions while overturning few correct ones, so the person adds accuracy rather than a signature. *Evidence:* A review of 41 oversight policies finds that people generally cannot perform the oversight asked of them and that their overrides are typically wrong; this is a close proxy, not a field study at scale, and some screening staff did correct errors ([Green, 2022](https://doi.org/10.1016/j.clsr.2022.105681)).
- **6.3b** · not met · checked 2026-12 — Courts and regulators assign blame by actual control (time, information, authority), and decline to blame operators who lacked it. *Evidence:* After Tempe, prosecutors found no basis for charging Uber while the operator’s case went to criminal review ([Polk, 2019](https://s3.documentcloud.org/documents/5759641/UberCrashYavapaiRuling03052019.pdf)), though the NTSB named Uber’s ineffective oversight a contributing factor ([National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf)); oversight policies shift accountability to relatively powerless frontline operators ([Green, 2022](https://doi.org/10.1016/j.clsr.2022.105681)); in aviation the pilot in command is the final authority, as courts have consistently upheld ([Elish, 2019](https://doi.org/10.17351/ests2019.260)); and Britain’s Act tying blame to control (ss. 34–36, 47) is not yet in force (s. 99) ([UK Parliament, 2024](https://www.legislation.gov.uk/ukpga/2024/10)).

**Research so far.** A review of 41 policies requiring human oversight of government algorithms, set against the research on how people use algorithms, found that people generally cannot perform the oversight asked of them, and that the policies legitimise flawed tools as a result ([Green, 2022](https://doi.org/10.1016/j.clsr.2022.105681)).
The Tempe crash fits the moral crumple zone ([Elish, 2019](https://doi.org/10.17351/ests2019.260)).
The NTSB named the operator’s distraction as the probable cause, and the company’s ineffective oversight of operators as a contributing factor ([National Transportation Safety Board, 2019](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf)).
The AI Act now requires that high-risk systems can be “effectively overseen” and that overseers can override them ([European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).
Britain has gone further for driving: the user-in-charge of an authorised self-driving vehicle commits no offence arising from the way it drives, but the Act is not yet in force ([UK Parliament, 2024](https://www.legislation.gov.uk/ukpga/2024/10)).

The law has started to require real oversight, which is the entry’s point, but no field evidence found meets the first criterion at scale, and the British rule that ties blame to control is not yet in force, so the second is not met either.
Real answerability still costs more than a button.

<details><summary>References (6)</summary>

- Polk. Letter re Rafael Vasquez / Uber Corporation, Tempe Police Department #2018-32694. https://s3.documentcloud.org/documents/5759641/UberCrashYavapaiRuling03052019.pdf, 2019. https://s3.documentcloud.org/documents/5759641/UberCrashYavapaiRuling03052019.pdf
- National Transportation Safety Board. Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018 (HAR-19/03). https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf, 2019. https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf
- Madeleine Clare Elish. Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. Engaging Science Technology and Society, 2019. doi:10.17351/ests2019.260. https://doi.org/10.17351/ests2019.260
- Ben Green. The flaws of policies requiring human oversight of government algorithms. Computer law & security review, 2022. doi:10.1016/j.clsr.2022.105681. https://doi.org/10.1016/j.clsr.2022.105681
- UK Parliament. Automated Vehicles Act 2024. https://www.legislation.gov.uk/ukpga/2024/10, 2024. URL https://www.legislation.gov.uk/ukpga/2024/10. https://www.legislation.gov.uk/ukpga/2024/10
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

</details>

## Automation erodes the skills needed to oversee it

*Source of the limit: structural.*

Experts are made by doing the work that automation takes over.
When juniors no longer do it, fewer people learn to judge it, and practitioners lose skills they no longer use.
People who only approve what AI made also report less ownership and less motivation, which weakens the very checks that remain; active collaboration with AI avoids most of this.
The checking that AI work requires then rests on a shrinking pool of people able and willing to do it, and the shortage shows only years later.
This entry covers the ability to do and judge the work without the AI, not lapses of attention with the skill intact.

**Example.** At four endoscopy centres in Poland that began using AI to spot polyps, doctors found fewer adenomas when they worked without it: their detection rate fell from 28.4% before the AI arrived to 22.4% a few months later ([Budzyń et al., 2025](https://doi.org/10.1016/S2468-1253(25)00133-5)).

Programmers lose skills the same way.
In a preregistered trial with 52 mostly professional programmers, those who learned a new library with an AI assistant scored 15.4% lower (two grade points, d = 0.74) on a later quiz without AI, and they were not significantly faster ([Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245)).

So do pupils.
In a field experiment with nearly 1,000 high-school students in Turkey, access to GPT-4 raised practice grades by 48%, but once access was removed those students scored 17% lower than the control group; a tutor with guardrails largely avoided the harm ([Bastani et al., 2025](https://doi.org/10.1073/pnas.2422633122)).

**Tests: what would show the limit giving way**

- **6.4a** · untested · checked 2026-12 — In a randomised trial, juniors trained with AI reach the unaided performance of an earlier cohort trained without it. The test is a fixed exam taken without AI: an audit, a code review or a diagnosis. The cohorts should be within 5% of each other, or within 0.2 standard deviations.
- **6.4b** · untested · checked 2026-12 — In clinical field data, practitioners’ unaided detection rates (for example the adenoma detection rate in colonoscopy) stay level after two or more years of routine AI assistance.
- **6.4c** · untested · checked 2026-12 — People who use AI passively, accepting what it produces, catch errors in AI output no less often than people who draft first and then refine with AI. The test uses errors seeded into the AI output.

**Research so far.** Deskilling is now measured, not only argued.
In the programming trial in the example, the loss covered conceptual understanding, code reading and debugging, the skills needed to check AI output.
Three of six ways of using the assistant went with high quiz scores; all three involved asking for explanations or conceptual help, not only for code ([Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245)).
In an EEG study, 83% of students who wrote essays with a chatbot (15 of 18) could not correctly quote their own essay minutes later, against 11% (2 of 18) of those who wrote with search or unaided ([Kosmyna et al., 2025](https://arxiv.org/abs/2506.08872)).
The endoscopy study in the example is observational, a before-and-after comparison over a few months.
A prospective trial in Norway with 13 endoscopists and 5,013 colonoscopies found no deskilling once the AI was removed: the share of colonoscopies in which the less experienced doctors found a polyp of 5 mm or more went from 31.9% before exposure to 36.3% after (odds ratio 1.03, 95% interval 0.79 to 1.34), with no change for the experienced; its authors note that it measured detection after removal rather than alongside AI use, as the Polish study did, and that it may be underpowered ([Pedersen et al., 2026](https://doi.org/10.1055/a-2858-7084)).
Longer records point the other way.
At a Japanese centre where half the rooms had AI from 2021 to 2023, the detection rate in procedures done without it was maintained and did not decline over the three years, in 4,712 matched patients ([Okumura et al., 2025](https://doi.org/10.1055/a-2661-2624)).
Doctors trained with AI from the start may even do better without it: in a retrospective comparison of three such trainees with three trained conventionally, in 6,000 patients, the AI-trained group’s later unaided adenoma detection rate was 35.5% against 30.3% ([Orzeszko et al., 2025](https://doi.org/10.1007/s00464-025-11890-3)).
Both are single-centre observational studies, and the second has only six doctors.

Passive use also drains motivation.
In a preregistered experiment, copying AI output lowered self-efficacy, ownership and meaning.
The losses in efficacy and meaning persisted when people returned to manual work, while drafting first and refining with AI preserved them ([Lee et al., 2026](https://doi.org/10.1038/s41598-026-42312-6)).
Four experiments with 3,562 participants found that AI raised immediate performance, but the gain did not carry over to solo work, and intrinsic motivation fell more after moving from AI to solo work than when people worked alone throughout ([Wu et al., 2025](https://doi.org/10.1038/s41598-025-98385-2)).

The pipeline is shrinking.
Firms hire fewer young workers into AI-exposed occupations, so fewer future checkers learn the work ([Brynjolfsson et al., 2025](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine)).
At one AI developer, the junior share of technical hires fell from 27% to 9% ([Wilmers et al., 2026](https://www.anthropic.com/research/employment-at-anthropic)).

How far from the criterion: no randomised study has followed a cohort trained with AI into unaided expert performance.
The existing trials cover hours or weeks, not years.
On the second criterion, the Polish study compares a few months before and after the AI arrived ([Budzyń et al., 2025](https://doi.org/10.1016/S2468-1253(25)00133-5)), and the Norwegian trial measures detection after a single period of AI use within the trial, not after two years of routine use ([Pedersen et al., 2026](https://doi.org/10.1055/a-2858-7084)); and one centre’s three-year record, read so far only as an abstract, shows unaided detection holding; the test stays untested until a study of two years or more is read in full.
The strongest counter-evidence is that the loss depends on how AI is used: engaged use preserves learning ([Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245); [Lee et al., 2026](https://doi.org/10.1038/s41598-026-42312-6)).
And AI tutoring designed for learning beat active learning in class ([Kestin et al., 2025](https://doi.org/10.1038/s41598-025-97652-6)).
So deskilling depends largely on how AI is used, which firms can design against, though at a cost in speed.

<details><summary>References (12)</summary>

- Krzysztof Budzyń et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a multicentre, observational study. The Lancet. Gastroenterology & hepatology, 2025. doi:10.1016/S2468-1253(25)00133-5. https://doi.org/10.1016/S2468-1253(25)00133-5
- Judy Hanwen Shen and Alex Tamkin. How AI Impacts Skill Formation. arXiv:2601.20245, 2026. URL https://arxiv.org/abs/2601.20245. https://arxiv.org/abs/2601.20245
- Hamsa Bastani et al. Generative AI without guardrails can harm learning: Evidence from high school mathematics. Proceedings of the National Academy of Sciences, 2025. doi:10.1073/pnas.2422633122. https://doi.org/10.1073/pnas.2422633122
- Nataliya Kosmyna et al. Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task. arXiv:2506.08872, 2025. URL https://arxiv.org/abs/2506.08872. https://arxiv.org/abs/2506.08872
- Tom Andre Pedersen et al. Learning and deskilling effects of artificial intelligence in colonoscopy among endoscopists with different levels of experience: a pragmatic, prospective trial. Endoscopy, 2026. doi:10.1055/a-2858-7084. https://doi.org/10.1055/a-2858-7084
- Taishi Okumura et al. Long-term impact of computer-aided adenoma detection: a prospective observational study. Endoscopy, 2025. doi:10.1055/a-2661-2624. https://doi.org/10.1055/a-2661-2624
- Zofia Orzeszko et al. The implementation of computer-aided detection in an initial endoscopy training improves the quality measures of trainees' future colonoscopies: a retrospective cohort study. Surgical Endoscopy, 2025. doi:10.1007/s00464-025-11890-3. https://doi.org/10.1007/s00464-025-11890-3
- Elena Hayoung Lee et al. Relying on AI at work reduces self-efficacy, ownership, and meaning while active collaboration mitigates the effects. Scientific Reports, 2026. doi:10.1038/s41598-026-42312-6. https://doi.org/10.1038/s41598-026-42312-6
- Suqing Wu et al. Human-generative AI collaboration enhances task performance but undermines human's intrinsic motivation. Scientific Reports, 2025. doi:10.1038/s41598-025-98385-2. https://doi.org/10.1038/s41598-025-98385-2
- Brynjolfsson, Chandar, and Chen. Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine, 2025. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine
- Wilmers et al. How employment is changing at Anthropic. https://www.anthropic.com/research/employment-at-anthropic, 2026. https://www.anthropic.com/research/employment-at-anthropic
- Greg Kestin et al. AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting. Scientific Reports, 2025. doi:10.1038/s41598-025-97652-6. https://doi.org/10.1038/s41598-025-97652-6

</details>

## Where the chapter stands

The mechanisms are documented: over-trust in good automation, hand-backs at the worst moment, oversight reduced to a button, and skills that erode with passive use.
Their cost, the human time for active checking and for practice, has not been measured.
How many agents one person can steer, a separate limit, is taken up with the other bottlenecks (Chapter [8](08-the-slowest-part-sets-the-pace.md)).

## Where the ideas come from

That automation makes human monitors worse is the classic irony of automation ([Bainbridge, 1983](https://doi.org/10.1016/0005-1098(83)90046-8)).

That people monitoring a reliable system grow complacent and lose awareness of it is established in human factors ([Parasuraman et al., 2000](https://doi.org/10.1109/3468.844354); [Parasuraman and Manzey, 2010](https://doi.org/10.1177/0018720810376055); [Endsley and Kiris, 1995](https://doi.org/10.1518/001872095779064555)), and taking back control takes seconds to tens of seconds even when nothing is urgent ([Eriksson and Stanton, 2017](https://doi.org/10.1177/0018720816685832)).
The loss of Air France flight 447, told under *The AI hands control back at the worst moment*, is the classic case ([BEA, 2012](https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf)).
At a large customer-service operation, hand-overs from AI to people that came late, after customers had grown frustrated, did much worse than early ones ([Wang et al., 2026](https://arxiv.org/abs/2605.14830)).

That a person nominally in the loop absorbs the blame while having little control is the moral crumple zone ([Elish, 2019](https://doi.org/10.17351/ests2019.260)).

Deskilling is now measured.
Endoscopists’ detection rates fell after routine exposure to AI assistance ([Budzyń et al., 2025](https://doi.org/10.1016/S2468-1253(25)00133-5)).
In a randomised trial, AI assistance reduced the skills learners could later show without it ([Shen and Tamkin, 2026](https://arxiv.org/abs/2601.20245)).
Freelancers are argued to shift from producing to validating ([Rajpal, 2026](https://arxiv.org/abs/2608.26089)).
Working with generative AI raises performance but lowers intrinsic motivation once people work without it ([Wu et al., 2025](https://doi.org/10.1038/s41598-025-98385-2)), and passive reliance lowers ownership and meaning, while active collaboration does not ([Lee et al., 2026](https://doi.org/10.1038/s41598-026-42312-6)).
Industrial robots lower workers’ sense of meaning and autonomy; workers who operate the technology keep their autonomy but not their sense of meaning ([Nikolova et al., 2024](https://doi.org/10.1016/j.respol.2024.104987)).
Skill in leading AI agents in team puzzles can be measured, and it closely tracks skill in leading people ([Weidmann et al., 2025](https://www.nber.org/papers/w33662)).
Early-career workers bear the adjustment: firms hire fewer juniors rather than dismiss seniors ([Brynjolfsson et al., 2025](https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine)), and public survey data show a smaller shift of young workers away from exposed occupations ([Bhardwaj, 2026](https://arxiv.org/abs/2612.08082)), which threatens the pipeline of future experts.

<details><summary>References (17)</summary>

- Lisanne Bainbridge. Ironies of automation. Automatica, 1983. doi:10.1016/0005-1098(83)90046-8. https://doi.org/10.1016/0005-1098(83)90046-8
- Raja Parasuraman, Thomas B. Sheridan, and Christopher D. Wickens. A model for types and levels of human interaction with automation. IEEE Transactions on Systems Man and Cybernetics - Part A Systems and Humans, 2000. doi:10.1109/3468.844354. https://doi.org/10.1109/3468.844354
- Raja Parasuraman and Dietrich Manzey. Complacency and Bias in Human Use of Automation: An Attentional Integration. Human Factors The Journal of the Human Factors and Ergonomics Society, 2010. doi:10.1177/0018720810376055. https://doi.org/10.1177/0018720810376055
- Mica Robertson Endsley and Esin O. Kiris. The Out-of-the-Loop Performance Problem and Level of Control in Automation. Human Factors The Journal of the Human Factors and Ergonomics Society, 1995. doi:10.1518/001872095779064555. https://doi.org/10.1518/001872095779064555
- Alexander Eriksson and Neville A. Stanton. Takeover Time in Highly Automated Vehicles: Noncritical Transitions to and From Manual Control. Human Factors The Journal of the Human Factors and Ergonomics Society, 2017. doi:10.1177/0018720816685832. https://doi.org/10.1177/0018720816685832
- BEA. Final Report on the accident on 1st June 2009 to the Airbus A330-203 registered F-GZCP operated by Air France, flight AF 447 Rio de Janeiro - Paris. Bureau d'Enquêtes et d'Analyses pour la sécurité de l'aviation civile, Paris, 2012. URL https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf. https://bea.aero/docspa/2009/f-cp090601.en/pdf/f-cp090601.en.pdf
- Yiwei Wang et al. Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations. arXiv:2605.14830, 2026. URL https://arxiv.org/abs/2605.14830. https://arxiv.org/abs/2605.14830
- Madeleine Clare Elish. Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction. Engaging Science Technology and Society, 2019. doi:10.17351/ests2019.260. https://doi.org/10.17351/ests2019.260
- Krzysztof Budzyń et al. Endoscopist deskilling risk after exposure to artificial intelligence in colonoscopy: a multicentre, observational study. The Lancet. Gastroenterology & hepatology, 2025. doi:10.1016/S2468-1253(25)00133-5. https://doi.org/10.1016/S2468-1253(25)00133-5
- Judy Hanwen Shen and Alex Tamkin. How AI Impacts Skill Formation. arXiv:2601.20245, 2026. URL https://arxiv.org/abs/2601.20245. https://arxiv.org/abs/2601.20245
- Nakul Rajpal. From Producing to Validating: How AI Is Deskilling Freelancers. arXiv:2608.26089, 2026. URL https://arxiv.org/abs/2608.26089. https://arxiv.org/abs/2608.26089
- Suqing Wu et al. Human-generative AI collaboration enhances task performance but undermines human's intrinsic motivation. Scientific Reports, 2025. doi:10.1038/s41598-025-98385-2. https://doi.org/10.1038/s41598-025-98385-2
- Elena Hayoung Lee et al. Relying on AI at work reduces self-efficacy, ownership, and meaning while active collaboration mitigates the effects. Scientific Reports, 2026. doi:10.1038/s41598-026-42312-6. https://doi.org/10.1038/s41598-026-42312-6
- Milena Nikolova, Femke Cnossen, and Boris N. Nikolaev. Robots, meaning, and self-determination. Research Policy, 2024. doi:10.1016/j.respol.2024.104987. https://doi.org/10.1016/j.respol.2024.104987
- Weidmann, Xu, and Deming. Measuring Human Leadership Skills with AI Agents. Technical Report w33662, National Bureau of Economic Research, 2025. URL https://www.nber.org/papers/w33662. https://www.nber.org/papers/w33662
- Brynjolfsson, Chandar, and Chen. Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine, 2025. https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine
- Manu Bhardwaj. Young Workers and Generative-AI-Exposed Occupations: Evidence from the Current Population Survey, 2015-2026. arXiv:2612.08082, 2026. URL https://arxiv.org/abs/2612.08082. https://arxiv.org/abs/2612.08082

</details>

---

[← 5. Human work is AI's raw material](05-human-work-is-ai-s-raw.md) · [Contents](../README.md#contents) · [7. Agents must be watched →](07-agents-must-be-watched.md)
