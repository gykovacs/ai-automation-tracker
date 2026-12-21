<p align="center">
  <img src="docs/banner.svg" alt="Someone Has to Check: An Atlas of the Limits of Full Automation by AI. Every entry of the atlas as a hexagon, striped by the status of its tests." width="100%">
</p>

<p align="center">
  <b><a href="https://gykovacs.github.io/ai-automation-tracker/">Explore the AI Automation Tracker</a></b> ·
  <a href="#contents">Read it here</a> ·
  <a href="site/pdf/someone-has-to-check.pdf">PDF</a> ·
  <a href="https://gykovacs.github.io/ai-automation-tracker/#map">See the map</a> ·
  <a href="#help-improve-it">Help improve it</a>
</p>

---

> **The transition to an economy in which AI does much of the work is under way, and most of what we know about it
> comes from those who build and sell AI.**
>
> This atlas argues that full automation by AI could fall short, for reasons that are easy to miss, and it says,
> for every one of them, **what would prove it wrong**.

It is an **atlas and a tracker**. Each of its **95 entries** names one limit on handing work to AI, gives real
cases, sets out the **tests** that would show the limit giving way, and reports the **research so far**, including
the strongest evidence against it. Each of the **231 tests** carries its status as research stands, and the atlas is
meant to change as the evidence does.

## Contents

The whole atlas can be read here on GitHub, chapter by chapter; open a part to see its chapters and entries.
Every citation links to the work itself.

<!-- contents:start -->
**[Introduction](read/00-introduction.md)**

<details>
<summary><b>Part I. What is the work for, and what must be known?</b> · 4 chapters, 20 entries</summary>

