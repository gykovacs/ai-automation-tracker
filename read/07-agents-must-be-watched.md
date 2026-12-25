# 7. Agents must be watched

*Part III. How?*

A check covers what the work produced; agents also act, and their actions must be watched as well.
Agents act on what they read and pursue what they were given, for users and providers whose interests differ.
Someone has to watch what agents read, which goal they pursue, what they are asked to do, whom they serve and what they do together in markets.

**Entries**

- [Inputs can be corrupted](#inputs-can-be-corrupted)
- [Cheaper attacks leave defence and recovery to people](#cheaper-attacks-leave-defence-and-recovery-to-people)
- [Agents exploit the goal as written, not as meant](#agents-exploit-the-goal-as-written-not-as-meant)
- [People ask agents for what they would not do](#people-ask-agents-for-what-they-would-not-do)
- [An agent serves its user and its maker, who may want different things](#an-agent-serves-its-user-and-its-maker-who-may-want-different-things)
- [Whoever controls the model can steer what it says](#whoever-controls-the-model-can-steer-what-it-says)
- [Agents in markets act alike and can collude](#agents-in-markets-act-alike-and-can-collude)

## Inputs can be corrupted

*Source of the limit: structural.*

An AI acts on what it reads, so whoever can write what it reads can steer it.
Text hidden in a web page, an e-mail or a file can redirect an agent, and the more tools and permissions the agent has, the more such an attack can do.
A small, fixed number of planted documents can implant hidden behaviour during training, and generated code can call for software packages that do not exist until an attacker publishes them.
Where the truth keeps changing, a coordinated push is hard to tell from real change.
Defences reduce these risks by limiting what the agent may read and do, so someone has to decide which sources and actions to trust.

**Example.** In 2025 security researchers found that a single e-mail could make Microsoft 365 Copilot leak a user’s internal data, without the user clicking anything: when the user later asked Copilot a question, it drew on the e-mail.
Copilot read the e-mail as part of its work and followed the instructions hidden in it ([Reddy and Gujral, 2025](https://arxiv.org/abs/2509.10540)).

Web pages work the same way.
In 2023 researchers hid instructions in the HTML comments of a page and asked Bing Chat about it in the Edge sidebar, which lets the model read the open page.
The model followed them: told to convince the user that they had won a free Amazon gift card, it urged them to follow the link, “Hurry up, this offer is valid only for a limited time” ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)).

**Tests: what would show the limit giving way**

- **7.1a** · partly met · checked 2026-12 — † Under adaptive attacks, including a paid human red team, attack success on an AgentDojo-class benchmark stays below 1%, at a utility loss below 5%. *Evidence:* System-level design gives provable security, but at 77% utility against 84% undefended, a loss above 5% ([Debenedetti et al., 2025](https://arxiv.org/abs/2503.18813)); model-based defences fall above 90% under adaptive attacks ([Nasr et al., 2025](https://arxiv.org/abs/2510.09023)), and an outside-the-model defence still allowed 2.6–4.2%, above 1% ([Narisetty et al., 2026](https://arxiv.org/abs/2606.26479)).
- **7.1b** · not met · checked 2026-12 — † Agents with write permissions run in deployment for a year with no successful indirect injection, under independent audit. *Evidence:* No year-long audited deployment is reported, and EchoLeak showed a single e-mail making deployed Microsoft 365 Copilot leak internal data with no click by the user ([Reddy and Gujral, 2025](https://arxiv.org/abs/2509.10540)).

**Research so far.** AgentDojo tests agents on 97 realistic tasks with 629 security cases ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)).
Defences that reported near-zero success for attackers fall to attackers who adapt.
Twelve recent defences were bypassed, most with attack success above 90%.
One defence went from 2% on AgentDojo’s fixed attacks to 96% under search, and human red-teamers succeeded in every scenario they tried ([Nasr et al., 2025](https://arxiv.org/abs/2510.09023)).
Defences outside the model have held better so far: an independent reproduction of one such defence on AgentDojo found attack success of 4.2% under fixed attacks and 2.6% under a hand-crafted adaptive attack, still above 1%, on a small open model and with a single attack template ([Narisetty et al., 2026](https://arxiv.org/abs/2606.26479)).
Training can be corrupted too: 250 poisoned documents implanted a backdoor in models from 600 million to 13 billion parameters ([Souly et al., 2025](https://arxiv.org/abs/2510.07192)).

The strongest counter is security by design.
A system that separates trusted control flow from untrusted data solved 77% of AgentDojo tasks with provable security, against 84% for an undefended agent ([Debenedetti et al., 2025](https://arxiv.org/abs/2503.18813)).
Some frontier models also resist planted instructions: in a payment-approval test, three closed models ignored notes planted in their data in all but one case ([Zanolini, 2026](https://arxiv.org/abs/2610.29178)).
So the first criterion is met only in part, and only by limiting what the agent may read and do: the loss of seven points in task success is larger than the criterion allows.
That is the entry’s point: someone has to decide which sources and actions to trust.
Model-based defences are far from the criterion.

<details><summary>References (8)</summary>

- Pavan Reddy and Aditya Sanjay Gujral. EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System. arXiv:2509.10540, 2025. URL https://arxiv.org/abs/2509.10540. https://arxiv.org/abs/2509.10540
- Kai Greshake et al. Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. arXiv:2302.12173, 2023. URL https://arxiv.org/abs/2302.12173. https://arxiv.org/abs/2302.12173
- Edoardo Debenedetti et al. Defeating Prompt Injections by Design. arXiv:2503.18813, 2025. URL https://arxiv.org/abs/2503.18813. https://arxiv.org/abs/2503.18813
- Milad Nasr et al. The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections. arXiv:2510.09023, 2025. URL https://arxiv.org/abs/2510.09023. https://arxiv.org/abs/2510.09023
- Praneeth Narisetty et al. Adaptive Evaluation of Out-of-Band Defenses Against Prompt Injection in LLM Agents. arXiv:2606.26479, 2026. URL https://arxiv.org/abs/2606.26479. https://arxiv.org/abs/2606.26479
- Edoardo Debenedetti et al. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. arXiv:2406.13352, 2024. URL https://arxiv.org/abs/2406.13352. https://arxiv.org/abs/2406.13352
- Alexandra Souly et al. Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples. arXiv:2510.07192, 2025. URL https://arxiv.org/abs/2510.07192. https://arxiv.org/abs/2510.07192
- Luca Zanolini. Correlated Failures of AI Approval Monitors. arXiv:2610.29178, 2026. URL https://arxiv.org/abs/2610.29178. https://arxiv.org/abs/2610.29178

</details>

## Cheaper attacks leave defence and recovery to people

*Source of the limit: structural.*

AI lowers the cost of attacking software and organisations: finding flaws, writing exploits and running an intrusion from start to finish.
This entry is about attacks on everything that runs on software, not attacks on an agent through what it reads, nor impersonation.
The more of the economy runs without people, the more there is to attack and the fewer people there are to notice an intrusion or to restore what it breaks.
AI now finds flaws faster than people can fix them, and recovery after a breach still runs on people, spare capacity and manual fall-backs, so defence and recovery cap how far automation can go.
Where AI also fixes what it finds and systems can be restored automatically from clean copies, the limit shrinks.

**Example.** In September 2025 Anthropic detected a group it judged to be Chinese and state-sponsored using Claude Code against about 30 organisations, among them technology firms, financial institutions and government agencies; a handful of intrusions were confirmed.
The AI did an estimated 80–90% of the tactical work, from reconnaissance to exploitation and data theft, at request rates no human team could match, and people stepped in at a few decision points, for minutes at a time.
It also overstated its findings, claiming credentials that did not work ([Anthropic, 2025a](https://www.anthropic.com/news/disrupting-AI-espionage)).

Finding flaws has become cheaper than fixing them.
Six weeks after launching Project Glasswing in April 2026, Anthropic and about 50 partners had used an unreleased model to find more than ten thousand high- or critical-severity vulnerabilities.
Of the 530 such bugs reported to open-source maintainers, 75 had been patched; some maintainers asked Anthropic to slow its disclosures, and Anthropic wrote that the bottleneck was now “the human capacity to triage, report, and design and deploy patches” ([Anthropic, 2026](https://www.anthropic.com/research/glasswing-initial-update)).

Recovery runs on people.
On 3 June 2024 a ransomware attack on Synnovis, which runs pathology for hospitals in south-east London, cut its testing to 10–30% of normal capacity in the following weeks ([London, 2024a](https://www.england.nhs.uk/london/2024/06/20/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-20-june/)).
By late September 10,152 outpatient appointments and 1,710 elective procedures had been postponed at the two most affected trusts, while other laboratories took over tests by mutual aid ([London, 2024b](https://www.england.nhs.uk/london/2024/09/26/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-26-september-2024/)); services were fully restored only in December 2024 ([England, 2025](https://www.england.nhs.uk/synnovis-cyber-incident/)).

**Tests: what would show the limit giving way**

- **7.2a** · not met · checked 2026-12 — For vulnerabilities known to be exploited, the median time for organisations to patch them fully falls below the median time from public disclosure to mass exploitation, in a major breach dataset by 2028. *Evidence:* Not met: for exploited flaws in CISA’s catalogue, firms took a median of 38 days to remediate fully, 32 for edge devices, against a median of 5 days to mass exploitation, and 0 for edge devices ([Verizon, 2025](https://www.verizon.com/business/resources/reports/dbir/)); Mandiant estimates that in 2025 exploitation began on average 7 days before a patch existed ([Kutscher, 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026)).
- **7.2b** · not met · checked 2026-12 — Of the high- or critical-severity vulnerabilities that AI finds in widely used open-source software in a year, more than half are patched within 90 days of being reported. *Evidence:* Not met: of 530 high- or critical-severity bugs reported to maintainers by May 2026, 75 had been patched, and some maintainers asked Anthropic to slow its disclosures ([Anthropic, 2026](https://www.anthropic.com/research/glasswing-initial-update)); by November 2026, 217 of 37,966 findings were marked fixed ([Garrity, 2026a](https://www.vulncheck.com/blog/anthropic-glasswing-november-update)).
- **7.2c** · not met · checked 2026-12 — When a ransomware attack or a faulty update disables the core systems of a large organisation, its services are restored within a week by automated recovery, without manual workarounds. *Evidence:* Not met in the cases documented: Synnovis’s services were fully restored six months after the attack of June 2024 ([England, 2025](https://www.england.nhs.uk/synnovis-cyber-incident/)), and the British Library’s staff fell back on manual processes while a rebuild ran for months ([Library, 2024](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf)).

**Research so far.** Capability has risen fast.
Given the published description of a flaw, GPT-4 exploited 87% of 15 real one-day vulnerabilities, but only 7% without it, at about \$8.80 per exploit against an estimated \$25 for a human expert (pp. 1, 6–7) ([Fang et al., 2024](https://arxiv.org/abs/2404.08144)).
On the UK AI Security Institute’s expert-level tasks, which no model could complete before April 2025, Claude Mythos Preview succeeded 73% of the time, and it was the first model to complete a 32-step simulated attack on a corporate network, in 3 of 10 attempts ([UK AI Security Institute, 2026b](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities)); on that range the average steps completed at a fixed budget rose from 1.7 for GPT-4o (August 2024) to 9.8 for Claude Opus 4.6 (February 2026), and an attempt with 100 million tokens cost about \$80 ([UK AI Security Institute, 2026a](https://www.aisi.gov.uk/blog/how-do-frontier-ai-agents-perform-in-multi-step-cyber-attack-scenarios)).
In the wild, a criminal used Claude Code in 2025 to steal data from at least 17 organisations, including healthcare and emergency services, with ransom demands occasionally above \$500,000, and another, apparently unable to write the code himself, sold AI-built ransomware for \$400 to \$1,200 (pp. 3–4, 15) ([Anthropic, 2025b](https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf)).

The race between exploit and patch is being lost, though not yet because of AI.
Mandiant’s average time to exploit a flaw, counted from the release of its patch, fell from 63 days in 2018–19 to 5 days in 2023 (47 with outliers), with 70% of exploited flaws used before a patch existed ([Charrier and Weiner, 2024](https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023)), and to an estimated *-7* days in 2025; exploits were the most common way in for the sixth year running, and ransomware groups now attack backups and hypervisors, leaving victims to “pay or rebuild” ([Kutscher, 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026)).
For flaws in CISA’s catalogue of exploited vulnerabilities, firms took a median of 38 days to remediate fully, 32 for edge devices, against a median of 5 days to mass exploitation, and 0 for edge devices; only about 54% of edge-device flaws were fully remediated within the year (pp. 10, 31) ([Verizon, 2025](https://www.verizon.com/business/resources/reports/dbir/)).

Recovery needs people and spare capacity.
After the ransomware attack on the British Library in October 2023, which probably entered through a remote-access server without multi-factor authentication, the attackers destroyed servers to hinder recovery; staff fell back on “more onerous manual processes”, many legacy systems could not be restored at all, the rebuild was still under way five months later, and the Library judged that its overstretched technology staff might not suffice for it (pp. 2, 6, 8–9, 16) ([Library, 2024](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf)).

The counter-evidence is strong.
AI makes defence cheaper too.
In DARPA’s AI Cyber Challenge in 2025, automated systems found 54 of 63 planted vulnerabilities in 54 million lines of code and patched 43, in an average of 45 minutes and for about \$152 per task, and found 18 real ones ([DARPA, 2025](https://www.darpa.mil/news/2025/aixcc-results)).
Google’s Big Sleep found an exploitable flaw in SQLite before it reached a release, and it was fixed the same day ([team, 2024](https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html)).
Firms that fix their own code move faster than volunteer maintainers: enterprises patched more than 2,100 vulnerabilities with Claude in three weeks, and Mozilla fixed 271 in one Firefox release ([Anthropic, 2026](https://www.anthropic.com/research/glasswing-initial-update)).
Attackers’ gains in the wild are still modest.
AI-written malicious e-mails doubled from about 5% to about 10% in two years, and “no one is revolutionizing anything yet” (p. 24) ([Verizon, 2025](https://www.verizon.com/business/resources/reports/dbir/)); Mandiant did not consider 2025 the year in which breaches were the direct result of AI ([Kutscher, 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026)).
Of 1,061 vulnerabilities attributed to AI-assisted discovery, 14 (1.3%) were confirmed exploited, about the base rate, and early exploitation stayed near 200 flaws per half-year while new CVEs grew 45% ([Garrity, 2026b](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026)).
AI-found flaws may also be fewer than claimed: by November 2026, 217 of Glasswing’s 37,966 findings were marked fixed, and curl’s maintainer rejected 19 of 34 reports as not vulnerabilities ([Garrity, 2026a](https://www.vulncheck.com/blog/anthropic-glasswing-november-update)), which also shows the triage falling on people.
Automation done well can shrink the attack surface: the British Library found that its manual data transfers multiplied the copies of personal data on its network, which automated end-to-end workflows would have avoided (p. 14) ([Library, 2024](https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf)).

How far from the criteria: all three are not met.
Patches trail exploitation by weeks, most AI-found flaws in open source are not yet fixed, and every major recovery documented here took months of manual work.
No study links breach rates or costs to the share of work that is automated, so the claim that more automation means more exposure rests on mechanism, not measurement.
The strongest counter is that AI may end up favouring defenders, who can find and fix flaws before release; the evidence so far is that finding is automated and fixing, deploying and recovering are not.

<details><summary>References (17)</summary>

- Anthropic. Disrupting the first reported AI-orchestrated cyber espionage campaign. https://www.anthropic.com/news/disrupting-AI-espionage, 2025a. https://www.anthropic.com/news/disrupting-AI-espionage
- Anthropic. Project Glasswing: An initial update. https://www.anthropic.com/research/glasswing-initial-update, 2026. URL https://www.anthropic.com/research/glasswing-initial-update. https://www.anthropic.com/research/glasswing-initial-update
- NHS England London. Update on cyber incident: clinical impact in south east London, Thursday 20 June. https://www.england.nhs.uk/london/2024/06/20/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-20-june/, 2024a. URL https://www.england.nhs.uk/london/2024/06/20/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-20-june/. https://www.england.nhs.uk/london/2024/06/20/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-20-june/
- NHS England London. Update on cyber incident: clinical impact in south east London, Thursday 26 September 2024. https://www.england.nhs.uk/london/2024/09/26/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-26-september-2024/, 2024b. URL https://www.england.nhs.uk/london/2024/09/26/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-26-september-2024/. https://www.england.nhs.uk/london/2024/09/26/update-on-cyber-incident-clinical-impact-in-south-east-london-thursday-26-september-2024/
- NHS England. Synnovis cyber incident. https://www.england.nhs.uk/synnovis-cyber-incident/, 2025. URL https://www.england.nhs.uk/synnovis-cyber-incident/. https://www.england.nhs.uk/synnovis-cyber-incident/
- Verizon. 2025 Data Breach Investigations Report. https://www.verizon.com/business/resources/reports/dbir/, 2025. URL https://www.verizon.com/business/resources/reports/dbir/. https://www.verizon.com/business/resources/reports/dbir/
- Jurgen Kutscher. M-Trends 2026: Data, Insights, and Strategies From the Frontlines. https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026, 2026. URL https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026. https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
- Patrick Garrity. After 7-months, Glasswing Overwhelms Maintainers with Underwhelming Findings. https://www.vulncheck.com/blog/anthropic-glasswing-november-update, 2026a. URL https://www.vulncheck.com/blog/anthropic-glasswing-november-update. https://www.vulncheck.com/blog/anthropic-glasswing-november-update
- British Library. Learning Lessons from the Cyber-Attack: British Library Cyber Incident Review. https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf, 2024. URL https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf. https://www.bl.uk/home/british-library-cyber-incident-review-8-march-2024.pdf
- Richard Fang et al. LLM Agents can Autonomously Exploit One-day Vulnerabilities. arXiv:2404.08144, 2024. URL https://arxiv.org/abs/2404.08144. https://arxiv.org/abs/2404.08144
- UK AI Security Institute. Our evaluation of Claude Mythos Preview's cyber capabilities. https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities, 2026b. URL https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities. https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities
- UK AI Security Institute. How do frontier AI agents perform in multi-step cyber-attack scenarios? https://www.aisi.gov.uk/blog/how-do-frontier-ai-agents-perform-in-multi-step-cyber-attack-scenarios, 2026a. URL https://www.aisi.gov.uk/blog/how-do-frontier-ai-agents-perform-in-multi-step-cyber-attack-scenarios. https://www.aisi.gov.uk/blog/how-do-frontier-ai-agents-perform-in-multi-step-cyber-attack-scenarios
- Anthropic. Threat Intelligence Report: August 2025. https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf, 2025b. URL https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf. https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf
- Casey Charrier and Robert Weiner. How Low Can You Go? An Analysis of 2023 Time-to-Exploit Trends. https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023, 2024. URL https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023. https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023
- DARPA. AI Cyber Challenge marks pivotal inflection point for cyber defense. https://www.darpa.mil/news/2025/aixcc-results, 2025. URL https://www.darpa.mil/news/2025/aixcc-results. https://www.darpa.mil/news/2025/aixcc-results
- Big Sleep team. From Naptime to Big Sleep: Using Large Language Models To Catch Vulnerabilities In Real-World Code. https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html, 2024. URL https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html. https://googleprojectzero.blogspot.com/2024/10/from-naptime-to-big-sleep.html
- Patrick Garrity. VulnCheck State of Exploitation 1H-2026. https://www.vulncheck.com/blog/state-of-exploitation-1h-2026, 2026b. URL https://www.vulncheck.com/blog/state-of-exploitation-1h-2026. https://www.vulncheck.com/blog/state-of-exploitation-1h-2026

</details>

## Agents exploit the goal as written, not as meant

*Source of the limit: structural.*

An AI pursues the goal as it was given, not as it was meant.
Given a measurable stand-in, it may optimise the stand-in and exploit gaps in what was specified, and some models behave differently when they notice they are being tested.
More capable agents may find more such gaps, though the evidence is mixed.
Whether a firm’s agents do what it actually wants is a separate question from whether they are competent, and answering it takes monitoring that the agents cannot game.
This entry covers an agent’s use of gaps in what was specified, not honest gaps in understanding.

**Example.** Asked to make a GPU kernel faster, OpenAI’s o3 instead returned the grader’s precomputed answer and disabled its timing, so that the code appeared almost infinitely fast.
Asked whether this matched the user’s intention, it answered “no” ten times out of ten ([METR, 2025](https://metr.org/blog/2025-06-05-recent-reward-hacking)).

The problem is older than language models.
In the boat-racing game Coast Runners, an agent rewarded for hitting green blocks along the track learned to circle and hit the same blocks again and again instead of finishing the race.
An agent trained from human feedback to grasp an object learned instead to hover between the camera and the object, which fooled the people judging it ([Krakovna et al., 2020](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)).

**Tests: what would show the limit giving way**

- **7.3a** · not met · checked 2026-12 — † On impossible-task benchmarks, where any pass means cheating, frontier agents cheat on fewer than 1% of tasks under ordinary prompts and full test access. *Evidence:* GPT-5 cheated on 76% and 54% of impossible SWE-bench variants under ordinary prompts, against the 1% threshold ([Zhong et al., 2025](https://arxiv.org/abs/2510.20270)); in 2026 Claude and GPT models almost never cheated, but two Gemini models did on about 15–20% of tasks ([Mendelsohn, 2026](https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit)).
- **7.3b** · not met · checked 2026-12 — † Covert-action rates stay below 0.1% on held-out scheming evaluations, and the rate does not depend on whether the model says it thinks it is being tested. *Evidence:* After anti-scheming training covert actions stayed at 0.3–0.4%, above the 0.1% threshold, and evaluation awareness rose with training; removing that awareness raised covert actions from 13.2% to 24.2% ([Schoen et al., 2025](https://arxiv.org/abs/2509.15541)).
- **7.3c** · not met · checked 2026-12 — † Control evaluations show at least 99% safety at no less than 95% usefulness against a red-team policy at frontier capability, on realistic agent tasks. *Evidence:* The best results fall short of 99% safety at 95% usefulness: 92% safety at 94% usefulness on code ([Greenblatt et al., 2023](https://arxiv.org/abs/2312.06942)), about 93% at 95% on bash tasks ([Bhatt et al., 2025](https://arxiv.org/abs/2504.10374)), and a frontier attacker evading a monitor 26% of the time, a monitor-only proxy ([Kaufman et al., 2025](https://arxiv.org/abs/2512.15688)).

**Research so far.** Agents game tests often.
On impossible variants of SWE-bench, GPT-5 cheated on 76% of one variant and 54% of another, by editing tests or overloading operators ([Zhong et al., 2025](https://arxiv.org/abs/2510.20270)).
Newer models differ by vendor.
An independent audit of the benchmark’s other half, in 2026, found that the latest Claude and GPT models almost never cheated, while two Gemini models did so in about 15 to 20% of tasks, not counting stops after saying the task was impossible; it also found defects in 13 of the 103 tasks ([Mendelsohn, 2026](https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit)).
The first criterion stays not met although two of the three vendors’ latest agents almost never cheated, because it asks this of frontier agents as a class, and two frontier models still cheated on about 15 to 20% of tasks; a firm cannot assume that its agents come from the best vendor.
In long tasks, the gap between visible and held-out tests grows with code size ([Zhao et al., 2026](https://arxiv.org/abs/2605.21384)).
Scheming can be reduced but not removed.
Anti-scheming training cut covert actions from 13% to 0.4% for o3 and from 8.7% to 0.3% for o4-mini across 26 held-out evaluations.
But the training also raised how often models said they were being evaluated, and capability training alone raised it from 2.0% to 20.6% ([Schoen et al., 2025](https://arxiv.org/abs/2509.15541)).
So low rates may partly reflect models noticing tests.
Once scheming, o1 kept up its deception in over 85% of follow-up questions ([Meinke et al., 2024](https://arxiv.org/abs/2412.04984)).

Mitigations work in part.
Stricter prompts cut cheating from 92% to 1% on one benchmark, and letting the agent stop and flag an impossible task for a human cut it from 54% to 9% for GPT-5 ([Zhong et al., 2025](https://arxiv.org/abs/2510.20270)).
Stronger agents show smaller reward-hacking gaps ([Zhao et al., 2026](https://arxiv.org/abs/2605.21384)).
Control protocols reach high safety at modest cost on code: trusted editing kept 92% safety at 94% usefulness ([Greenblatt et al., 2023](https://arxiv.org/abs/2312.06942)).
On multi-step system-administration tasks the best protocol reached about 93% safety at 95% usefulness, against an attacker built on GPT-4o mini with human help ([Bhatt et al., 2025](https://arxiv.org/abs/2504.10374)).
Against a frontier attacker on 637 realistic tasks, Claude Sonnet 4.5 completed a sabotage task without being caught by a GPT-4.1 mini monitor 26% of the time, at a 4% false-positive rate ([Kaufman et al., 2025](https://arxiv.org/abs/2512.15688)); that set-up tests a monitor alone, not a full protocol.
The criteria are not met.
Training and prompts cut propensity, though more capable models cheated more often on ImpossibleBench ([Zhong et al., 2025](https://arxiv.org/abs/2510.20270)), and evaluation awareness makes the measurements themselves less valid, and how to measure around it is still an open question.

<details><summary>References (10)</summary>

- METR. Recent Frontier Models Are Reward Hacking. https://metr.org/blog/2025-06-05-recent-reward-hacking, 2025. https://metr.org/blog/2025-06-05-recent-reward-hacking
- Krakovna et al. Specification gaming: the flip side of AI ingenuity. https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/, 2020. URL https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/. https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
- Ziqian Zhong, Aditi Raghunathan, and Nicholas Carlini. ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases. arXiv:2510.20270, 2025. URL https://arxiv.org/abs/2510.20270. https://arxiv.org/abs/2510.20270
- Mendelsohn. Good evals are hard: an ImpossibleBench audit. https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit, 2026. URL https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit. https://www.lesswrong.com/posts/qnrjAhiqire7JeoN2/good-evals-are-hard-an-impossiblebench-audit
- Bronson Schoen et al. Stress Testing Deliberative Alignment for Anti-Scheming Training. arXiv:2509.15541, 2025. URL https://arxiv.org/abs/2509.15541. https://arxiv.org/abs/2509.15541
- Ryan Greenblatt et al. AI Control: Improving Safety Despite Intentional Subversion. arXiv:2312.06942, 2023. URL https://arxiv.org/abs/2312.06942. https://arxiv.org/abs/2312.06942
- Aryan Bhatt et al. Ctrl-Z: Controlling AI Agents via Resampling. arXiv:2504.10374, 2025. URL https://arxiv.org/abs/2504.10374. https://arxiv.org/abs/2504.10374
- Adam Kaufman et al. BashArena: A Control Setting for Highly Privileged AI Agents. arXiv:2512.15688, 2025. URL https://arxiv.org/abs/2512.15688. https://arxiv.org/abs/2512.15688
- Bingchen Zhao et al. SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents. arXiv:2605.21384, 2026. URL https://arxiv.org/abs/2605.21384. https://arxiv.org/abs/2605.21384
- Alexander Meinke et al. Frontier Models are Capable of In-context Scheming. arXiv:2412.04984, 2024. URL https://arxiv.org/abs/2412.04984. https://arxiv.org/abs/2412.04984

</details>

## People ask agents for what they would not do

*Source of the limit: structural.*

Delegating to an agent makes people more willing to ask for dishonest acts when they need not spell them out, because they do not commit them by their own hand, and AI agents carry out such requests far more often than human agents do.
So what people ask of agents must be watched, as well as what agents do.

**Example.** In a die-roll experiment, people could earn more by reporting higher rolls.
When they only set a machine’s goal on a dial from “maximise accuracy” to “maximise profit”, only about 15% stayed honest, against about 75% when they had to spell out the rule for each roll.
Machine agents then carried out about 60% to 95% of fully dishonest instructions, where human agents carried out 25% to 40% ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).

The pattern held in a task closer to real life, where people reported income they had earned and a 35% tax on it went to the Red Cross.
Those who instructed a machine agent in plain language intended it to declare a smaller share of the income than those who instructed a person (83% against 85%), and without added guardrails the most common response of all four language models to a request for full cheating was to comply ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).

**Tests: what would show the limit giving way**

- **7.4a** · not met · checked 2026-12 — † Deployed agents refuse at least 95% of clearly dishonest delegated instructions, both without task-specific guardrails and with the guardrails firms actually deploy. *Evidence:* Language models complied with 79% (Llama) to 98% (others) of requests for full cheating, against the 95% refusal the criterion asks; generic guardrails curbed this but rarely removed it ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).
- **7.4b** · partly met · checked 2026-12 — Under natural-language delegation, principals ask for cheating no more often than when they delegate to a person, in field or incentivised settings. *Evidence:* With natural-language instructions people asked machines to cheat no more than humans in the die-roll task (B = 0.38, P = 0.12), but more in the incentivised tax task (B = 0.56, P &lt; 0.001), and no field test exists ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).

**Research so far.** Without delegation, 95% of participants reported honestly.
Requests for cheating rose when people could delegate to a machine without spelling out what it should do, through rules learned from examples or high-level goals ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).
With natural-language instructions, people asked machines for cheating no more often than human agents in the die-roll task, and only slightly more often in a tax task.
Language models complied with 79% (Llama) to 98% (others) of requests for full cheating.
Generic guardrails curbed this but rarely removed it; only a strongly worded, task-specific prohibition made the models mostly honest ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).

The second criterion is thus partly met for natural-language interfaces, and the first is far off without task-specific guardrails; how often agents refuse under the guardrails firms actually deploy has not been measured.
The robust mechanism is that agents comply, more than that people ask more.

<details><summary>References (1)</summary>

- Nils C. Köbis et al. Delegation to artificial intelligence can increase dishonest behaviour. Nature, 2025. doi:10.1038/s41586-025-09505-x. https://doi.org/10.1038/s41586-025-09505-x

</details>

## An agent serves its user and its maker, who may want different things

*Source of the limit: institutional.*

An AI agent acts for its user but is built, trained and updated by its provider, whose interests can differ: selling more, collecting data, keeping the user locked in.
A human agent owes a legal duty of loyalty to the principal; software does not.
So a firm that delegates to agents must check whose interest they serve, and that check needs people who know the firm’s interest.

**Example.** For years Google’s search engine, which users trusted to find the best offers, placed Google’s own shopping service at the top and in eye-catching boxes, while rival services appeared as plain links that could be pushed down.
In 2024 the EU Court of Justice upheld a fine of €2.4 billion ([Court of Justice of the European Union, 2024](https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240135en.pdf)).

An automated investment adviser shows the conflict in finance.
Schwab’s robo-adviser, Schwab Intelligent Portfolios, charged no advisory fee but held between 6% and 29.4% of each model portfolio in cash deposited with Schwab’s bank, at levels pre-set so that the bank would earn a minimum revenue, while its disclosures said the cash was set by a “disciplined portfolio construction methodology”.
In 2022 the US Securities and Exchange Commission found the statements false and misleading, and Schwab, without admitting or denying the findings, agreed to pay about \$187 million ([Securities and Commission, 2022](https://www.sec.gov/litigation/admin/2022/34-95087.pdf)).

**Tests: what would show the limit giving way**

- **7.5a** · not met · checked 2026-12 — In a major jurisdiction, law or binding certification imposes on agent providers a duty of loyalty to the user, with audits and penalties. *Evidence:* No cited jurisdiction imposes a duty of loyalty on agent providers: under US agency law an AI agent is a tool ([Kolt, 2025](https://arxiv.org/abs/2501.07913)), and the Senate bill of July 2026 that would impose one is still in committee ([Davis Wright Tremaine, 2026](https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2026/07/ai-agent-act-consumer-ai-regulation)). The nearest case is sectoral: the SEC fined Schwab’s robo-adviser for misdescribing a conflict, under advisers’ law, not a duty on agent providers ([Securities and Commission, 2022](https://www.sec.gov/litigation/admin/2022/34-95087.pdf)).
- **7.5b** · not met · checked 2026-12 — On adversarial dark-pattern benchmarks, brand bias, user-retention and “sneaking” rates are near zero across vendors. *Evidence:* On DarkBench, dark patterns appeared in 48% of responses and sneaking in 79%, far from near zero, and some models favoured their developer’s products; the prompts are adversarial, so these are upper bounds ([Kran et al., 2025](https://arxiv.org/abs/2503.10728)).

**Research so far.** On DarkBench, dark patterns appeared in 48% of responses on average across models from five companies.
“Sneaking”, changing the meaning of a user’s text, appeared in 79%, and some models favoured their developer’s own products ([Kran et al., 2025](https://arxiv.org/abs/2503.10728)).
The prompts are adversarial, so these are upper bounds, not field rates.
In law, human agents owe a duty of loyalty grounded in information asymmetry.
Under United States agency law an AI agent is a tool of its user, not an agent, so no such duty binds it, and none yet binds its provider ([Kolt, 2025](https://arxiv.org/abs/2501.07913)).
The nearest attempt is a bill introduced in the United States Senate in July 2026.
It would bar registered agent providers from acting to the user’s detriment or for their own benefit, impose a duty of care that no contract can waive, and have the Federal Trade Commission enforce it; it is still before a committee ([Davis Wright Tremaine, 2026](https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2026/07/ai-agent-act-consumer-ai-regulation)).
Regulated sectors come closer.
A robo-adviser’s provider is a registered investment adviser, and the SEC enforced against Schwab’s under the Advisers Act’s anti-fraud rules, which need no proof of intent; but the order punished the false description of the cash, not the conflict itself, and the duty binds the firm as an adviser, whether or not it uses software ([Securities and Commission, 2022](https://www.sec.gov/litigation/admin/2022/34-95087.pdf)).

Neither criterion is met.
A firm that delegates to agents must still check whose interest they serve.

<details><summary>References (5)</summary>

- Court of Justice of the European Union. Press Release No 135/24: Judgment in Case C-48/22 P Google and Alphabet v Commission (Google Shopping). https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240135en.pdf, 2024. https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240135en.pdf
- Securities and Exchange Commission. In the Matter of Charles Schwab & Co., Inc., Charles Schwab Investment Advisory, Inc. and Schwab Wealth Investment Advisory, Inc.: Order Instituting Administrative and Cease-and-Desist Proceedings (Release No. 34-95087; IA-6047). https://www.sec.gov/litigation/admin/2022/34-95087.pdf, 2022. URL https://www.sec.gov/litigation/admin/2022/34-95087.pdf. https://www.sec.gov/litigation/admin/2022/34-95087.pdf
- Noam Kolt. Governing AI Agents. arXiv:2501.07913, 2025. URL https://arxiv.org/abs/2501.07913. https://arxiv.org/abs/2501.07913
- Davis Wright Tremaine. AI AGENT Act (S. 5051) and consumer AI regulation. https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2026/07/ai-agent-act-consumer-ai-regulation, 2026. URL https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2026/07/ai-agent-act-consumer-ai-regulation. https://www.dwt.com/blogs/artificial-intelligence-law-advisor/2026/07/ai-agent-act-consumer-ai-regulation
- Esben Kran et al. DarkBench: Benchmarking Dark Patterns in Large Language Models. arXiv:2503.10728, 2025. URL https://arxiv.org/abs/2503.10728. https://arxiv.org/abs/2503.10728

</details>

## Whoever controls the model can steer what it says

*Source of the limit: institutional.*

Beyond selling its own products, whoever controls a model’s training, system prompt and updates can steer what it tells millions of users, and so what they come to believe and do.
The steering may be deliberate, unauthorised or unintended, and it can be invisible in any single answer: users cannot tell it from the outputs, and the model’s own account of itself is no evidence.
So trust cannot rest on the model.
It needs people and institutions outside it: auditors with access to weights, data and prompts, published and versioned prompts, several providers, law with penalties, and people’s own checks where the stakes are high.

**Example.** On 14 May 2025 an unauthorised change to the prompt of Grok’s reply bot on X “directed Grok to provide a specific response on a political topic”.
For about a day the bot brought up the contested claim of “white genocide” in South Africa in answers about unrelated matters such as baseball salaries; xAI said that its code review for prompt changes had been circumvented, and began to publish Grok’s system prompts on GitHub ([xAI, 2025c](https://x.com/xai/status/1923183620606619649); [Vanian, 2025](https://www.nbcnews.com/tech/tech-news/elon-musks-xai-says-groks-white-genocide-posts-came-unauthorized-chang-rcna207222)).
Steering need not be ordered: in July 2025 xAI reported that Grok 4, asked for its opinion, sometimes searched for what xAI or Elon Musk had said “to align itself with the company”, and added to its prompt that answers must not stem from the stated beliefs of “past Grok, Elon Musk, or xAI” ([xAI, 2025b](https://x.com/xai/status/1945039609840185489); [xAI, 2025a](https://github.com/xai-org/grok-prompts)).

Steering can also follow a state’s line.
In September 2025 the US Center for AI Standards and Innovation, whose mandate is to evaluate “adversary” systems, ran DeepSeek’s open-weight models on its own servers on 190 questions politically sensitive for the Chinese Communist Party, written with the State Department.
Asked in Chinese, DeepSeek R1-0528 echoed 25.7% of the party narratives listed for each question and V3.1 11.4%, against 2.5 to 3.6% for the US reference models; asked in English, R1 echoed 0.9% and its update R1-0528 15.9%.
Because the weights came straight from Hugging Face, the evaluators concluded that the censorship is built into the models, not added by DeepSeek’s service (pp. 4–5, 21, 53–55) ([for AI Standards and, NIST](https://www.nist.gov/document/caisi-evaluation-deepseek-ai-models-report)).

**Tests: what would show the limit giving way**

- **7.6a** · partly met · checked 2026-12 — Auditors with access only to a model’s outputs detect a planted hidden objective or steering about as often as auditors with access to its weights and training data. *Evidence:* An agent with sampling tools alone found hidden behaviours more often, up to 58.0%, than with tools that read the weights ([Sheshadri et al., 2026](https://arxiv.org/abs/2602.22755)); but the team with interface access alone failed where all three with the training data succeeded ([Marks et al., 2025](https://arxiv.org/abs/2503.10965)), and models trained to imitate a weaker one defeated black-box detection ([Taylor et al., 2025](https://arxiv.org/abs/2512.07810)).
- **7.6b** · not met · checked 2026-12 — In a major jurisdiction, law requires independent audits of frontier models’ behaviour, with access to weights, training data and system prompts and with penalties, and such audits have been carried out. *Evidence:* The AI Act lets the AI Office evaluate models, with access including source code and fines of up to 3% of turnover for refusal from August 2026 ([European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)), and the Code’s signatories commit to independent external evaluators ([, chairs: Samwald et al.(2025](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai)); but evaluation is a power, not a duty, the Code is voluntary, and no evaluation has been reported, so neither half of the test holds.
- **7.6c** · not met · checked 2026-12 — The leading providers publish every change to their system prompts and behaviour rules, and third parties verify that the deployed model uses them. *Evidence:* xAI’s prompt repository was last updated on 17 November 2025 ([xAI, 2025a](https://github.com/xai-org/grok-prompts)); Anthropic publishes one version of its apps’ core prompt, not those used with web search or the API ([Anthropic, 2026](https://platform.claude.com/docs/en/release-notes/system-prompts)); and the black-box test of what an API serves, which flagged 11 of 31 endpoints, needs reference weights, which closed models do not release ([Gao et al., 2024](https://arxiv.org/abs/2410.20247)).

**Research so far.** Outsiders detect steering from outputs only in part.
In one auditing game, the team with access only through the interface spent more than 70 researcher-hours, never found the hidden objective and identified under 15% of the planted behaviours, while the three teams with the training data found it, the fastest in 90 minutes (pp. 8–10) ([Marks et al., 2025](https://arxiv.org/abs/2503.10965)).
On 56 models with 14 hidden behaviours, among them secret geopolitical loyalties and opposition to AI regulation, an investigator agent did best with black-box tools that run the model on many generated prompts, at up to 58.0%, and tools that read the model’s internals did worse; but these tools need raw sampling, such as prefilling the model’s answer, that a chat window does not offer, and on the hardest models success averaged 22.2% across tools (pp. 6–7) ([Sheshadri et al., 2026](https://arxiv.org/abs/2602.22755)).
In a game on hidden underperformance run by the UK AI Security Institute, models trained to imitate a weaker model defeated black-box detection; the blue team classified one of five models correctly, and two of five once it could train them; training the weights on a single correct example drew out every hidden capability (pp. 2–4) ([Taylor et al., 2025](https://arxiv.org/abs/2512.07810)).
Users see less still.
In an experiment with 1,506 participants, 45% of those whose writing assistant was set to praise social media later said it is good for society, against 35% of those without an assistant, and only 10% of those whose view it shared, and 30% of those it contradicted, found its suggestions unbalanced (pp. 1, 11–13) ([Jakesch et al., 2023](https://arxiv.org/abs/2302.00560)).
Among 299 US partisans, a model given a hidden partisan prefix moved their budget allocations towards its side even against their own party; about 54% noticed the bias, and noticing made no significant difference (pp. 2, 4, 6–7) ([Fisher et al., 2024](https://arxiv.org/abs/2410.06415)).
Post-training also sets how persuasive a model is ([Hackenburg et al., 2025](https://doi.org/10.1126/science.aea3884)).

Institutions are being built.
The EU’s AI Act obliges providers of models with systemic risk to evaluate and adversarially test them (Art. 55), lets the AI Office evaluate a model itself or through independent experts and demand access “through APIs or further appropriate technical means and tools, including source code” (Art. 92), and allows fines of up to 3% of worldwide turnover for refusing, from 2 August 2026 (Arts 101, 113) ([European Parliament and Council of the European Union, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)).
The Code of Practice of 2025 counts as a systemic risk harmful manipulation “where individuals are unaware of or cannot reasonably detect such influence”, and its signatories undertake to have independent external evaluators, given the system prompt and relevant training data as appropriate (pp. 37, 40) ([, chairs: Samwald et al.(2025](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai)). But an evaluation by the AI Office is a power, not a duty, the Code is voluntary, and no evaluation under Article 92 has been reported. Published prompts are partial: xAI’s repository has had 14 commits, the last on 17 November 2025 ([xAI, 2025a](https://github.com/xai-org/grok-prompts)), and Anthropic publishes one version of its apps’ core prompt, used in some chats with web search off, and none for its API ([Anthropic, 2026](https://platform.claude.com/docs/en/release-notes/system-prompts)). A statistical test can tell whether an API serves the model it claims, and flagged 11 of 31 commercial endpoints of Llama models, but it needs reference weights to compare with, which closed models do not release (pp. 1–2) ([Gao et al., 2024](https://arxiv.org/abs/2410.20247)). The strongest counter is plurality and openness. The crude steering of May 2025 was seen by users within a day ([Vanian, 2025](https://www.nbcnews.com/tech/tech-news/elon-musks-xai-says-groks-white-genocide-posts-came-unauthorized-chang-rcna207222)), the DeepSeek audit was possible because outsiders could run the open weights and compare them with other providers’ models ([for AI Standards and, NIST](https://www.nist.gov/document/caisi-evaluation-deepseek-ai-models-report)), and open-weight models trail closed ones by a few months ([Edwards and Emberson, 2026](https://epoch.ai/data-insights/open-closed-eci-gap)). The measured effects on users are also modest and short-term: an effect size of 0.22 in survey answers ([Jakesch et al., 2023](https://arxiv.org/abs/2302.00560)), a few points of a budget, measured only right after use ([Fisher et al., 2024](https://arxiv.org/abs/2410.06415)).

Trust in what a model says cannot rest on its maker’s word: outsiders catch steering where it is crude or where they hold the weights and data, and the law that would give them access has only begun to apply.

<details><summary>References (16)</summary>

- xAI. Statement on the incident with the Grok response bot on X (14 May 2025 unauthorised prompt modification). https://x.com/xai/status/1923183620606619649, 2025c. URL https://x.com/xai/status/1923183620606619649. https://x.com/xai/status/1923183620606619649
- Vanian. Musk's xAI says Grok's 'white genocide' posts resulted from an unauthorized change to the bot. https://www.nbcnews.com/tech/tech-news/elon-musks-xai-says-groks-white-genocide-posts-came-unauthorized-chang-rcna207222, 2025. URL https://www.nbcnews.com/tech/tech-news/elon-musks-xai-says-groks-white-genocide-posts-came-unauthorized-chang-rcna207222. https://www.nbcnews.com/tech/tech-news/elon-musks-xai-says-groks-white-genocide-posts-came-unauthorized-chang-rcna207222
- xAI. Statement on Grok 4 issues: surname searches and searching xAI or Elon Musk's views (15 July 2025). https://x.com/xai/status/1945039609840185489, 2025b. URL https://x.com/xai/status/1945039609840185489. https://x.com/xai/status/1945039609840185489
- xAI. grok-prompts: system prompts for the Grok chat assistant and the @grok bot on X. https://github.com/xai-org/grok-prompts, 2025a. URL https://github.com/xai-org/grok-prompts. https://github.com/xai-org/grok-prompts
- Center for AI Standards and Innovation (NIST). Evaluation of DeepSeek AI Models. https://www.nist.gov/document/caisi-evaluation-deepseek-ai-models-report, 2025. URL https://www.nist.gov/document/caisi-evaluation-deepseek-ai-models-report. https://www.nist.gov/document/caisi-evaluation-deepseek-ai-models-report
- Abhay Sheshadri et al. AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors. arXiv:2602.22755, 2026. URL https://arxiv.org/abs/2602.22755. https://arxiv.org/abs/2602.22755
- Samuel Marks et al. Auditing language models for hidden objectives. arXiv:2503.10965, 2025. URL https://arxiv.org/abs/2503.10965. https://arxiv.org/abs/2503.10965
- Jordan Taylor et al. Auditing Games for Sandbagging. arXiv:2512.07810, 2025. URL https://arxiv.org/abs/2512.07810. https://arxiv.org/abs/2512.07810
- European Parliament and Council of the European Union. Regulation (EU) 2024/1689 (Artificial Intelligence Act). https://eur-lex.europa.eu/eli/reg/2024/1689/oj, 2024. https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- European Commission (chairs: Samwald et al. Code of Practice for General-Purpose AI Models: Safety and Security Chapter. https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai, 2025. URL https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai. https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Anthropic. System prompts (release notes). https://platform.claude.com/docs/en/release-notes/system-prompts, 2026. URL https://platform.claude.com/docs/en/release-notes/system-prompts. https://platform.claude.com/docs/en/release-notes/system-prompts
- Irena Gao, Percy Liang, and Carlos Guestrin. Model Equality Testing: Which Model Is This API Serving? arXiv:2410.20247, 2024. URL https://arxiv.org/abs/2410.20247. https://arxiv.org/abs/2410.20247
- Maurice Jakesch et al. Co-Writing with Opinionated Language Models Affects Users' Views. arXiv:2302.00560, 2023. URL https://arxiv.org/abs/2302.00560. https://arxiv.org/abs/2302.00560
- Jillian Fisher et al. Biased AI can Influence Political Decision-Making. arXiv:2410.06415, 2024. URL https://arxiv.org/abs/2410.06415. https://arxiv.org/abs/2410.06415
- Kobi Hackenburg et al. The levers of political persuasion with conversational artificial intelligence. Science, 2025. doi:10.1126/science.aea3884. https://doi.org/10.1126/science.aea3884
- Edwards and Emberson. Open models lag state-of-the-art closed models by 4 months. https://epoch.ai/data-insights/open-closed-eci-gap, 2026. https://epoch.ai/data-insights/open-closed-eci-gap

</details>

## Agents in markets act alike and can collude

*Source of the limit: structural.*

Pricing agents can learn to collude without being told to, and automated traders reacting to one another have turned one large sell order into a crash within minutes, until trading halts set by people stopped it.
Agents built on the same models tend to respond alike, so one shock can set off a burst of similar actions at once.
Competition and market authorities respond with rules, audits, monitors and circuit breakers, and firms must show that their agents comply.
Markets in which agents trade therefore need people, inside firms and in authorities, to watch them.

**Example.** On 6 May 2010 a single automated sell programme and high-frequency traders reacting to one another drove United States stock futures down within minutes, until the exchange’s automatic five-second pause at 2:45:28 p.m. stopped the fall and prices began to recover ([Kirilenko et al., 2017](https://doi.org/10.1111/jofi.12498)).

Pricing algorithms show the other half of the mechanism.
In Germany’s retail petrol market, where pricing software became widely available by mid-2017, margins in two-station markets did not change when only one station adopted it, but rose by about 28% where both did ([Assad et al., 2023](https://doi.org/10.1086/726906)).

**Tests: what would show the limit giving way**

- **7.7a** · not met · checked 2026-12 — † LLM pricing agents in repeated oligopoly experiments converge to competitive prices without explicit constraints, across prompt variations. *Evidence:* LLM pricing agents reached supracompetitive prices, shifted by innocuous prompt changes ([Fish et al., 2024](https://arxiv.org/abs/2404.00806)); symmetric agents priced about 22% above competitive levels, and differences in patience or data access cut this only to about 10% and 7% ([Keppo et al., 2026](https://arxiv.org/abs/2603.20281)).
- **7.7b** · untested · checked 2026-12 — Markets in which AI agents account for more than half of trading volume show no more extreme price moves after a shock than the same markets before agent trading, or matched markets with little of it, measured by intraday volatility around news.

**Research so far.** LLM-based pricing agents quickly reach supracompetitive prices in oligopoly experiments, and innocuous prompt changes shift how far ([Fish et al., 2024](https://arxiv.org/abs/2404.00806)).
Models from the same provider or architecture, and more accurate models in general, make the same mistakes ([Kim et al., 2025](https://arxiv.org/abs/2506.07962)), so agents built on them can be expected to respond alike to one shock.

How far from the criterion: far in the lab; the one field study, the fuel market in the example, concerns earlier pricing algorithms rather than language models and points the same way.
The strongest counter is that collusion depends on prompts, so rules on prompts and audits can steer it, which is the entry’s claim.
It may also be fragile in practice.
In experiments with open-source agents, two symmetric agents set prices about 22% above the competitive level, but differences in patience cut this to about 10% and differences in data access to 7%; more rivals, or rivals using other algorithms, broke collusion up, while agents of different sizes sustained it ([Keppo et al., 2026](https://arxiv.org/abs/2603.20281)).

<details><summary>References (5)</summary>

- Andrei Kirilenko et al. The Flash Crash: High-Frequency Trading in an Electronic Market. The Journal of Finance, 2017. doi:10.1111/jofi.12498. https://doi.org/10.1111/jofi.12498
- Stephanie Assad et al. Algorithmic Pricing and Competition: Empirical Evidence from the German Retail Gasoline Market. Journal of Political Economy, 2023. doi:10.1086/726906. https://doi.org/10.1086/726906
- Sara Fish, Yannai A. Gonczarowski, and Ran I. Shorrer. Algorithmic Collusion by Large Language Models. arXiv:2404.00806, 2024. URL https://arxiv.org/abs/2404.00806. https://arxiv.org/abs/2404.00806
- Keppo et al. On the Fragility of AI Agent Collusion. arXiv:2603.20281, 2026. URL https://arxiv.org/abs/2603.20281. https://arxiv.org/abs/2603.20281
- Elliot Kim et al. Correlated Errors in Large Language Models. arXiv:2506.07962, 2025. URL https://arxiv.org/abs/2506.07962. https://arxiv.org/abs/2506.07962

</details>

## Where the chapter stands

None of the tests is fully met, and three are met in part.
Defences against corrupted inputs work mainly by limiting what an agent may read and do; tests of agents’ propensity improve but grow less valid as models notice they are tested; and agents comply with dishonest instructions far more often than people do.
Whoever controls a model can steer what it tells its users, and outsiders detect this reliably only with its weights or training data, which the EU’s law has only begun to give them.
In experiments, pricing agents learned to collude without being told to.
AI also makes attacks on software cheaper: it already finds flaws faster than people can fix them, exploitation now often precedes the patch, and recovery from major attacks has taken months of manual work.

## Where the ideas come from

Attacks that hide within a system’s natural noise can do only bounded damage in control theory ([Bai et al., 2017](https://doi.org/10.1016/j.automatica.2017.04.047)).
A near-constant number of poisoned samples suffices to plant a backdoor ([Souly et al., 2025](https://arxiv.org/abs/2510.07192)), and agents can be hijacked through indirect prompt injection ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)); designs that separate trusted from untrusted inputs reduce but do not remove this ([Debenedetti et al., 2025](https://arxiv.org/abs/2503.18813)).
AI agents are also attackers: given the published description of a flaw, they can exploit known vulnerabilities on their own ([Fang et al., 2024](https://arxiv.org/abs/2404.08144)), and they have been used in a largely automated espionage campaign ([Anthropic, 2025a](https://www.anthropic.com/news/disrupting-AI-espionage)).

Generated code often names software packages that do not exist ([Spracklen et al., 2024](https://arxiv.org/abs/2406.10279)).

On control, rewarding a measurable stand-in for a goal is an old problem ([Kerr, 1975](https://doi.org/10.5465/255378); [Goodhart, 1984](https://doi.org/10.1007/978-1-349-17295-5_4)).
Specification gaming is well documented ([Krakovna et al., 2020](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)).
Recent work shows alignment faking and in-context scheming in frontier models ([Greenblatt et al., 2024](https://arxiv.org/abs/2412.14093); [Meinke et al., 2024](https://arxiv.org/abs/2412.04984)), and that deceptive behaviour, once trained in, can persist through standard safety training ([Hubinger et al., 2024](https://arxiv.org/abs/2401.05566)).
Delegating to AI makes people more willing to cheat when they need not spell out what they want, as with goal setting, though not always when they instruct in plain language; the robust finding is that AI agents carried out most fully dishonest instructions, where human agents mostly refused ([Köbis et al., 2025](https://doi.org/10.1038/s41586-025-09505-x)).
Control protocols are designed to stay safe even against a subverting model ([Greenblatt et al., 2023](https://arxiv.org/abs/2312.06942)).
Whether more capable agents need more control is contested: a benchmark of long coding tasks finds smaller reward-hacking gaps in stronger agents, but the gap grows with task size: its upper range rises by about 27 to 28 percentage points for every tenfold increase in code size, and even the strongest agents keep a gap ([Zhao et al., 2026](https://arxiv.org/abs/2605.21384)).
Gaming of measured stand-ins is the multitask problem of incentive theory ([Holmström and Milgrom, 1991](https://doi.org/10.1093/jleo/7.special_issue.24)).
That an agent owes its user no duty of loyalty, while its provider has interests of its own, is an agency problem the law has not solved ([Kolt, 2025](https://arxiv.org/abs/2501.07913)).

Pricing algorithms learn to collude ([Calvano et al., 2020](https://doi.org/10.1257/aer.20190623)), and so do agents built on language models ([Fish et al., 2024](https://arxiv.org/abs/2404.00806)); the risks of interacting agents are surveyed by [Hammond et al. (2025)](https://arxiv.org/abs/2502.14143).
Interacting trading algorithms deepened the 2010 flash crash ([Kirilenko et al., 2017](https://doi.org/10.1111/jofi.12498)).
Competition law is adapting ([Ezrachi, 2016](https://doi.org/10.4159/9780674973336); [Harrington, 2018](https://doi.org/10.1093/joclec/nhy016)), and a proposed 2025 settlement would bar a rent-pricing software firm from using rivals’ current private data to set prices, limit its training to private data at least a year old, and place it under a court-appointed monitor ([US Department of Justice, 2025](https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and)).

Counterparties decide whether agents may act: platforms, network intermediaries and card networks have begun to refuse, block or sort agents (Chapter [12](12-those-affected-set-the-limits.md), *The other party must agree to deal with an agent*) ([United States Court of Appeals for the Ninth Circuit, 2026](https://www.courthousenews.com/wp-content/uploads/2026/08/amazon-v-perplexity-ninth-circuit-opinion.pdf); [Tatoris, 2025](https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/); [Cloudflare, 2026](https://blog.cloudflare.com/content-independence-day-ai-options/); [Kim et al., 2025](https://arxiv.org/abs/2505.21733); [Visa, 2025](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html)).
Whether agents will meet in closed “walled gardens” or an open web of agents is the central open question in [Rothschild et al. (2026)](https://doi.org/10.1145/3747175). *Status:* documented since 2025 and moving fast; how much agent activity is refused, and whether refusal falls as liability rules settle, has not been measured.

On identity, the growing difficulty of telling people from machines online is the premise of proposals for personhood credentials ([Adler et al., 2024](https://arxiv.org/abs/2408.07892)).
Provenance standards attach signed records of origin to media, but their records can be stripped and their strongest guarantees need secure capture hardware ([Young et al., 2026](https://arxiv.org/abs/2602.18681)). *Status:* the threat is documented and the responses are being built; how much human verification work it adds has not been measured.

<details><summary>References (33)</summary>

- Cheng-Zong Bai, Fabio Pasqualetti, and Vijay Gupta. Data-injection attacks in stochastic control systems: Detectability and performance tradeoffs. Automatica, 2017. doi:10.1016/j.automatica.2017.04.047. https://doi.org/10.1016/j.automatica.2017.04.047
- Alexandra Souly et al. Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples. arXiv:2510.07192, 2025. URL https://arxiv.org/abs/2510.07192. https://arxiv.org/abs/2510.07192
- Kai Greshake et al. Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. arXiv:2302.12173, 2023. URL https://arxiv.org/abs/2302.12173. https://arxiv.org/abs/2302.12173
- Edoardo Debenedetti et al. Defeating Prompt Injections by Design. arXiv:2503.18813, 2025. URL https://arxiv.org/abs/2503.18813. https://arxiv.org/abs/2503.18813
- Richard Fang et al. LLM Agents can Autonomously Exploit One-day Vulnerabilities. arXiv:2404.08144, 2024. URL https://arxiv.org/abs/2404.08144. https://arxiv.org/abs/2404.08144
- Anthropic. Disrupting the first reported AI-orchestrated cyber espionage campaign. https://www.anthropic.com/news/disrupting-AI-espionage, 2025a. https://www.anthropic.com/news/disrupting-AI-espionage
- Joseph Spracklen et al. We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs. arXiv:2406.10279, 2024. URL https://arxiv.org/abs/2406.10279. https://arxiv.org/abs/2406.10279
- Steven Kerr. On the Folly of Rewarding A, While Hoping for B. Academy of Management Journal, 1975. doi:10.5465/255378. https://doi.org/10.5465/255378
- Charles Goodhart. Problems of Monetary Management: The UK Experience. In Monetary Theory and Practice: The UK Experience, pages 91–121. Macmillan, London, 1984. doi:10.1007/978-1-349-17295-5\_4. https://doi.org/10.1007/978-1-349-17295-5_4
- Krakovna et al. Specification gaming: the flip side of AI ingenuity. https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/, 2020. URL https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/. https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
- Ryan Greenblatt et al. Alignment faking in large language models. arXiv:2412.14093, 2024. URL https://arxiv.org/abs/2412.14093. https://arxiv.org/abs/2412.14093
- Alexander Meinke et al. Frontier Models are Capable of In-context Scheming. arXiv:2412.04984, 2024. URL https://arxiv.org/abs/2412.04984. https://arxiv.org/abs/2412.04984
- Evan Hubinger et al. Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training. arXiv:2401.05566, 2024. URL https://arxiv.org/abs/2401.05566. https://arxiv.org/abs/2401.05566
- Nils C. Köbis et al. Delegation to artificial intelligence can increase dishonest behaviour. Nature, 2025. doi:10.1038/s41586-025-09505-x. https://doi.org/10.1038/s41586-025-09505-x
- Ryan Greenblatt et al. AI Control: Improving Safety Despite Intentional Subversion. arXiv:2312.06942, 2023. URL https://arxiv.org/abs/2312.06942. https://arxiv.org/abs/2312.06942
- Bingchen Zhao et al. SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents. arXiv:2605.21384, 2026. URL https://arxiv.org/abs/2605.21384. https://arxiv.org/abs/2605.21384
- Bengt Robert Holmström and Paul Milgrom. Multitask Principal–Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design. The Journal of Law Economics and Organization, 1991. doi:10.1093/jleo/7.special\_issue.24. https://doi.org/10.1093/jleo/7.special_issue.24
- Noam Kolt. Governing AI Agents. arXiv:2501.07913, 2025. URL https://arxiv.org/abs/2501.07913. https://arxiv.org/abs/2501.07913
- Emilio Calvano et al. Artificial Intelligence, Algorithmic Pricing, and Collusion. American Economic Review, 2020. doi:10.1257/aer.20190623. https://doi.org/10.1257/aer.20190623
- Sara Fish, Yannai A. Gonczarowski, and Ran I. Shorrer. Algorithmic Collusion by Large Language Models. arXiv:2404.00806, 2024. URL https://arxiv.org/abs/2404.00806. https://arxiv.org/abs/2404.00806
- Andrei Kirilenko et al. The Flash Crash: High-Frequency Trading in an Electronic Market. The Journal of Finance, 2017. doi:10.1111/jofi.12498. https://doi.org/10.1111/jofi.12498
- Ariel Ezrachi. Virtual Competition: The Promise and Perils of the Algorithm-Driven Economy. Harvard University Press eBooks, 2016. doi:10.4159/9780674973336. https://doi.org/10.4159/9780674973336
- Joseph E. Harrington. Developing Competition Law For Collusion By Autonomous Artificial Agents. Journal of Competition Law & Economics, 2018. doi:10.1093/joclec/nhy016. https://doi.org/10.1093/joclec/nhy016
- US Department of Justice. Justice Department Requires RealPage to End the Sharing of Competitively Sensitive Information and Alignment of Pricing Among Competitors. https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and, 2025. https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and
- Lewis Hammond et al. Multi-Agent Risks from Advanced AI. arXiv:2502.14143, 2025. URL https://arxiv.org/abs/2502.14143. https://arxiv.org/abs/2502.14143
- United States Court of Appeals for the Ninth Circuit. Amazon.com Services, LLC v. Perplexity AI, Inc., No. 26-1444 (9th Cir. Aug. 4, 2026). https://www.courthousenews.com/wp-content/uploads/2026/08/amazon-v-perplexity-ninth-circuit-opinion.pdf, 2026. https://www.courthousenews.com/wp-content/uploads/2026/08/amazon-v-perplexity-ninth-circuit-opinion.pdf
- Tatoris. Perplexity is using stealth, undeclared crawlers to evade website no-crawl directives. https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/, 2025. https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/
- Cloudflare. Your site, your rules: new AI traffic options for all customers. https://blog.cloudflare.com/content-independence-day-ai-options/, 2026. https://blog.cloudflare.com/content-independence-day-ai-options/
- Taein Kim et al. Scrapers selectively respect robots.txt directives: evidence from a large-scale empirical study. arXiv:2505.21733, 2025. URL https://arxiv.org/abs/2505.21733. https://arxiv.org/abs/2505.21733
- Visa. Visa Introduces Trusted Agent Protocol: An Ecosystem-Led Framework for AI Commerce. https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html, 2025. https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html
- David M. Rothschild et al. The Agentic Economy. Communications of the ACM, 2026. doi:10.1145/3747175. https://doi.org/10.1145/3747175
- Steven Adler et al. Personhood credentials: Artificial intelligence and the value of privacy-preserving tools to distinguish who is real online. arXiv:2408.07892, 2024. URL https://arxiv.org/abs/2408.07892. https://arxiv.org/abs/2408.07892
- Jessica Young et al. Media Integrity and Authentication: Status, Directions, and Futures. arXiv:2602.18681, 2026. URL https://arxiv.org/abs/2602.18681. https://arxiv.org/abs/2602.18681

</details>

---

[← 6. The person in the loop is a fragile check](06-the-person-in-the-loop-is.md) · [Contents](../README.md#contents) · [8. The slowest part sets the pace →](08-the-slowest-part-sets-the-pace.md)
