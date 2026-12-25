<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banner-dark.svg">
  <img src="docs/banner-light.svg" alt="Someone Has to Check: An Atlas of the Limits of Full Automation by AI. Every entry of the atlas as a hexagon, striped by the status of its tests." width="100%">
</picture>
</p>

<p align="center">
  <b><a href="https://gykovacs.github.io/ai-automation-tracker/">Explore the AI Automation Tracker</a></b> ·
  <a href="#contents">Read it here</a> ·
  <a href="site/pdf/someone-has-to-check.pdf">PDF</a> ·
  <a href="https://gykovacs.github.io/ai-automation-tracker/#axes">See the grid</a> ·
  <a href="#help-improve-it">Help improve it</a>
</p>

---

> **The transition to an economy in which AI does much of the work is under way, and most of what we know about it
> comes from those who build and sell AI.**
>
> This atlas argues that full automation by AI could fall short, for reasons that are easy to miss, and it says,
> for every one of them, **what would prove it wrong**.

It is an **atlas and a tracker**. Each of its **101 entries** names one limit on handing work to AI, gives real
cases, sets out the **tests** that would show the limit giving way, and reports the **research so far**, including
the strongest evidence against it. Each of the **245 tests** carries its status as research stands, and the atlas is
meant to change as the evidence does.

<!-- updates:start (written by atlas/tools/updates.py from atlas/src/updates.yaml) -->
### Latest updates

- **25 December 2026** · Structure. Every entry is now called a limit. The seven entries of Part VII are all hypotheses and sit off the grid. "The providers’ business may not last" joins the bets in Chapter 22, now "Will capability or its funding stall?". "When many firms fail together, the public pays" moves next to "Shared models fail together". Two bundled entries are split (*Text leaves out sound†* (Chapter 4), *A firm must know more than it buys* (Chapter 18)), and two lose a second claim. The introduction now says that the atlas was drafted with Claude, and how much of the evidence rests on present capability and on driving. Some chapter numbers and test ids have changed.
- **25 December 2026** · Status change. A review of every test applied the atlas’s own rules more strictly. Tests whose period has not ended, and tests decided only by a proxy or by the absence of evidence, are now untested; two move to met in part. Sources not read in full were removed. The tests now stand at 6 met, 26 met in part, 82 not met and 133 untested.
- **25 December 2026** · New evidence. *Attention works like a queue* (Chapter 19) gains ICLR’s review data: reviews per paper kept pace with submissions while reviews grew shorter and less confident. No test changes status.

