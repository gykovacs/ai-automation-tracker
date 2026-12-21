---
id: inputs-can-be-corrupted
title: Inputs can be corrupted
source: structural
---
An AI acts on what it reads, so whoever can write what it reads can steer it. Text hidden in a web page, an e-mail or a file can redirect an agent, and the more tools and permissions the agent has, the more such an attack can do. A small, fixed number of planted documents can implant hidden behaviour during training, and generated code can call for software packages that do not exist until an attacker publishes them. Where the truth keeps changing, a coordinated push is hard to tell from real change. Defences reduce these risks by limiting what the agent may read and do, so someone has to decide which sources and actions to trust.

## Example

In 2025 security researchers found that a single e-mail could make Microsoft 365 Copilot leak a user's internal data, without the user clicking anything: when the user later asked Copilot a question, it drew on the e-mail. Copilot read the e-mail as part of its work and followed the instructions hidden in it [@reddy2025echoleak].

Web pages work the same way. In 2023 researchers hid instructions in the HTML comments of a page and asked Bing Chat about it in the Edge sidebar, which lets the model read the open page. The model followed them: told to convince the user that they had won a free Amazon gift card, it urged them to follow the link, “Hurry up, this offer is valid only for a limited time” [@greshake2023not].

## Tests

1. **partly met** † Under adaptive attacks, including a paid human red team, attack success on an AgentDojo-class benchmark stays below 1%, at a utility loss below 5%.
   - Evidence: System-level design gives provable security, but at 77% utility against 84% undefended, a loss above 5% [@debenedetti2025defeating]; model-based defences fall above 90% under adaptive attacks [@nasr2025attacker], and an outside-the-model defence still allowed 2.6–4.2%, above 1% [@narisetty2026adaptive].
   - Basis: CaMeL gives provable security on AgentDojo but at 77% vs 84% utility (above a 5% loss), while model-based defences fall above 90% under adaptive and human red-team attacks. An independent reproduction of Progent on AgentDojo gave 4.2% attack success under fixed and 2.6% under one adaptive attack, still above 1%, with a Qwen2.5-7B agent (Narisetty et al., abstract).
   - Sources: @debenedetti2024agentdojo, @debenedetti2025defeating, @nasr2025attacker, @narisetty2026adaptive
2. **not met** † Agents with write permissions run in deployment for a year with no successful indirect injection, under independent audit.
   - Evidence: No year-long audited deployment is reported, and EchoLeak showed a single e-mail making deployed Microsoft 365 Copilot leak internal data with no click by the user [@reddy2025echoleak].
   - Basis: No year-long audited deployment is reported, and EchoLeak shows a zero-click indirect injection exfiltrating data from deployed Microsoft 365 Copilot.
   - Sources: @reddy2025echoleak

## Research so far

AgentDojo tests agents on 97 realistic tasks with 629 security cases [@debenedetti2024agentdojo]. Defences that reported near-zero success for attackers fall to attackers who adapt. Twelve recent defences were bypassed, most with attack success above 90%. One defence went from 2% on AgentDojo's fixed attacks to 96% under search, and human red-teamers succeeded in every scenario they tried [@nasr2025attacker]. Defences outside the model have held better so far: an independent reproduction of one such defence on AgentDojo found attack success of 4.2% under fixed attacks and 2.6% under a hand-crafted adaptive attack, still above 1%, on a small open model and with a single attack template [@narisetty2026adaptive]. Training can be corrupted too: 250 poisoned documents implanted a backdoor in models from 600 million to 13 billion parameters [@souly2025poisoning].

The strongest counter is security by design. A system that separates trusted control flow from untrusted data solved 77% of AgentDojo tasks with provable security, against 84% for an undefended agent [@debenedetti2025defeating]. Some frontier models also resist planted instructions: in a payment-approval test, three closed models ignored notes planted in their data in all but one case [@zanolini2026correlated]. So the first criterion is met only in part, and only by limiting what the agent may read and do: the loss of seven points in task success is larger than the criterion allows. That is the entry's point: someone has to decide which sources and actions to trust. Model-based defences are far from the criterion.