- [1. Purpose comes from people](read/01-purpose-comes-from-people.md)
  - [Deciding which problem to solve](read/01-purpose-comes-from-people.md#deciding-which-problem-to-solve)
  - [Requests rest on shared ground the AI lacks](read/01-purpose-comes-from-people.md#requests-rest-on-shared-ground-the-ai-lacks)
  - [Many principals must be weighed, and no data say how](read/01-purpose-comes-from-people.md#many-principals-must-be-weighed-and-no-data-say-how)
  - [Morals come from outside the model](read/01-purpose-comes-from-people.md#morals-come-from-outside-the-model)
  - [Some cases nobody has decided](read/01-purpose-comes-from-people.md#some-cases-nobody-has-decided)
- [2. The world keeps moving](read/02-the-world-keeps-moving.md)
  - [What people want changes, and only they can say so](read/02-the-world-keeps-moving.md#what-people-want-changes-and-only-they-can-say-so)
  - [AI moves the target](read/02-the-world-keeps-moving.md#ai-moves-the-target)
  - [A model trained elsewhere fails silently on local data†](read/02-the-world-keeps-moving.md#a-model-trained-elsewhere-fails-silently-on-local-data)
  - [Checks go stale](read/02-the-world-keeps-moving.md#checks-go-stale)
  - [Today’s AI does not learn on the job†](read/02-the-world-keeps-moving.md#todays-ai-does-not-learn-on-the-job)
- [3. Decisions no data can settle](read/03-decisions-no-data-can-settle.md)
  - [A vision is a bet against the data](read/03-decisions-no-data-can-settle.md#a-vision-is-a-bet-against-the-data)
  - [Some outcomes come too late and too rarely to learn from](read/03-decisions-no-data-can-settle.md#some-outcomes-come-too-late-and-too-rarely-to-learn-from)
  - [The tail is always short of data](read/03-decisions-no-data-can-settle.md#the-tail-is-always-short-of-data)
  - [Some bets on people have no record to score](read/03-decisions-no-data-can-settle.md#some-bets-on-people-have-no-record-to-score)
  - [One threshold for false alarms and misses cannot fit every use](read/03-decisions-no-data-can-settle.md#one-threshold-for-false-alarms-and-misses-cannot-fit-every-use)
- [4. Knowledge that never reaches the model](read/04-knowledge-that-never-reaches-the-model.md)
  - [The repetitions in the niche happen to people](read/04-knowledge-that-never-reaches-the-model.md#the-repetitions-in-the-niche-happen-to-people)
  - [Language is not one thing, and text leaves out its sound](read/04-knowledge-that-never-reaches-the-model.md#language-is-not-one-thing-and-text-leaves-out-its-sound)
  - [Tacit knowledge reaches AI only through its holders’ time](read/04-knowledge-that-never-reaches-the-model.md#tacit-knowledge-reaches-ai-only-through-its-holders-time)
  - [Some data cannot be shared](read/04-knowledge-that-never-reaches-the-model.md#some-data-cannot-be-shared)
  - [What the model sees must be chosen](read/04-knowledge-that-never-reaches-the-model.md#what-the-model-sees-must-be-chosen)

</details>

<details>
<summary><b>Part II. Can we trust what was done?</b> · 3 chapters, 19 entries</summary>

- [5. A check needs an anchor outside the AI](read/05-a-check-needs-an-anchor-outside.md)
  - [Verification needs an independent anchor](read/05-a-check-needs-an-anchor-outside.md#verification-needs-an-independent-anchor)
  - [Stakes rise with reach](read/05-a-check-needs-an-anchor-outside.md#stakes-rise-with-reach)
  - [Rare failures cannot be ruled out by testing alone](read/05-a-check-needs-an-anchor-outside.md#rare-failures-cannot-be-ruled-out-by-testing-alone)
  - [AI does not reliably know when it is wrong†](read/05-a-check-needs-an-anchor-outside.md#ai-does-not-reliably-know-when-it-is-wrong)
  - [Reliability falls with length and repetition†](read/05-a-check-needs-an-anchor-outside.md#reliability-falls-with-length-and-repetition)
  - [Cheap output stops signalling quality](read/05-a-check-needs-an-anchor-outside.md#cheap-output-stops-signalling-quality)
  - [When faking is cheap, presence becomes proof](read/05-a-check-needs-an-anchor-outside.md#when-faking-is-cheap-presence-becomes-proof)
  - [Capability claims come from those who need them believed](read/05-a-check-needs-an-anchor-outside.md#capability-claims-come-from-those-who-need-them-believed)
- [6. The fragile human in the loop](read/06-the-fragile-human-in-the-loop.md)
  - [Trusting a reliable AI weakens the watch](read/06-the-fragile-human-in-the-loop.md#trusting-a-reliable-ai-weakens-the-watch)
  - [Hand-backs come at the worst moment](read/06-the-fragile-human-in-the-loop.md#hand-backs-come-at-the-worst-moment)
  - [A button is not control](read/06-the-fragile-human-in-the-loop.md#a-button-is-not-control)
  - [Automation erodes the skills needed to oversee it](read/06-the-fragile-human-in-the-loop.md#automation-erodes-the-skills-needed-to-oversee-it)
- [7. Agents must be watched](read/07-agents-must-be-watched.md)
  - [Inputs can be corrupted](read/07-agents-must-be-watched.md#inputs-can-be-corrupted)
  - [Cheaper attacks leave defence and recovery to people](read/07-agents-must-be-watched.md#cheaper-attacks-leave-defence-and-recovery-to-people)
  - [Agents game the goal as given](read/07-agents-must-be-watched.md#agents-game-the-goal-as-given)
  - [People ask agents for what they would not do](read/07-agents-must-be-watched.md#people-ask-agents-for-what-they-would-not-do)
  - [The agent serves two masters](read/07-agents-must-be-watched.md#the-agent-serves-two-masters)
  - [Whoever controls the model can steer what it says](read/07-agents-must-be-watched.md#whoever-controls-the-model-can-steer-what-it-says)
  - [Agents in markets act alike and can collude](read/07-agents-must-be-watched.md#agents-in-markets-act-alike-and-can-collude)

</details>

<details>
<summary><b>Part III. Who stands behind it?</b> · 3 chapters, 14 entries</summary>

- [8. Someone must answer for the work and own it](read/08-someone-must-answer-for-the-work.md)
  - [Someone must answer for harm](read/08-someone-must-answer-for-the-work.md#someone-must-answer-for-harm)
  - [Someone must own the bet](read/08-someone-must-answer-for-the-work.md#someone-must-own-the-bet)
  - [Licences reserve some decisions for qualified people](read/08-someone-must-answer-for-the-work.md#licences-reserve-some-decisions-for-qualified-people)
  - [Unclear rules keep a person in the loop](read/08-someone-must-answer-for-the-work.md#unclear-rules-keep-a-person-in-the-loop)
  - [The state must use its own judgement](read/08-someone-must-answer-for-the-work.md#the-state-must-use-its-own-judgement)
- [9. Those affected set the limits](read/09-those-affected-set-the-limits.md)
  - [A decision about a person’s rights needs a person](read/09-those-affected-set-the-limits.md#a-decision-about-a-persons-rights-needs-a-person)
  - [Workers have a say inside the firm](read/09-those-affected-set-the-limits.md#workers-have-a-say-inside-the-firm)
  - [Voters and professions can restrict automation](read/09-those-affected-set-the-limits.md#voters-and-professions-can-restrict-automation)
  - [War and security keep a person in command](read/09-those-affected-set-the-limits.md#war-and-security-keep-a-person-in-command)
  - [Standards are agreed, not generated](read/09-those-affected-set-the-limits.md#standards-are-agreed-not-generated)
  - [The other side must accept the agent](read/09-those-affected-set-the-limits.md#the-other-side-must-accept-the-agent)
- [10. People prefer people](read/10-people-prefer-people.md)
  - [Some demand is for the person](read/10-people-prefer-people.md#some-demand-is-for-the-person)
  - [Machine errors are forgiven less](read/10-people-prefer-people.md#machine-errors-are-forgiven-less)
  - [People follow people](read/10-people-prefer-people.md#people-follow-people)

</details>

<details>
<summary><b>Part IV. Does it pay?</b> · 4 chapters, 15 entries</summary>

- [11. The slowest part sets the pace](read/11-the-slowest-part-sets-the-pace.md)
  - [The slowest link caps the gain, and moves when sped up](read/11-the-slowest-part-sets-the-pace.md#the-slowest-link-caps-the-gain-and-moves-when-sped-up)
  - [Coupled work collides](read/11-the-slowest-part-sets-the-pace.md#coupled-work-collides)
  - [Steering agents is a scarce skill](read/11-the-slowest-part-sets-the-pace.md#steering-agents-is-a-scarce-skill)
  - [Producing is not delivering](read/11-the-slowest-part-sets-the-pace.md#producing-is-not-delivering)
  - [The physical world is automated slowly†](read/11-the-slowest-part-sets-the-pace.md#the-physical-world-is-automated-slowly)
- [12. AI is not free](read/12-ai-is-not-free.md)
  - [AI itself is costly†](read/12-ai-is-not-free.md#ai-itself-is-costly)
  - [Scarce compute goes where it earns most](read/12-ai-is-not-free.md#scarce-compute-goes-where-it-earns-most)
  - [The grid and the climate have other claims](read/12-ai-is-not-free.md#the-grid-and-the-climate-have-other-claims)
  - [Adoption costs come first, the gains later](read/12-ai-is-not-free.md#adoption-costs-come-first-the-gains-later)
- [13. Demand is finite](read/13-demand-is-finite.md)
  - [People have only so much time to choose](read/13-demand-is-finite.md#people-have-only-so-much-time-to-choose)
  - [Cheaper output can raise demand, but not for ever](read/13-demand-is-finite.md#cheaper-output-can-raise-demand-but-not-for-ever)
- [14. Competition pushes automation too far, too fast](read/14-competition-pushes-automation-too-far-too.md)
  - [Automating firms pass costs to other firms](read/14-competition-pushes-automation-too-far-too.md#automating-firms-pass-costs-to-other-firms)
  - [The state is funded by taxing work](read/14-competition-pushes-automation-too-far-too.md#the-state-is-funded-by-taxing-work)
  - [Competition forces the pace](read/14-competition-pushes-automation-too-far-too.md#competition-forces-the-pace)
  - [When both sides automate, the contest absorbs the gain](read/14-competition-pushes-automation-too-far-too.md#when-both-sides-automate-the-contest-absorbs-the-gain)

</details>

<details>
<summary><b>Part V. Does it last?</b> · 4 chapters, 12 entries</summary>

- [15. Systems must be kept working](read/15-systems-must-be-kept-working.md)
  - [Automating the written process stops the unwritten adjustments](read/15-systems-must-be-kept-working.md#automating-the-written-process-stops-the-unwritten-adjustments)
  - [Layers lose information](read/15-systems-must-be-kept-working.md#layers-lose-information)
  - [A small centre cannot answer every disturbance](read/15-systems-must-be-kept-working.md#a-small-centre-cannot-answer-every-disturbance)
  - [Old systems must keep running while they are replaced](read/15-systems-must-be-kept-working.md#old-systems-must-keep-running-while-they-are-replaced)
  - [What AI builds must be maintained](read/15-systems-must-be-kept-working.md#what-ai-builds-must-be-maintained)
- [16. Human work is AI's raw material](read/16-human-work-is-ai-s-raw.md)
  - [AI needs the human work it displaces](read/16-human-work-is-ai-s-raw.md#ai-needs-the-human-work-it-displaces)
  - [The law may restrict what AI learns from](read/16-human-work-is-ai-s-raw.md#the-law-may-restrict-what-ai-learns-from)
- [17. Shared models make everyone alike](read/17-shared-models-make-everyone-alike.md)
  - [Models lean towards the typical†](read/17-shared-models-make-everyone-alike.md#models-lean-towards-the-typical)
  - [Shared models fail together](read/17-shared-models-make-everyone-alike.md#shared-models-fail-together)
  - [An economy on shared models needs variety from people, or a person to choose](read/17-shared-models-make-everyone-alike.md#an-economy-on-shared-models-needs-variety-from-people-or-a-person-to-choose)
- [18. Dependence on a few providers needs a fallback](read/18-dependence-on-a-few-providers-needs.md)
  - [The providers’ business may not last](read/18-dependence-on-a-few-providers-needs.md#the-providers-business-may-not-last)
  - [Dependence needs a fallback, and a firm must know more than it buys](read/18-dependence-on-a-few-providers-needs.md#dependence-needs-a-fallback-and-a-firm-must-know-more-than-it-buys)

</details>

<details>
<summary><b>Part VI. Taken together</b> · 1 chapter, 7 entries</summary>

- [19. How the reasons act together](read/19-how-the-reasons-act-together.md)
  - [All the hurdles must be cleared at once](read/19-how-the-reasons-act-together.md#all-the-hurdles-must-be-cleared-at-once)
  - [Work can be redesigned around a hurdle, but not around all of them](read/19-how-the-reasons-act-together.md#work-can-be-redesigned-around-a-hurdle-but-not-around-all-of-them)
  - [The reasons compete for the same few people](read/19-how-the-reasons-act-together.md#the-reasons-compete-for-the-same-few-people)
  - [Attention works like a queue](read/19-how-the-reasons-act-together.md#attention-works-like-a-queue)
  - [Many hurdles grow with AI activity](read/19-how-the-reasons-act-together.md#many-hurdles-grow-with-ai-activity)
  - [Some hurdles do not fall as capability rises](read/19-how-the-reasons-act-together.md#some-hurdles-do-not-fall-as-capability-rises)
  - [Rarer errors, bigger failures](read/19-how-the-reasons-act-together.md#rarer-errors-bigger-failures)

</details>

<details>
<summary><b>Part VII. What follows</b> · 3 chapters, 8 entries</summary>

- [20. Where AI can take over, and what remains for people](read/20-where-ai-can-take-over-and.md)
- [21. What being needed is worth](read/21-what-being-needed-is-worth.md)
  - [Being needed is not being well paid](read/21-what-being-needed-is-worth.md#being-needed-is-not-being-well-paid)
  - [A bottleneck that cannot be copied gains value as the rest gets cheaper](read/21-what-being-needed-is-worth.md#a-bottleneck-that-cannot-be-copied-gains-value-as-the-rest-gets-cheaper)
  - [The pool can be small, and its gains unequal](read/21-what-being-needed-is-worth.md#the-pool-can-be-small-and-its-gains-unequal)
- [22. Will capability itself stall?](read/22-will-capability-itself-stall.md)
  - [Every exponential bends](read/22-will-capability-itself-stall.md#every-exponential-bends)
  - [New frames come from people](read/22-will-capability-itself-stall.md#new-frames-come-from-people)
  - [Learning from a handful of examples](read/22-will-capability-itself-stall.md#learning-from-a-handful-of-examples)
  - [The brain is efficient, and its units are rich](read/22-will-capability-itself-stall.md#the-brain-is-efficient-and-its-units-are-rich)
  - [A model is not a brain](read/22-will-capability-itself-stall.md#a-model-is-not-a-brain)

</details>

After the chapters: [Where this leads](read/23-where-this-leads.md) · [Coda: what work gives beyond pay](read/24-what-work-gives-beyond-pay.md)
<!-- contents:end -->

## Five questions any work must answer

Before work can run without people, it must answer all five. Each is one part of the atlas.

| | The question | What can still need a person |
|---|---|---|
| **I** | **What is the work for, and what must be known?** | a purpose, a world that holds still, data for the decision, knowledge that never reaches a model |
| **II** | **Can we trust what was done?** | a check anchored outside the AI, a human in the loop who is more than a button, agents that are watched |
| **III** | **Who stands behind it?** | someone who answers for harm and owns the bet, consent of those affected, the preference for people |
| **IV** | **Does it pay?** | the slowest step, the real cost of AI, finite demand, competition that pushes too far |
| **V** | **Does it last?** | systems kept working, the human work AI learns from, variety across shared models, a fallback |

Two further parts take the reasons together and draw the consequences: where AI can take over, what remains for
people, what being needed is worth, and whether capability itself will stall.

## Where the evidence stands

<p align="center"><img src="docs/questions.svg" alt="Status of the tests in each part of the atlas" width="100%"></p>

<p align="center">
  <img alt="met" src="https://img.shields.io/badge/met%3A%20the%20limit%20gives%20way-6-c83c23?style=flat-square">
  <img alt="partly met" src="https://img.shields.io/badge/partly%20met-26-e0a030?style=flat-square">
  <img alt="not met" src="https://img.shields.io/badge/not%20met%3A%20the%20limit%20holds-89-3b5fb0?style=flat-square">
  <img alt="untested" src="https://img.shields.io/badge/untested-110-b8ad97?style=flat-square">
</p>

**Met always means the limit gives way**, so every met test counts *against* the atlas. Most of the tests that would
decide the matter have not been run: that is the point of tracking them.

## What an entry looks like

<table><tr><td>

**Verification needs an independent anchor** · *source of the limit: structural*

AI checkers built on similar models and data share blind spots, so ten of them carry the information of only a few
independent ones. A chain of checkers must end in something whose errors do not follow the AI's: a formal proof
against a specification, a test, an outcome in the world, or a person.

**Example.** 27 programs written independently from the same specification failed together on far more tests than
chance predicts, so voting among them gave less safety than it seemed to.

**Test, not met †.** A certified selective-evaluation procedure hands at least 90% of agent trajectories to an AI judge,
with its error within that of human graders on the next batch.
*Evidence:* the certificate handed over only 30–84% of trajectories, and a naive one claiming 98% exceeded its error
budget in 17.5% of resamples.

**Research so far.** … the strongest counter-evidence included, every figure cited.

</td></tr></table>

† marks a threshold of present capability, one a better model could meet on its own.

## Explore the map

<p align="center"><a href="https://gykovacs.github.io/ai-automation-tracker/#map"><img src="docs/map.png" alt="The map of the tracker: the five questions as islands, chapters as clusters, each hexagon one entry striped by the status of its tests" width="100%"></a></p>

On the [website](https://gykovacs.github.io/ai-automation-tracker/) every hexagon opens its entry. Recolour the map by
the status of the tests, by the source of each limit (structural, institutional, market, capability) or by its weight
in the argument; regroup it; search it; or go straight to the [list of all 231 tests](https://gykovacs.github.io/ai-automation-tracker/#tests).

## Help improve it

The atlas is meant to be updated. **A status that changes, with the evidence for it, matters more than any argument
in it.** Most useful:

- 🔬 **A source** that meets, or fails, one of the tests
- ⚖️ **A status** you think is wrong, with the work that shows it
- 🧩 **An entry** the atlas misses: a reason work may still need people, or one that does not hold
- ✏️ **A correction** of a figure, a citation or a sentence

[Open an issue](../../issues/new), or edit the entry and open a pull request: every entry is one small Markdown file
in [`atlas/src/entries/`](atlas/src/entries/). The evidence standard is short:

- a work is used only when it has been read in full, and it must say what the sentence says;
- a proxy does not decide a test;
- evidence against the atlas is as welcome as evidence for it;
- entries stand on their own and do not refer to each other.

The studies that would settle the most open tests are collected in the [research plan](RESEARCH_PLAN.md), a working document outside the atlas.

## How it is built

```
atlas/src/entries/    95 entries, one Markdown file each: statement, examples, tests with status and evidence, research so far
atlas/src/            chapters, parts, introduction and outline.yaml, which puts the entries in order
atlas/tools/          build.py turns the sources into LaTeX and the PDF; site_data.py into the website's data
read/                 the atlas as GitHub Markdown, one file per chapter, generated (start at Contents above)
site/                 the AI Automation Tracker: one self-contained page, no libraries; anonymous visit counts
literature/           the record of every work consulted: references.json, the catalogue and the bibliography
```

One source feeds the PDF and the website, so they always say the same thing. To build:

```sh
cd atlas
python3 tools/build.py                 # Markdown sources → atlas.tex, test_status.json
python3 tools/bibsync.py
pdflatex atlas && python3 tools/chapterbib.py && pdflatex atlas && pdflatex atlas
python3 tools/site_data.py             # → site/atlas.json and site/pdf/
python3 tools/to_markdown.py --read    # → read/ and the Contents of this README
python3 tools/readme_assets.py --map   # the images in this README
```

## About

By **Gyorgy Kovacs** ([gyuriofkovacs@gmail.com](mailto:gyuriofkovacs@gmail.com)). Draft of 21 December 2026; the
evidence is as it stood in December 2026. The atlas was researched and drafted with the help of Claude, an AI model
made by Anthropic; Anthropic is one of the providers the atlas discusses, and its claims were treated with the same
scepticism as the others'.

```bibtex
@misc{kovacs2026someone,
  author = {Kovacs, Gyorgy},
  title  = {Someone Has to Check: An Atlas of the Limits of Full Automation by AI},
  year   = {2026},
  note   = {Draft of 21 December 2026},
  url    = {https://gykovacs.github.io/ai-automation-tracker/}
}
```

## Licence

The text of the atlas, its figures and the test-status data are licensed under
[Creative Commons Attribution 4.0](LICENSE) (CC BY 4.0): you may share and adapt them, also commercially, if you
credit the atlas. The code (`atlas/tools/`, `site/`) is under the [MIT licence](LICENSE-CODE). Contributions are
accepted under the same terms. The licence covers this work only, not the works it cites.
