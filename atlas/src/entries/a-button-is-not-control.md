---
id: a-button-is-not-control
title: A stop button is not control
source: structural
---
Putting a person in the loop to press a button does not give them control. If they lack the time, information or authority to overrule the AI, blaming them when things go wrong makes them a crumple zone, not an overseer. Real answerability needs real oversight, and that costs more.

## Example

In the 2018 Uber crash in Tempe, the self-driving system relied on the safety driver to brake, and Uber lacked adequate measures against the drivers' complacency. Prosecutors found “no basis for criminal liability” for Uber and sent the driver's case back for review of criminal charges [@polk2019letter; @board2019collision; @elish2019moral]: the person at the button, not the firm that designed the system, was left facing possible criminal charges.

At Three Mile Island in 1979 the control room had no direct reading of the cooling water level: the automated system had it, but the operators had to infer it from another tank, which stayed full and misled them. Believing there was too much water, they shut off the emergency pumps the automatic system had started, and over a third of the core melted. Headlines blamed “human error”, and the presidential commission wrote that, “except for human failures”, the accident would have been a minor incident [@elish2019moral].

## Tests

1. **not met** Field studies of deployed human oversight show that overseers overturn most of the AI's wrong decisions while overturning few correct ones, so the person adds accuracy rather than a signature.
   - Evidence: A review of 41 oversight policies finds that people generally cannot perform the oversight asked of them and that their overrides are typically wrong; this is a close proxy, not a field study at scale, and some screening staff did correct errors [@green2022flaws].
   - Basis: Green's review finds that people generally cannot oversee algorithms reliably and that their overrides are typically incorrect; this is a close proxy, not a single field study at scale. A counter-case: Allegheny screening staff overrode many algorithmic errors (Green, p. 8).
   - Sources: @green2022flaws
2. **not met** Courts and regulators assign blame by actual control (time, information, authority), and decline to blame operators who lacked it.
   - Evidence: After Tempe, prosecutors found no basis for charging Uber while the operator's case went to criminal review [@polk2019letter], though the NTSB named Uber's ineffective oversight a contributing factor [@board2019collision]; oversight policies shift accountability to relatively powerless frontline operators [@green2022flaws]; in aviation the pilot in command is the final authority, as courts have consistently upheld [@elish2019moral]; and Britain's Act tying blame to control (ss. 34–36, 47) is not yet in force (s. 99) [@parliament2024automated].
   - Basis: In the Tempe case the operator faced criminal review while the firm, whose ineffective oversight was a contributing factor, was cleared. Oversight policies shift accountability to relatively powerless frontline operators (Green, p. 9); in aviation the pilot in command is the final authority under 14 CFR 91.3, and courts have consistently upheld this (Elish, p. 10). The UK Automated Vehicles Act 2024 would make the user-in-charge immune for the way the vehicle drives and sanction the firm (ss. 34-36, 47), but it is not yet in force (s. 99).
   - Sources: @board2019collision, @elish2019moral, @green2022flaws, @polk2019letter, @parliament2024automated

## Research so far

A review of 41 policies requiring human oversight of government algorithms, set against the research on how people use algorithms, found that people generally cannot perform the oversight asked of them, and that the policies legitimise flawed tools as a result [@green2022flaws]. The Tempe crash fits the moral crumple zone [@elish2019moral]. The NTSB named the operator's distraction as the probable cause, and the company's ineffective oversight of operators as a contributing factor [@board2019collision]. The AI Act now requires that high-risk systems can be “effectively overseen” and that overseers can override them [@parliament2024regulation]. Britain has gone further for driving: the user-in-charge of an authorised self-driving vehicle commits no offence arising from the way it drives, but the Act is not yet in force [@parliament2024automated].

The law has started to require real oversight, which is the entry's point, but no field evidence found meets the first criterion at scale, and the British rule that ties blame to control is not yet in force, so the second is not met either. Real answerability still costs more than a button.
