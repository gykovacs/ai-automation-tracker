---
id: the-law-may-restrict-what-ai-learns-from
title: The law may restrict what AI learns from
source: institutional
---
Courts, copyright law, licensing and opt-outs may restrict what AI can learn from, and at what price. Two United States trial courts have found training on books to be fair use, one on bought copies and one on pirated ones. But an appeals court found that training a competing tool on copied material was not fair use. Settlements and European rules are putting a price on access [@web2026anthropic; @parliament2024regulation]. Where they do, those who own fresh human work gain bargaining power, and AI's access to new knowledge depends on paying them.

## Example

Anthropic agreed to pay \$1.5 billion, about \$3,000 a book, to the rightsholders, authors and publishers, of some 500,000 books it had downloaded from pirate libraries to train its models; training on bought books had been held fair use, so the payment was for how the books were acquired; a court gave final approval in July 2026 [@web2026anthropic; @office2025bartz].

Where the AI competes with its source, a court has already stopped the copying. ROSS Intelligence trained a legal search tool, meant to compete with Westlaw, on Westlaw's headnotes, the editors' notes on the points of law in each opinion. On 29 September 2026 the Third Circuit held that this was not fair use, noting that ROSS's AI was not generative and only returned passages from existing opinions [@circuit2026thomson].

## Tests

1. **untested** Appellate courts in the United States and the EU hold that training generative models on lawfully acquired works is non-infringing, and licence prices for training data fall rather than rise.
   - Evidence: Untested: no appellate court has yet ruled on generative training, and licence prices are unmeasured. No appellate court has held generative training non-infringing: the only US appellate ruling, on non-generative ROSS, rejected fair use [@circuit2026thomson]; in the EU, Hamburg's court held dataset building lawful without deciding on training [@hamburg2025kneschke], and an Advocate General proposed the training questions be declared inadmissible [@union2026opinion]. Two trial courts found training on books fair use, below appellate level [@office2025bartz; @office2025kadrey]. Licence prices are unmeasured; Anthropic's \$1.5 billion settlement paid for pirated acquisition [@web2026anthropic].
   - Basis: No appellate court has held generative training non-infringing; the only US appellate ruling (non-generative ROSS) went against fair use. In the EU, the Hamburg Higher Regional Court held dataset building lawful under the TDM exception without deciding on training (CMS tracker on Kneschke v LAION), and an Advocate General proposed declaring the training questions in C-250/25 inadmissible, while reading the exception as covering training in principle (points 101-102, 113, pp. 39-41; point 240, p. 84). Licence prices are unmeasured.
   - Sources: @circuit2026thomson, @office2025bartz, @office2025kadrey, @hamburg2025kneschke, @union2026opinion, @web2026anthropic

## Research so far

The first appellate ruling found on AI training, the Ross case of the example, went against fair use; the court distinguished Bartz and the pending OpenAI litigation because ROSS's AI was not generative [@circuit2026thomson]. Two district courts had found training on books to be fair use [@office2025bartz; @office2025kadrey]; the Kadrey ruling was expressly narrow. In England, the High Court held that Stable Diffusion's weights do not store the training images and are not an “infringing copy”, so Getty's secondary-infringement claim failed [@j2025getty]. The court did not decide the legality of training itself: Getty abandoned that claim for lack of evidence that training took place in the United Kingdom [@j2025getty].

The converse would confirm the limit: a final appellate ruling or statute that requires licences for training generative models on copyrighted text. No such ruling or statute existed in 2026. In the EU, the Hamburg Higher Regional Court held in December 2025 that downloading images to build a training dataset was covered by the text and data mining exception, without deciding on training itself, and allowed a further appeal [@hamburg2025kneschke]. In November 2026 an Advocate General proposed that the Court of Justice declare the training questions before it inadmissible, while reading that exception as covering, in principle, the use of works to train language models [@union2026opinion]. How far from the criterion: neither branch is settled. The law now draws a line between generative and competing non-generative uses, and leaves generative training open on appeal. The strongest counter to “the law will stop it” is Getty and the two district rulings. The strongest support is Ross: where AI competes directly with its source, copying is not fair.
