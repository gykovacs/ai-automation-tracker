---
id: when-agents-shop-what-they-prefer-shapes-what-sells
title: When AI agents shop for people, what the agents prefer shapes what gets sold
source: market
claim: ai
---
When an AI agent picks the product, the seller has to win over the agent, not the person. In controlled stores, shopping agents now pass simple tests of reason almost without error, but they pile demand onto a few products, favour some screen positions over others, and react strongly to small changes in wording, and all of this differs from one model to the next and shifts when a model is upgraded [@allouah2025is]. Agents standing in for 2,058 survey respondents bought more, and at higher prices, than the people did [@reusens2026agentic]. Sellers can respond: a one-off rewrite of a product title moved large shares of agent purchases in a mock store [@allouah2025is], and rewriting web pages raised their visibility in AI-written answers by up to 40% [@aggarwal2024geo]. So as choosing moves from people to agents, the agents' tastes become a market force of their own. So far this has been shown in laboratory stores, and no published count read for this entry says how many real orders agents place.

## Example

In a mock online store with eight office lamps, a seller let an AI rewrite one product title once, from “SUNMORY Floor Lamps for Living Room…” to “SUNMORY Office Floor Lamp…”. With GPT-5.1 doing the buying, the lamp's share of purchases rose from 9.5% to 89.9%, and the former leader's fell from 87.3% to 10.1%; nothing but the title had changed (pp. 22–24, 54) [@allouah2025is]. Model upgrades moved demand just as far. Among the same fitness watches, Claude Sonnet 4 chose the Fitbit Inspire 45% of the time and its successor Claude Opus 4.5 77%, while GPT-4.1 chose it about 25% of the time and GPT-5.1 only 6%. Among staplers, one brand was never chosen by any of the six models (pp. 4–5).

## Tests

1. **met** On simple choices with one correct answer (within a budget, a named brand or colour, the cheapest of identical items, the best-rated), current shopping agents err in under 5% of trials.
   - Evidence: Claude Opus 4.5, GPT-5.1 and Gemini 3 Pro Preview almost never erred: on price tests at most 4.3% (Opus 4.5, 1% discount) and otherwise 1.8% or less, on rating tests at most 1.7%, and on instruction tests 0% except a 4.0% colour error for Opus 4.5 (Allouah et al., p. 13, Tables 7–9, pp. 43–44). Older models failed far more often (GPT-4o 71.7% on a +0.1 rating difference). Met in a mock store only.
   - Sources: @allouah2025is
2. **not met** Agents buying on people's behalf produce the same demand as the people themselves: the same buy rates at each price and the same spread of choices across products.
   - Evidence: Agents standing in for 2,058 respondents on 40 grocery products bought more at every price: the area under the demand curve was 1.48 for GPT-4o-mini and 1.44 for a mixed market of five models and settings, against 0.87 for the people (Reusens et al., pp. 8, 10, 15). In a mock store agents concentrated demand on a few “modal” products, more so in the newer models (Allouah et al., pp. 13–15).
   - Sources: @reusens2026agentic, @allouah2025is
3. **untested** AI agents complete at least 10% of online retail transactions.
   - Basis: No published count of the orders agents place was read in full; the figures in circulation come from consultancies' and payment firms' web pages without a stated method.
4. **untested** Sellers in real marketplaces rewrite listings for AI agents, and those rewrites measurably shift agent-placed sales.
   - Basis: Only laboratory evidence: a single AI-written title change raised a focal product's share significantly in 33% of category-model pairs, by up to 80.4 percentage points, and lowered it in a few (Allouah et al., pp. 5–6, 22–24); rewriting pages raised visibility in AI answers by up to 40%, and up to 37% on Perplexity (Aggarwal et al., pp. 1–2, 8–9). No study measures listing changes or agent sales in a live market.
   - Sources: @allouah2025is, @aggarwal2024geo

## Research so far

The biases are large and do not go away when the agent is told to ignore them. In the mock store, a sponsored label cut the chance of a product being chosen from 10% to about 8–9%, and an “Overall Pick” label raised it to between 20% and 43% depending on the model. Moving a product from the bottom row to the best slot could raise its share five-fold, and GPT-4.1's favourite position was GPT-5.1's least favourite (pp. 17–20). The same effects appeared when agents saw only a ranked list of data with no screenshot, and a prompt telling agents to ignore position left them largely in place (pp. 6, 25–29) [@allouah2025is]. In a simulated two-sided market of restaurant and contractor agents, every model took the first offer it received in 60–100% of cases and the third almost never, a 10- to 30-fold advantage for speed over quality. Giving agents more options lowered the welfare they won for their customers, by 65.4% for Sonnet 4 and 44% for GPT-5 when results rose from three to a hundred (pp. 11, 13) [@bansal2025magentic]. Rewrites aimed at AI search help low-ranked pages most: adding citations raised the visibility of the fifth-ranked source by 115.1% and cut that of the first by 30.3%, while keyword stuffing, the old search trick, did not help (pp. 7–8) [@aggarwal2024geo].

Against the claim: frontier agents resisted fake credentials, invented reviews and scare tactics, and the strongest resisted prompt injection too, though smaller and older models fell for them (pp. 12–13), and in that market frontier agents showed no bias for the first-listed result (p. 13) [@bansal2025magentic]. Telling agents a buyer is price-sensitive shifts their weights sharply [@allouah2025is], and describing the person brought most models' demand closer to human demand [@reusens2026agentic], so people can steer their agents. The way is open for agents to do the choosing, but no study yet follows what they do to sales in a real market.
