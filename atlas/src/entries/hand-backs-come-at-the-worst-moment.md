---
id: hand-backs-come-at-the-worst-moment
title: The AI hands control back at the worst moment
source: structural
---
An AI hands a case to a person when it cannot cope, which is when the case is hardest and the person has been out of it longest. The person needs time to understand what has happened, and in fast settings that time is not there. So a human fallback works only if the person stays involved before the hand-back, and that involvement is ongoing work.

## Example

On 1 June 2009, at night over the Atlantic, ice crystals blocked the airspeed probes of Air France flight 447, and the autopilot disconnected while the captain was out of the cockpit. The two co-pilots never understood that the aircraft was stalling, and it hit the sea four minutes and 23 seconds later with 228 people on board. The investigators found no training in flying by hand at high altitude, and wrote that the safety model, which assumes a crew able to take control and make “a rapid diagnosis”, was then “in common failure mode” [@civile2012final].

The same timing shows outside the cockpit. In a randomised field experiment on Alibaba's Taobao in August 2024, 302 of 647 customer-service workers supervised an AI agent and took over the chats it handed back. When a monitor handed a chat back for a technical failure, early in the chat, service quality held; when it handed one back because the customer had grown frustrated, usually late, ratings fell by 0.93 points and the workers put in less effort [@wang2026agentic].

## Tests

1. **partly met** The hand-back is removed by design: within a defined domain the system needs no human fallback at all, and it meets safety criteria for rare failures there.
   - Evidence: Waymo's rider-only service needs no human fallback inside its area, which removes the hand-back, but its safety record so far meets the criteria for injury crashes, not fatal ones [@kusano2025comparison].
   - Basis: Waymo's rider-only service has no human fallback in its area, but the safety criteria of the rare-failure entry are met only for injury crashes, not fatal ones.
   - Sources: @kusano2025comparison
2. **partly met** Where hand-backs remain, the quality of human handling after a sudden hand-back equals that of people who were in control all along, measured in a field setting with time pressure.
   - Evidence: In Alibaba's field experiment, people taking over after technical failures kept service quality, but after late escalations with frustrated customers ratings fell by 0.93 points and effort dropped, so only early, technical hand-backs meet the criterion [@wang2026agentic].
   - Basis: In a field experiment, workers taking over after technical escalations kept quality, but after late emotional escalations ratings fell 0.93 points and effort dropped.
   - Sources: @wang2026agentic

## Research so far

The first route is real. Waymo's rider-only service runs with nobody behind the wheel [@kusano2025comparison], so inside its area there is no hand-back to fail. The crash of a self-driving test car in Tempe shows the opposite design: the system's emergency braking was off, and it relied on an operator who looked up about one second before impact [@board2019collision]. Outside driving, the Alibaba experiment in the example is the field test of the second criterion [@wang2026agentic].

So the first criterion is partly met: where AI can take a whole domain and stay inside it, the hand-back disappears, but the safety record so far covers injury crashes, not fatal ones [@kusano2025comparison]. Where the hand-back is part of the design, the second criterion is met only for early, technical hand-backs [@wang2026agentic]. There, keeping people involved before the hand-back is ongoing work.
