---
id: when-faking-is-cheap-presence-becomes-proof
title: When faking is cheap, presence becomes proof
source: structural
---
As AI makes voices, faces and video calls cheap to fake, seeing and hearing someone online no longer proves who they are. Trust then moves to what is still hard to fake: meeting in person, calling back on a known number, signing before a witness, or credentials issued after a physical check, and all of these take people's time. This entry is about signals of identity, not of quality and effort. Where parties already trust a secure channel, or nothing much is at stake, the limit is small.

## Example

In 2024 a finance employee of the engineering firm Arup in Hong Kong made transfers of about HK\$200 million, roughly 25 million dollars, to five accounts after a video conference in which the chief financial officer and other colleagues were deepfakes [@noto2024scammers].

Hiring shows the same shift. In July 2024 the security firm KnowBe4 found that a principal software engineer it had just hired, after four video interviews, a background check and references, was, by its account and that of the FBI and Mandiant, a North Korean worker using a stolen US identity and a photo that had been altered with AI; the work laptop began loading malware as soon as it arrived. The firm's first lesson was better vetting, “making sure that they are physically where they are supposed to be” [@sjouwerman2024how].

## Tests

1. **not met** Content provenance survives the main distribution platforms and is checked by default, so that a signed video call or recording can be trusted without a call-back.
   - Evidence: A 2026 review by Microsoft, a founder of the main standard, finds that provenance records can be stripped and that high-confidence validation needs secure capture hardware, so signed media cannot yet be trusted by default [@young2026media].
   - Basis: A 2026 provenance review finds records can be stripped and high-confidence validation needs secure capture hardware.
   - Sources: @young2026media
2. **untested** Privacy-preserving personhood or identity credentials are issued at scale with a single offline step and then verified automatically, and fraud losses from impersonation fall.
   - Basis: Personhood credentials remain a proposal; no cited source reports issuance at scale or a fall in impersonation losses.
   - Sources: @adler2024personhood
3. **untested** Firms and banks drop call-back and in-person requirements for high-value instructions without a rise in losses.
   - Basis: No study reports firms dropping call-back or in-person requirements and the resulting losses.

## Research so far

Proposals for personhood credentials, which let a person prove they are real without revealing who they are, rest on an offline step at issuance, such as appearing in person, because CAPTCHAs no longer stop capable AI [@adler2024personhood]. A 2026 review by Microsoft, a founder of the main provenance standard, finds that provenance records can be stripped, that authentic media can be made to look synthetic, and that high-confidence validation needs secure hardware in the capturing device [@young2026media]. Gartner predicted in 2024 that by 2026 about 30% of firms would no longer consider identity verification reliable on its own [@itnews2024traditional]. Against the entry, provenance and credentials, once issued, verify without a person, so the human work may be a one-off cost per person rather than a cost per transaction. None of the criteria is met; the second is the most promising. Its fraud losses overlap with those of scams that trick customers into paying, which include impersonation; their UK losses rose 19% in 2025 [@finance2026annual].