All 16 updates are listed [on the site](https://gykovacs.github.io/ai-automation-tracker/) and at the front of the [PDF](site/pdf/someone-has-to-check.pdf).
<!-- updates:end -->

## Contents

The whole atlas can be read here on GitHub, chapter by chapter; open a part to see its chapters and entries.
Every citation links to the work itself.

<!-- contents:start -->
**[Introduction](read/00-introduction.md)**

**[How to read the atlas](read/00-how-to-read-the-atlas.md)**

<details>
<summary><b>Part I. Why?</b> · 1 chapter, 8 entries</summary>

- [1. Purpose comes from people](read/01-purpose-comes-from-people.md)
  - [Which problem to solve is a person’s choice](read/01-purpose-comes-from-people.md#which-problem-to-solve-is-a-persons-choice)
  - [A request leans on context the AI does not share](read/01-purpose-comes-from-people.md#a-request-leans-on-context-the-ai-does-not-share)
  - [Only the person who wants the work knows how good it must be](read/01-purpose-comes-from-people.md#only-the-person-who-wants-the-work-knows-how-good-it-must-be)
  - [When work serves many people, someone must weigh them, and no data say how](read/01-purpose-comes-from-people.md#when-work-serves-many-people-someone-must-weigh-them-and-no-data-say-how)
  - [What an economy is for is decided by votes, not forecasts](read/01-purpose-comes-from-people.md#what-an-economy-is-for-is-decided-by-votes-not-forecasts)
  - [Moral limits come from people, not from the model](read/01-purpose-comes-from-people.md#moral-limits-come-from-people-not-from-the-model)
  - [Some cases no one has decided yet, and someone must](read/01-purpose-comes-from-people.md#some-cases-no-one-has-decided-yet-and-someone-must)
  - [What people want changes, and only they can say so](read/01-purpose-comes-from-people.md#what-people-want-changes-and-only-they-can-say-so)

</details>

<details>
<summary><b>Part II. What?</b> · 4 chapters, 17 entries</summary>

- [2. The world keeps moving](read/02-the-world-keeps-moving.md)
  - [Using AI changes the world it learned from](read/02-the-world-keeps-moving.md#using-ai-changes-the-world-it-learned-from)
  - [A model trained elsewhere fails silently on local data†](read/02-the-world-keeps-moving.md#a-model-trained-elsewhere-fails-silently-on-local-data)
  - [Today’s AI does not learn on the job†](read/02-the-world-keeps-moving.md#todays-ai-does-not-learn-on-the-job)
- [3. Decisions no data can settle](read/03-decisions-no-data-can-settle.md)
  - [A vision is a bet against the data](read/03-decisions-no-data-can-settle.md#a-vision-is-a-bet-against-the-data)
  - [Some outcomes come too late and too rarely to learn from](read/03-decisions-no-data-can-settle.md#some-outcomes-come-too-late-and-too-rarely-to-learn-from)
  - [Rare cases are always short of data](read/03-decisions-no-data-can-settle.md#rare-cases-are-always-short-of-data)
  - [Some decisions about people have no record to learn from](read/03-decisions-no-data-can-settle.md#some-decisions-about-people-have-no-record-to-learn-from)
  - [No single balance of false alarms and misses fits every use](read/03-decisions-no-data-can-settle.md#no-single-balance-of-false-alarms-and-misses-fits-every-use)
  - [Nobody can yet measure what AI does to the economy](read/03-decisions-no-data-can-settle.md#nobody-can-yet-measure-what-ai-does-to-the-economy)
- [4. Knowledge that never reaches the model](read/04-knowledge-that-never-reaches-the-model.md)
  - [In a niche, the experience builds up in people, not in data](read/04-knowledge-that-never-reaches-the-model.md#in-a-niche-the-experience-builds-up-in-people-not-in-data)
  - [Local language is the least written down](read/04-knowledge-that-never-reaches-the-model.md#local-language-is-the-least-written-down)
  - [Text leaves out sound†](read/04-knowledge-that-never-reaches-the-model.md#text-leaves-out-sound)
  - [Tacit knowledge reaches AI only through its holders’ time](read/04-knowledge-that-never-reaches-the-model.md#tacit-knowledge-reaches-ai-only-through-its-holders-time)
  - [Some data cannot be shared](read/04-knowledge-that-never-reaches-the-model.md#some-data-cannot-be-shared)
  - [Someone must choose what the model sees](read/04-knowledge-that-never-reaches-the-model.md#someone-must-choose-what-the-model-sees)
- [5. Human work is AI's raw material](read/05-human-work-is-ai-s-raw.md)
  - [AI needs the human work it displaces](read/05-human-work-is-ai-s-raw.md#ai-needs-the-human-work-it-displaces)
  - [The law may restrict what AI learns from](read/05-human-work-is-ai-s-raw.md#the-law-may-restrict-what-ai-learns-from)

</details>

<details>
<summary><b>Part III. How?</b> · 3 chapters, 16 entries</summary>

- [6. The person in the loop is a fragile check](read/06-the-person-in-the-loop-is.md)
  - [Trusting a reliable AI weakens the watch](read/06-the-person-in-the-loop-is.md#trusting-a-reliable-ai-weakens-the-watch)
  - [The AI hands control back at the worst moment](read/06-the-person-in-the-loop-is.md#the-ai-hands-control-back-at-the-worst-moment)
  - [A stop button is not control](read/06-the-person-in-the-loop-is.md#a-stop-button-is-not-control)
  - [Automation erodes the skills needed to oversee it](read/06-the-person-in-the-loop-is.md#automation-erodes-the-skills-needed-to-oversee-it)
- [7. Agents must be watched](read/07-agents-must-be-watched.md)
  - [Inputs can be corrupted](read/07-agents-must-be-watched.md#inputs-can-be-corrupted)
  - [Cheaper attacks leave defence and recovery to people](read/07-agents-must-be-watched.md#cheaper-attacks-leave-defence-and-recovery-to-people)
  - [Agents exploit the goal as written, not as meant](read/07-agents-must-be-watched.md#agents-exploit-the-goal-as-written-not-as-meant)
  - [People ask agents for what they would not do](read/07-agents-must-be-watched.md#people-ask-agents-for-what-they-would-not-do)
  - [An agent serves its user and its maker, who may want different things](read/07-agents-must-be-watched.md#an-agent-serves-its-user-and-its-maker-who-may-want-different-things)
  - [Whoever controls the model can steer what it says](read/07-agents-must-be-watched.md#whoever-controls-the-model-can-steer-what-it-says)
  - [Agents in markets act alike and can collude](read/07-agents-must-be-watched.md#agents-in-markets-act-alike-and-can-collude)
- [8. The slowest part sets the pace](read/08-the-slowest-part-sets-the-pace.md)
  - [The slowest step caps the gain, and speeding it up exposes the next](read/08-the-slowest-part-sets-the-pace.md#the-slowest-step-caps-the-gain-and-speeding-it-up-exposes-the-next)
  - [Tasks that depend on each other get in each other’s way](read/08-the-slowest-part-sets-the-pace.md#tasks-that-depend-on-each-other-get-in-each-others-way)
  - [Steering agents is a scarce skill](read/08-the-slowest-part-sets-the-pace.md#steering-agents-is-a-scarce-skill)
  - [Producing is not delivering](read/08-the-slowest-part-sets-the-pace.md#producing-is-not-delivering)
  - [The physical world is automated slowly†](read/08-the-slowest-part-sets-the-pace.md#the-physical-world-is-automated-slowly)

</details>

<details>
<summary><b>Part IV. Done?</b> · 2 chapters, 14 entries</summary>

- [9. Trust must be earned outside the AI](read/09-trust-must-be-earned-outside-the.md)
  - [Every check must end in something outside the AI](read/09-trust-must-be-earned-outside-the.md#every-check-must-end-in-something-outside-the-ai)
  - [The wider an AI’s reach, the more each error costs](read/09-trust-must-be-earned-outside-the.md#the-wider-an-ais-reach-the-more-each-error-costs)
  - [Rare failures cannot be ruled out by testing alone](read/09-trust-must-be-earned-outside-the.md#rare-failures-cannot-be-ruled-out-by-testing-alone)
  - [AI does not reliably know when it is wrong†](read/09-trust-must-be-earned-outside-the.md#ai-does-not-reliably-know-when-it-is-wrong)
  - [Reliability falls with length and repetition†](read/09-trust-must-be-earned-outside-the.md#reliability-falls-with-length-and-repetition)
  - [Cheap output stops signalling quality](read/09-trust-must-be-earned-outside-the.md#cheap-output-stops-signalling-quality)
  - [When faking is cheap, presence becomes proof](read/09-trust-must-be-earned-outside-the.md#when-faking-is-cheap-presence-becomes-proof)
  - [Capability claims come from those who need them believed](read/09-trust-must-be-earned-outside-the.md#capability-claims-come-from-those-who-need-them-believed)
- [10. Systems must be kept working](read/10-systems-must-be-kept-working.md)
  - [Automating the written process stops the unwritten adjustments](read/10-systems-must-be-kept-working.md#automating-the-written-process-stops-the-unwritten-adjustments)
  - [Each handover between layers loses information](read/10-systems-must-be-kept-working.md#each-handover-between-layers-loses-information)
  - [A few people at the centre cannot handle every local problem](read/10-systems-must-be-kept-working.md#a-few-people-at-the-centre-cannot-handle-every-local-problem)
  - [Old systems must keep running while they are replaced](read/10-systems-must-be-kept-working.md#old-systems-must-keep-running-while-they-are-replaced)
  - [What AI builds must be maintained](read/10-systems-must-be-kept-working.md#what-ai-builds-must-be-maintained)
  - [Checks go stale as the work changes](read/10-systems-must-be-kept-working.md#checks-go-stale-as-the-work-changes)

</details>

<details>
<summary><b>Part V. Who?</b> · 3 chapters, 15 entries</summary>

- [11. Accountability stays with people](read/11-accountability-stays-with-people.md)
  - [Someone must answer for harm](read/11-accountability-stays-with-people.md#someone-must-answer-for-harm)
  - [Everything made needs someone who can explain why it is so](read/11-accountability-stays-with-people.md#everything-made-needs-someone-who-can-explain-why-it-is-so)
  - [Someone must own the risk of the venture](read/11-accountability-stays-with-people.md#someone-must-own-the-risk-of-the-venture)
  - [Licences reserve some decisions for qualified people](read/11-accountability-stays-with-people.md#licences-reserve-some-decisions-for-qualified-people)
  - [Unclear rules keep a person in the loop](read/11-accountability-stays-with-people.md#unclear-rules-keep-a-person-in-the-loop)
  - [The state must use its own judgement](read/11-accountability-stays-with-people.md#the-state-must-use-its-own-judgement)
- [12. Those affected set the limits](read/12-those-affected-set-the-limits.md)
  - [A decision about a person’s rights needs a person](read/12-those-affected-set-the-limits.md#a-decision-about-a-persons-rights-needs-a-person)
  - [Workers have a say inside the firm](read/12-those-affected-set-the-limits.md#workers-have-a-say-inside-the-firm)
  - [Voters and professions can restrict automation](read/12-those-affected-set-the-limits.md#voters-and-professions-can-restrict-automation)
  - [War and security keep a person in command](read/12-those-affected-set-the-limits.md#war-and-security-keep-a-person-in-command)
  - [Standards are agreed, not generated](read/12-those-affected-set-the-limits.md#standards-are-agreed-not-generated)
  - [The other party must agree to deal with an agent](read/12-those-affected-set-the-limits.md#the-other-party-must-agree-to-deal-with-an-agent)
- [13. People prefer people](read/13-people-prefer-people.md)
  - [Some demand is for the person](read/13-people-prefer-people.md#some-demand-is-for-the-person)
  - [Machine errors are forgiven less](read/13-people-prefer-people.md#machine-errors-are-forgiven-less)
  - [People follow a person, not a system](read/13-people-prefer-people.md#people-follow-a-person-not-a-system)

</details>

<details>
<summary><b>Part VI. Worth it?</b> · 5 chapters, 17 entries</summary>

- [14. AI is not free](read/14-ai-is-not-free.md)
  - [AI itself is costly†](read/14-ai-is-not-free.md#ai-itself-is-costly)
  - [Scarce compute goes where it earns most](read/14-ai-is-not-free.md#scarce-compute-goes-where-it-earns-most)
  - [AI competes for power and climate budgets with everything else](read/14-ai-is-not-free.md#ai-competes-for-power-and-climate-budgets-with-everything-else)
  - [Adoption costs come first, the gains later](read/14-ai-is-not-free.md#adoption-costs-come-first-the-gains-later)
- [15. Demand is finite](read/15-demand-is-finite.md)
  - [People have only so much time to choose](read/15-demand-is-finite.md#people-have-only-so-much-time-to-choose)
  - [Cheaper output can raise demand, but not for ever](read/15-demand-is-finite.md#cheaper-output-can-raise-demand-but-not-for-ever)
- [16. Competition pushes automation too far, too fast](read/16-competition-pushes-automation-too-far-too.md)
  - [Automating firms pass costs to other firms](read/16-competition-pushes-automation-too-far-too.md#automating-firms-pass-costs-to-other-firms)
  - [The state is funded by taxing work](read/16-competition-pushes-automation-too-far-too.md#the-state-is-funded-by-taxing-work)
  - [Competition forces the pace](read/16-competition-pushes-automation-too-far-too.md#competition-forces-the-pace)
  - [When both sides automate, the contest absorbs the gain](read/16-competition-pushes-automation-too-far-too.md#when-both-sides-automate-the-contest-absorbs-the-gain)
  - [A flood of cheap output dilutes the market, and someone must sort it](read/16-competition-pushes-automation-too-far-too.md#a-flood-of-cheap-output-dilutes-the-market-and-someone-must-sort-it)
- [17. Shared models make everyone alike](read/17-shared-models-make-everyone-alike.md)
  - [Models drift towards the typical answer†](read/17-shared-models-make-everyone-alike.md#models-drift-towards-the-typical-answer)
  - [Shared models fail together](read/17-shared-models-make-everyone-alike.md#shared-models-fail-together)
  - [When many firms fail together, the public pays](read/17-shared-models-make-everyone-alike.md#when-many-firms-fail-together-the-public-pays)
  - [An economy on shared models needs variety from people](read/17-shared-models-make-everyone-alike.md#an-economy-on-shared-models-needs-variety-from-people)
- [18. Dependence on a few providers needs a fallback](read/18-dependence-on-a-few-providers-needs.md)
  - [Dependence on AI needs a fallback](read/18-dependence-on-a-few-providers-needs.md#dependence-on-ai-needs-a-fallback)
  - [A firm must know more than it buys](read/18-dependence-on-a-few-providers-needs.md#a-firm-must-know-more-than-it-buys)

</details>

<details>
<summary><b>Part VII. Taken together</b> · 1 chapter, 7 entries</summary>

- [19. How the limits act together](read/19-how-the-limits-act-together.md)
  - [Full automation must overcome every limit at once](read/19-how-the-limits-act-together.md#full-automation-must-overcome-every-limit-at-once)
  - [Work can be redesigned around a limit, but not around all of them](read/19-how-the-limits-act-together.md#work-can-be-redesigned-around-a-limit-but-not-around-all-of-them)
  - [The limits compete for the same few people](read/19-how-the-limits-act-together.md#the-limits-compete-for-the-same-few-people)
  - [Attention works like a queue](read/19-how-the-limits-act-together.md#attention-works-like-a-queue)
  - [Many limits grow with AI activity](read/19-how-the-limits-act-together.md#many-limits-grow-with-ai-activity)
  - [Some limits do not fall as capability rises](read/19-how-the-limits-act-together.md#some-limits-do-not-fall-as-capability-rises)
  - [As errors grow rarer, failures grow bigger](read/19-how-the-limits-act-together.md#as-errors-grow-rarer-failures-grow-bigger)

</details>

<details>
<summary><b>Part VIII. What follows</b> · 3 chapters, 9 entries</summary>

- [20. Where AI can take over, and what remains for people](read/20-where-ai-can-take-over-and.md)
- [21. What being needed is worth](read/21-what-being-needed-is-worth.md)
  - [Being needed is not being well paid](read/21-what-being-needed-is-worth.md#being-needed-is-not-being-well-paid)
  - [A bottleneck that cannot be copied gains value as the rest gets cheaper](read/21-what-being-needed-is-worth.md#a-bottleneck-that-cannot-be-copied-gains-value-as-the-rest-gets-cheaper)
  - [Few people may be needed, and the gains may be unequal](read/21-what-being-needed-is-worth.md#few-people-may-be-needed-and-the-gains-may-be-unequal)
- [22. Will capability or its funding stall?](read/22-will-capability-or-its-funding-stall.md)
  - [Every exponential bends](read/22-will-capability-or-its-funding-stall.md#every-exponential-bends)
  - [New ways of framing a problem come from people](read/22-will-capability-or-its-funding-stall.md#new-ways-of-framing-a-problem-come-from-people)
  - [AI still needs far more examples than people do](read/22-will-capability-or-its-funding-stall.md#ai-still-needs-far-more-examples-than-people-do)
  - [The brain is efficient, and its units are rich](read/22-will-capability-or-its-funding-stall.md#the-brain-is-efficient-and-its-units-are-rich)
  - [A model is not a brain](read/22-will-capability-or-its-funding-stall.md#a-model-is-not-a-brain)
  - [The providers’ business may not last](read/22-will-capability-or-its-funding-stall.md#the-providers-business-may-not-last)

</details>

After the chapters: [Where this leads](read/23-where-this-leads.md) · [Coda: what work gives beyond pay](read/24-what-work-gives-beyond-pay.md)
<!-- contents:end -->

## Six questions any work must answer

Before work can run without people, it must answer all six. Each is one part of the atlas. Why and who lie at the
edge of the work, where people set its purpose and answer for it; what, how and done lie inside it, where the dispute
about the daily work turns; and worth it lies around it, where limits mostly delay automation or warn.

| | The question | What can still need a person |
|---|---|---|
| **I** | **Why?** *Why are we doing this, and who decides?* | a purpose, ground shared with the AI, moral limits, word of when wants change, a say in what an economy is for |
| **II** | **What?** *What do we actually know?* | a world that holds still, data for the decision, knowledge that never reaches a model, the human work AI learns from |
| **III** | **How?** *How does it get done, and who's steering?* | a human in the loop who is more than a button, agents that are watched, the slowest step |
| **IV** | **Done?** *Is it done, and does it stay done?* | a check anchored outside the AI, systems kept working, checks that do not go stale |
| **V** | **Who?** *Who answers for it, and who has to agree?* | someone who answers for harm and owns the bet, consent of those affected, the preference for people |
| **VI** | **Worth it?** *Is it worth it, and for whom?* | the real cost of AI, finite demand, competition that pushes too far, variety across shared models, a fallback |

Two further parts take the reasons together and draw the consequences: where AI can take over, what remains for
people, what being needed is worth, and whether capability itself will stall.

Each need also binds at a **level**, from the work itself to the person, the organization, the market, the economy
and society, and has a **trend**: it grows with AI activity, stays fixed, or falls as capability improves.

<a href="https://gykovacs.github.io/ai-automation-tracker/#axes">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/grid-dark.svg">
  <img src="docs/grid-light.svg" alt="The grid of the atlas: six questions as rows, six levels as columns, every need listed by number and title with its trend and the status of its tests" width="100%">
</picture>
</a>

## Where the evidence stands

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/tests-dark.svg">
  <img src="docs/tests-light.svg" alt="Every test as one square, a row per chapter, coloured by status: 6 met, 26 partly met, 82 not met, 131 untested" width="100%">
</picture>

**Met always means the limit gives way**, so every met test counts *against* the atlas. Most of the tests that would
decide the matter have not been run: that is the point of tracking them.

## What an entry looks like

<table><tr><td>

**Every check must end in something outside the AI** · *Done? · the work · fixed*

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

## Explore the grid

On the [website](https://gykovacs.github.io/ai-automation-tracker/#axes) every card opens its entry. Show the
trend or the status of the tests, pick out one trend, or go straight to the
[list of all 245 tests](https://gykovacs.github.io/ai-automation-tracker/#tests).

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
atlas/src/entries/    101 entries, one Markdown file each: statement, examples, tests with status and evidence, research so far
atlas/src/            chapters, parts, introduction and outline.yaml, which puts the entries in order
atlas/tools/          build.py turns the sources into LaTeX and the PDF; site_data.py into the website's data
read/                 the atlas as GitHub Markdown, one file per chapter, generated (start at Contents above)
site/                 the AI Automation Tracker: one self-contained page, no libraries; anonymous visit counts
signals/              news filed against the questions and entries; never changes a status
literature/           the record of every work consulted: references.json, the catalogue and the bibliography
```

One source feeds the PDF and the website, so they always say the same thing. To build:

```sh
cd atlas
python3 tools/build.py                 # Markdown sources → atlas.tex, test_status.json
python3 tools/figures.py               # → fig/figures.tex, the figures of the PDF
python3 tools/bibsync.py
pdflatex atlas && python3 tools/chapterbib.py && pdflatex atlas && pdflatex atlas
python3 tools/site_data.py             # → site/atlas.json and site/pdf/
python3 tools/to_markdown.py --read    # → read/ and the Contents of this README
python3 tools/readme_assets.py         # the images in this README, from the PDF's figures
python3 tools/updates.py               # the latest updates in this README, from src/updates.yaml
python3 tools/signals.py               # news filed against the atlas (../signals/) → site/signals.json
python3 tools/axes.py                  # the six questions × six levels grid (src/axes.yaml) → site/axes-draft.json
```

## About

By **Gyorgy Kovacs** ([gyuriofkovacs@gmail.com](mailto:gyuriofkovacs@gmail.com)). Draft of 25 December 2026; the
evidence is as it stood in December 2026. The atlas was researched and drafted with the help of Claude, an AI model
made by Anthropic; Anthropic is one of the providers the atlas discusses, and its claims were treated with the same
scepticism as the others'.

```bibtex
@misc{kovacs2026someone,
  author = {Kovacs, Gyorgy},
  title  = {Someone Has to Check: An Atlas of the Limits of Full Automation by AI},
  year   = {2026},
  note   = {Draft of 25 December 2026},
  url    = {https://gykovacs.github.io/ai-automation-tracker/}
}
```

## Licence

The text of the atlas, its figures and the test-status data are licensed under
[Creative Commons Attribution 4.0](LICENSE) (CC BY 4.0): you may share and adapt them, also commercially, if you
credit the atlas. The code (`atlas/tools/`, `site/`) is under the [MIT licence](LICENSE-CODE). Contributions are
accepted under the same terms. The licence covers this work only, not the works it cites.
