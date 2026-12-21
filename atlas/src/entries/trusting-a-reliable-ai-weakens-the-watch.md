---
id: trusting-a-reliable-ai-weakens-the-watch
title: Trusting a reliable AI weakens the watch
source: structural
---
People who monitor a system that is usually right learn to trust it, look less closely and lose track of what it is doing. So the rare error, the one the check is for, is the one most likely to pass. Keeping the check real takes active work: rotating tasks, planting known errors, making people do some of the work themselves, and all of that costs human time. This entry covers attention to the AI's output while it is in use, not loss of the skill itself.

## Example

In 2024 the US road-safety regulator closed its inquiry into Tesla's Autopilot. It found 211 crashes in which the car hit something an attentive driver had time to avoid or mitigate, and at least 13 with deaths. Autopilot “invited greater driver confidence” while doing too little to keep drivers attentive [@administration2024odi].

The pattern predates AI. In June 1995 the cruise ship *Royal Majesty*, with 1,509 people on board, ran aground near Nantucket about 17 miles from where its officers thought it was. About 52 minutes after it left Bermuda the GPS antenna cable had come loose and the receiver had fallen back to dead reckoning, and for more than 34 hours none of the officers noticed. The NTSB named as probable cause the officers' “overreliance on the automated features” of the bridge system, and concluded that because the GPS had been reliable for three and a half years they may have thought cross-checking it against a second position source unnecessary [@board1997grounding].

## Tests

1. **untested** In a deployed oversight set-up, overseers still detect at least 90% of planted errors after twelve months, while the AI's own accuracy rises. The study reports the human time this takes.
   - Basis: No study plants errors in a deployed oversight set-up over twelve months; Kale et al. and Eisemann et al. do not test it.
   - Sources: @kale2025reliable, @eisemann2025nationwide
## Research so far

The field record shows the effect. In the 2018 Tempe crash, the NTSB named the lack of adequate measures against automation complacency as a contributing factor [@board2019collision]. The EU AI Act now requires that overseers of high-risk systems be enabled to stay aware of automation bias [@parliament2024regulation], which writes the problem into law but does not solve it. The same pattern appears when AI checks AI: a cheap verifier let through a growing share of a stronger model's errors [@rajput2026cheap]. And an agent that knows it is monitored degrades the monitor's reliability more than extra information helps the monitor [@kale2025reliable].

The counter-evidence is that well-designed combinations work. In the German screening programme, a larger share of the recalls by radiologists using AI were cancers (17.9% against 14.9%) [@eisemann2025nationwide]. Sending only cases the monitor had already flagged to human reviewers raised detection by about 15 percentage points, from 21% to 36%, at a 1% false-positive rate [@kale2025reliable]. Neither study tests the criterion of planted errors over a long period. No study that does has been found. The entry stands; its cost, the human time for active checking, is unmeasured.
