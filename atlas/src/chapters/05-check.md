---
kind: chapter
title: Trust must be earned outside the AI
labels:
- ch:check
---
Output must be checked, and a check is only as good as what it rests on. Where checking is costly, people rely on signals instead: that work was costly to make, that a person is who they seem, that a product does what its maker claims. Cheap AI output weakens all three, so the check falls back on something outside the AI.

{{entry verification-needs-an-independent-anchor}}

{{entry stakes-rise-with-reach}}

{{entry rare-failures-cannot-be-ruled-out-by-testing-alone}}

{{entry ai-does-not-reliably-know-when-it-is-wrong}}

{{entry reliability-falls-with-length-and-repetition}}

{{entry cheap-output-stops-signalling-quality}}

{{entry people-rarely-check-what-ai-tells-them}}

{{entry when-faking-is-cheap-presence-becomes-proof}}

{{entry capability-claims-come-from-those-who-need-them-believed}}

{{entry across-the-economy-judging-work-keeps-gaining-on-producing-work}}

## Where the chapter stands

Where answers can be checked formally, AI is close to checking AI, and that part of the chapter is shrinking. Where they cannot, errors grow more correlated with capability, rare failures take years of evidence to rule out, models do not know reliably when they are wrong, and cheap output erodes the signals people used. Of those tests, one is met in part; the others are not met or not yet run. People who get answers from AI rarely check them: when the AI is wrong they end up less accurate than people with no help, and they follow its sources less often than they follow ordinary search results; showing doubt in the answer brings some checking back. Across the economy, occupations that judge work have kept gaining on those that produce it, a trend older than generative AI, and nobody counts the people paid to check AI output. Signals of identity erode too: cheap fakes are moving trust about identity to channels that are hard to fake, and how much human verification work this adds has not been measured. Frontier capability claims, where outside graders exist, have mostly held in direction, often for a costlier or unreleased version; for a firm, the claim that counts is the one it has tested on its own work.

## Where the ideas come from

Verification as the cost that does not fall is the central argument of @catalini2026some, the closest work to this atlas. An AI judge no better than the model it evaluates can save at most a factor of two in human labels [@dorner2024limits]. Agreement among AI judges overstates the evidence because their errors are dependent [@hossain2026agreement; @yue2026taught]. That the value of a decision rises with the resources it steers is classical [@rosen1982authority], and chief-executive pay rises with firm size [@gabaix2008has]. The value of keeping options open under irreversibility is the real-options literature [@henry1974investment; @dixit1994investment].

The statistics of ultra-high reliability are settled: life-critical reliability cannot be demonstrated by testing [@butler1993infeasibility; @kalra2016driving], and accidents in tightly coupled systems are normal [@perrow1999normal].

AI collapses written signals in some labour markets [@galdin2025making]. In experiments, it made screening of job applicants and start-up pitches 4–9% less accurate, though for senders from non-English-speaking countries screening became more accurate, because there ChatGPT helped experts more than non-experts [@cowgill2026does]. Liability may be the last costly signal [@bauer2026last].

Model judges, like crowd raters, rank longer answers with minor factual errors above short correct ones [@wu2023style], and models tend to tell users what they want to hear [@sharma2023towards].

The strongest counter to this chapter is AI that checks AI: debate between models [@irving2018ai], weak models supervising strong ones [@burns2023weak], AI critics that find bugs humans miss [@mcaleese2024llm], and formal verification of generated code [@dalrymple2024towards; @bursuc2025benchmark]. Where work can be specified formally, this moves the human check to the specification rather than removing it. The counter-literature itself concedes limits: the success of oversight falls as the capability gap between overseer and overseen grows [@engels2025scaling], and monitoring a model's reasoning is a fragile opportunity [@korbak2025chain]. In an audit for hidden objectives, human teams with access to a model's weights and training data succeeded, while a team with access only through the interface did not [@marks2025auditing]. In a practitioner survey, most teams evaluated their agents mainly by people (Chapter [[ch:fit]]) [@pan2025measuring], and AI legal research tools still gave wrong answers in a sizeable share of queries [@magesh2025hallucinationfree].

The strongest recent case for a chain that ends without people is mathematics: the 2026 Lean proof of the Riemann hypothesis found with Claude, told in the entry [[verification-needs-an-independent-anchor]] [@alpoge2026remark]. Trust in high-stakes uses can be built, as the screening and driving records in the entry [[rare-failures-cannot-be-ruled-out-by-testing-alone]] show [@eisemann2025nationwide; @kusano2025comparison]. This weakens the claim that rare failures cannot be handled, and shifts it to the cost and time of building the evidence.

Even a well-calibrated language model must make up some facts, about as often as facts appear only once in its training data [@kalai2023calibrated]; training and evaluation reward confident guesses over admitting doubt, so errors often come without warning [@kalai2025language]. Success on every one of several repeated tries falls far below success on one try [@yao2024bench], performance drops when a task is revealed over several turns instead of all at once (Chapter [[ch:purpose]]) [@laban2025llms], and multi-agent systems fail in recurring ways [@cemri2025multi].

On identity, the growing difficulty of telling people from machines online is the premise of proposals for personhood credentials [@adler2024personhood]. Provenance standards attach signed records of origin to media, but their records can be stripped and their strongest guarantees need secure capture hardware [@young2026media]. The threat is documented and the responses are being built; how much human verification work it adds has not been measured.
