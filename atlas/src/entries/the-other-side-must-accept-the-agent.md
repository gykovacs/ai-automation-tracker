---
id: the-other-side-must-accept-the-agent
title: The other party must agree to deal with an agent
source: institutional
---
An agent can buy, book, pay or file only where the website, bank or marketplace on the other side lets it in, and counterparties may refuse: to protect their customers, their data or their own agents, or because no one knows who pays when an agent's purchase goes wrong. So how far agents reach is negotiated firm by firm, by people. Where an agent works only inside its owner's own systems, the limit is small.

## Example

Amazon told the AI firm Perplexity before launch that its shopping agent was not permitted on Amazon's store, told it again afterwards, sued in November 2025 and won a preliminary injunction in March 2026. In August 2026 the appeals court vacated it, holding that the user, not the agent's maker, accesses the site, while noting that Amazon may still regulate access through its terms of service [@circuit2026amazon].

Network intermediaries refuse too. In August 2025 Cloudflare reported that when Perplexity's declared crawler was blocked, it fetched pages through a generic browser impersonating Chrome on macOS, across tens of thousands of domains and millions of requests a day; Cloudflare de-listed it as a verified bot and added rules to block it. It held up ChatGPT's agent, which stopped when a site disallowed it and signs its requests, as the practice it wants (pp. 2, 4, 6) [@tatoris2025perplexity].

## Tests

1. **not met** Most large retailers, banks and public portals accept identified AI agents by default, and agent traffic is no longer blocked or challenged more often than human traffic.
   - Evidence: Refusal is the default at a large intermediary: from 15 September 2026 Cloudflare blocks agent traffic by default on ad-carrying pages of new domains [@cloudflare2026your], and it de-listed an AI firm whose crawlers evaded blocks [@tatoris2025perplexity]; against this, an appeals court held that the user, not the agent's maker, accesses a site, though Amazon may still regulate access by its terms [@circuit2026amazon].
   - Basis: Cloudflare blocks agent traffic by default on some pages from September 2026 and de-listed an agent that evaded blocks.
   - Sources: @cloudflare2026your, @tatoris2025perplexity, @circuit2026amazon
2. **not met** Liability for agent-initiated payments is fixed by law or network rules, so that banks no longer restrict agents' access to accounts.
   - Evidence: Card networks have agent frameworks but “no liability shift exists yet”, and US payment rules cover no agent buying the wrong thing [@suresh2026agentic]; some large US banks restricted outside agents' account access in October 2026, per a brief relying on trade press [@castelaolopez2026know].
   - Basis: Liability for agent payments is unsettled: card networks have agent frameworks but 'no liability shift exists yet', and US payment rules have no framework for an agent buying the wrong thing (Worldpay); some large US banks restricted outside agents' account access in October 2026 (per a policy brief relying on trade press).
   - Sources: @castelaolopez2026know, @suresh2026agentic
3. **untested** Agents complete a representative set of cross-organisation tasks (buying, booking, claiming, filing) without a person having to step in because the counterparty refused or demanded a human.
   - Basis: No reviewed study measures agents completing representative cross-organisation tasks without counterparty refusal; an unreviewed, internally inconsistent benchmark report on 153 live-website tasks attributes roughly 8-25% of runs per model to CAPTCHA or bot-detection failures (ClawBench report, 11 Apr 2026).
   - Sources: @wang2026clawbench

## Research so far

Refusal is common and contested. Besides the de-listing in the example, from 15 September 2026 Cloudflare blocks agent traffic by default on ad-carrying pages of new domains [@cloudflare2026your]. Visa launched a protocol in October 2025 so that merchants can recognise trusted agents, noting that bot defences “can mistakenly block legitimate agentic transactions” [@visa2025visa]. Responsibility for agent payments is unsettled, and according to a policy brief that relies on trade press, some large United States banks restricted outside agents' access to customer accounts in October 2026 [@castelaolopez2026know]. A payments firm reports that the card networks have launched frameworks for agent transactions, but “no liability shift exists yet”, and US payment rules have no framework for an agent that buys something other than what the shopper asked for [@suresh2026agentic]. On live websites, an unreviewed benchmark report of 153 tasks, such as ordering food or booking travel, found CAPTCHAs or bot detection behind roughly 8 to 25% of runs per model, but its counts are internally inconsistent [@wang2026clawbench]. Against the entry, courts may not let platforms exclude agents through computer-crime law (see the example), and signed-agent protocols let counterparties accept agents automatically once a policy is set. The first two criteria are not met and the third has not been measured; the first two are being worked on, which would turn refusal from a case-by-case human decision into a policy set once.
