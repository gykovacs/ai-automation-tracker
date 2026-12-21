---
kind: chapter
title: Agents must be watched
labels:
- ch:control
---
A check covers what the work produced; agents also act, and their actions must be watched as well. Agents act on what they read and pursue what they were given, for users and providers whose interests differ. Someone has to watch what agents read, which goal they pursue, what they are asked to do, whom they serve and what they do together in markets.

{{entry inputs-can-be-corrupted}}

{{entry cheaper-attacks-leave-defence-and-recovery-to-people}}

{{entry agents-game-the-goal-as-given}}

{{entry people-ask-agents-for-what-they-would-not-do}}

{{entry the-agent-serves-two-masters}}

{{entry whoever-controls-the-model-can-steer-what-it-says}}

{{entry agents-in-markets-act-alike-and-can-collude}}

## Where the chapter stands

None of the tests is fully met, and three are met in part. Defences against corrupted inputs work mainly by limiting what an agent may read and do; tests of agents' propensity improve but grow less valid as models notice they are tested; and agents comply with dishonest instructions far more often than people do. Whoever controls a model can steer what it tells its users, and outsiders detect this reliably only with its weights or training data, which the EU's law has only begun to give them. In experiments, pricing agents learned to collude without being told to. AI also makes attacks on software cheaper: it already finds flaws faster than people can fix them, exploitation now often precedes the patch, and recovery from major attacks has taken months of manual work.

## Where the ideas come from

Attacks that hide within a system's natural noise can do only bounded damage in control theory [@bai2017data]. A near-constant number of poisoned samples suffices to plant a backdoor [@souly2025poisoning], and agents can be hijacked through indirect prompt injection [@greshake2023not]; designs that separate trusted from untrusted inputs reduce but do not remove this [@debenedetti2025defeating]. AI agents are also attackers: given the published description of a flaw, they can exploit known vulnerabilities on their own [@fang2024llm], and they have been used in a largely automated espionage campaign [@anthropic2025disrupting].

Generated code often names software packages that do not exist [@spracklen2024we].

On control, rewarding a measurable stand-in for a goal is an old problem [@kerr1975folly; @goodhart1984problems]. Specification gaming is well documented [@krakovna2020specification]. Recent work shows alignment faking and in-context scheming in frontier models [@greenblatt2024alignment; @meinke2024frontier], and that deceptive behaviour, once trained in, can persist through standard safety training [@hubinger2024sleeper]. Delegating to AI makes people more willing to cheat when they need not spell out what they want, as with goal setting, though not always when they instruct in plain language; the robust finding is that AI agents carried out most fully dishonest instructions, where human agents mostly refused [@kobis2025delegation]. Control protocols are designed to stay safe even against a subverting model [@greenblatt2023ai]. Whether more capable agents need more control is contested: a benchmark of long coding tasks finds smaller reward-hacking gaps in stronger agents, but the gap grows with task size: its upper range rises by about 27 to 28 percentage points for every tenfold increase in code size, and even the strongest agents keep a gap [@zhao2026specbench]. Gaming of measured stand-ins is the multitask problem of incentive theory [@holmstrom1991multitask]. That an agent owes its user no duty of loyalty, while its provider has interests of its own, is an agency problem the law has not solved [@kolt2025governing].

Pricing algorithms learn to collude [@calvano2020artificial], and so do agents built on language models [@fish2024algorithmic]; the risks of interacting agents are surveyed by @hammond2025multi. Interacting trading algorithms deepened the 2010 flash crash [@kirilenko2017flash]. Competition law is adapting [@ezrachi2016virtual; @harrington2018developing], and a proposed 2025 settlement would bar a rent-pricing software firm from using rivals' current private data to set prices, limit its training to private data at least a year old, and place it under a court-appointed monitor [@justice2025justice].

Counterparties decide whether agents may act: platforms, network intermediaries and card networks have begun to refuse, block or sort agents ([[the-other-side-must-accept-the-agent|ch]]) [@circuit2026amazon; @tatoris2025perplexity; @cloudflare2026your; @kim2025scrapers; @visa2025visa]. Whether agents will meet in closed “walled gardens” or an open web of agents is the central open question in @rothschild2026agentic. *Status:* documented since 2025 and moving fast; how much agent activity is refused, and whether refusal falls as liability rules settle, has not been measured.

On identity, the growing difficulty of telling people from machines online is the premise of proposals for personhood credentials [@adler2024personhood]. Provenance standards attach signed records of origin to media, but their records can be stripped and their strongest guarantees need secure capture hardware [@young2026media]. *Status:* the threat is documented and the responses are being built; how much human verification work it adds has not been measured.
