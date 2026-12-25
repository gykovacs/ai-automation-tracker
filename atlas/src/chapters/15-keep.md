---
kind: chapter
title: Systems must be kept working
labels:
- ch:keep
---
A result that is done must also stay done, and the gaps of an automated process show only over time, after the adjustments people made have stopped. Someone has to keep it working. The real process differs from the written one, information is lost between layers, a small centre cannot answer every disturbance, what AI builds must be maintained, and the checks on it go stale as the models beneath it change.

{{entry automating-the-written-process-stops-the-unwritten}}

{{entry layers-lose-information}}

{{entry a-small-centre-cannot-answer-every-disturbance}}

{{entry old-systems-must-keep-running-while-they-are-replaced}}

{{entry what-ai-builds-must-be-maintained}}

{{entry checks-go-stale}}

## Where the chapter stands

The human work shifts to keeping the system in step: doing the unrecorded part of the process, carrying information across layers, answering disturbances no rule foresaw, keeping old systems running while they are replaced, and maintaining what AI builds. Old systems cut both ways: AI already writes most of the code in some migrations of modern code, but in the cases read, people still review the changes, find the funding and decide when to switch over. Checks go stale too: providers give no contractual guarantee of behaviour across model updates, and cheap revalidation has not been shown. Fewer than half of the EU firms that considered AI cite incompatible old systems as a reason not to use it, so that test is met: old systems slow adoption less than expertise, privacy and legal doubt do. Most other tests are unmet or untested; automatic faithfulness raters meet their test in part, when each claim is checked against a short passage, and the one trial on maintenance found no penalty, but over one session rather than the year its test asks.

## Where the ideas come from

Work as done differs from work as imagined [@hollnagel2014safety], much of it is invisible work of keeping things in step [@star1999layers], and plans guide situated action rather than describe it [@suchman2007human].

That a controller can counter only as much variety of disturbance as it can itself express is Ashby's law of requisite variety [@ashby1956introduction]; a related theorem says that the best and simplest regulator of a system must contain a model of it [@conant1970every]. Recursive organisation, in which autonomous lower units absorb most of the variety, is Beer's answer to it [@beer1984viable], and bounded rationality is Simon's [@simon1955behavioral]. The trade-off between span of control and number of layers is a theme of the economics of hierarchies [@garicano2000hierarchies]. The closest recent work recasts the span of control as a *span of evaluation*: the review demand that accountable people can absorb with their expertise, authority and attention. Agents may take over execution and much of the evaluation, but the cases they cannot settle return to the same reviewers, so adding one delegated activity can force a firm to restrict delegation in another even when the AI performs no worse; the argument is stated as propositions, without data [@baumann2026agentic]. Earlier quantitative limits on how many autonomous agents one person can supervise come from human–robot interaction [@crandall2005validating; @cummings2008predicting]. Opponents point to evidence that AI investment grew firms and raised industry concentration [@babina2023artificial]. In one model AI compresses coordination, but spans of control stay bounded as long as consequential decisions keep a cost per link that AI cannot remove [@farach2026ai].

Systems built on learned models accumulate hidden technical debt [@sculley2015hidden], and an AI coding tool raised code complexity and warnings that persisted after its speed gain faded [@he2025speed].
