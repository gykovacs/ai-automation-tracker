---
kind: chapter
title: The world keeps moving
labels:
- ch:goals
---
Even a purpose that is clear today does not stay put. What AI must hit does not stand still. Goals shift, data drift, and the models and tools around a system change, and AI itself keeps all of this moving. Each change needs someone to notice it and to say what it means.

{{entry what-people-want-changes-and-only-they-can-say-so}}

{{entry ai-moves-the-target}}

{{entry a-model-trained-elsewhere-fails-silently-on-local-data}}

{{entry checks-go-stale}}

{{entry todays-ai-does-not-learn-on-the-job}}

## Where the chapter stands

None of the tests is met, and most have not been run. Models lose accuracy as the world moves past their data and do not track changed preferences on their own; performance falls on data from new places and times; a model update can change many decisions without notice; and deployed models still learn little on the job. The cost of keeping specifications and checks current has not been measured. The target also moves because of AI itself, which no benchmark tests end to end.

## Where the ideas come from

That optimising a fixed, incomplete proxy can leave the principal arbitrarily worse off, and that regular, well-chosen updates of the proxy can avoid this, has been shown in a formal model [@zhuang2021consequences]; that reward functions change and can be influenced by the system itself has been formalised [@carroll2024ai]. In operations research, tracking a drifting optimum carries an irreducible cost [@besbes2013non]. That a deployed model changes the data on which it is later judged is studied as performative prediction [@perdomo2020performative]. In labour economics, new tasks reinstate human work after automation [@acemoglu2019automation], and much current employment is in work that did not exist decades ago [@autor2024new].

The strongest counter is continual learning from experience [@silver2025welcome]. A first system in which a model writes its own fine-tuning data still needs an external reward and forgets earlier knowledge when updated repeatedly [@zweiger2025self], and standard deep-learning methods lose plasticity as they keep learning, although remedies that inject fresh variability restore it in tested settings [@dohare2024loss]. In every case the signal of what is wanted still has to come from someone.

The takeover models cited above hold the task set fixed, so they assume this chapter away rather than refute it. Predictable change needs no human input; only the unpredictable part is a limit.

In a model of the data economy, returns to data are diminishing in the long run, though they can be increasing while data is scarce [@farboodi2026model], and they are local to each product [@bajari2019impact]. A fresh data flow is worth more than a stock when the world changes [@valavi2022time]. Language models degrade on text written after their training data [@lazaridou2021mind], and the pneumonia models of the entry [[a-model-trained-elsewhere-fails-silently-on-local-data]] did worse at hospitals they had not seen [@zech2018variable].

The lack of learning on the job is a recurring theme of recent assessments of general AI [@patel2025i; @hendrycks2025definition].
