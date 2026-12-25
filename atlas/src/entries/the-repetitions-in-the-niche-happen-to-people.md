---
id: the-repetitions-in-the-niche-happen-to-people
title: In a niche, the experience builds up in people, not in data
source: structural
---
A team that has done a task a hundred times has met the exceptions that general data rarely contain, and has learned which of them matter; some of this cannot be put into words. General capability does not supply it; repetition with feedback in the niche does. Where those repetitions happen only to people, as in surgery or field service, those people stay needed. Where an AI system gathers them in use, the advantage passes to whoever runs it, not to AI in general. This entry covers who has met the niche's exceptions, not whether a model could learn them in use.

## Example

In a study of 7,765 prostate cancer patients operated on by 72 surgeons, the cancer came back within five years in 18% of patients whose surgeon had done 10 earlier operations, against 11% for surgeons with 250; the gain did not level off until about 250 operations, and the authors could not yet say which techniques made the difference [@vickers2007surgical].

Such skill is specific and fades. In hip replacements at one US university hospital, even experienced surgeons took at least 32.4% longer the first time they used certain new versions of a device, and when the gap between uses of one version grew from its median to its 75th percentile, operations took about 3.4% longer [@ramdas2017variety].

Where the repetitions are recorded, they can be passed on, and the gain goes to whoever holds the record. At a large software firm's customer support, an assistant fine-tuned on the conversations of the firm's top agents, including how they calmed tense customers and asked clarifying questions, raised the issues resolved per hour by 15% on average and by about 30% for less skilled and less experienced agents; with it, agents of two months did as well as agents of more than six months without it [@brynjolfsson2025generative].

## Tests

1. **untested** An autonomous system performs a niche procedure in vivo (on a living patient or in the field), for example surgery or field repair, after learning from its own repetitions. Complication or failure rates match those of experienced specialists across the full mix of real cases, including the rare exceptions.
   - Basis: SRT-H completed the clipping-and-cutting step on 8 of 8 unseen gallbladders, but ex vivo, with a person doing the dissection and reloading clips, and without comparing complication rates; no in vivo test against specialists exists.
   - Sources: @kim2025srt
## Research so far

Experience in the niche matters for people, and systems are starting to capture it in narrow settings. Surgeons' experience with the same task improves their performance more than related experience, and it is more specific to the firm [@kc2012accumulating]. On the machine side, an autonomous surgical system trained on 16,000 trajectories (about 17 hours) from 34 ex vivo gallbladders (removed from the body) completed all 17 tasks of the clipping-and-cutting step of gallbladder removal on 8 unseen ex vivo gallbladders without intervention in its decisions, after a person had dissected the tissue and with a person reloading the clips [@kim2025srt]. This is strong counter-evidence, but it is ex vivo and covers eight cases. The customer-service assistant of the example spread the tacit practice of the best workers in the same way [@brynjolfsson2025generative]. In both cases, the depth comes from repetitions in the niche that someone collected, which supports the scope of the entry: the advantage passes to whoever runs the system.

For learning from one's own practice, the best system on the 2026 Continual Learning Exam cleared under half of its levels [@zhao2026continual]. The in-vivo criterion is untested: the surgical system worked on eight gallbladders outside the body.
