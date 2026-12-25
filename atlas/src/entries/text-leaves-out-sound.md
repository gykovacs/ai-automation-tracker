---
id: text-leaves-out-sound
title: Text leaves out sound†
source: capability
---
Text models see tokens, not syllables, stress or tone. Their tokens often cut across syllable boundaries, and words cut that way are encoded worse for syllable counting and rhyme [@liao2026tokenization]; models also lag well behind people at counting syllables and finding rhymes. Where meaning rides on sound, as in lyrics, verse and speech, the check that matters is hearing the result. Models translating songs miss the syllable counts on most lines even when they are given them [@cho2025mavl]. Some languages add difficulties of their own, Hungarian among them. Its stress falls on the first syllable of every word [@goedemans2013fixed], which a melody must respect, and it builds words by adding suffixes [@dryer2013prefixing]. It is also split more finely: the GPT-4 tokenizer needs 2.15 times as many tokens as English for the same text in Hungarian, against 1.64 in Italian [@petrov2023language]. A singer hears the misfit at once. Models that work on bytes or audio, or that check their output with a syllable counter, narrow this gap [@belouadi2022bygpt; @cho2025mavl; @chiu2026ipa], so it is partly one of design, not of principle. Where the meaning is all in the text, this limit does not apply.

## Example

When GPT-4o translated songs from animated films into Spanish, French, Korean and Japanese, it missed the syllable count of the original on 68–94% of lines even when it was given the counts, against 35–61% for the professional dubbed versions [@cho2025mavl].

## Tests

1. **not met** † On phonology benchmarks such as syllable counting and rhyme generation, text models reach the accuracy of people, on rare words as well as common ones.
   - Evidence: The best model counted syllables correctly 55.3% of the time against 90.0% for people, and GPT-4 found rhymes for 69.1% of common and 46.1% of rare words against 86.4% and 60.4%; these are early-2024 models [@suvarna2024phonologybench].
   - Basis: Best model 55.3% vs 90.0% human on syllables; GPT-4 69.1%/46.1% vs 86.4%/60.4% on rhymes (early-2024 models).
   - Sources: @suvarna2024phonologybench
2. **untested** † In blind tests with professional singers or lyricists, lyrics that models write or translate to fit a given melody, including in languages with fixed initial stress such as Hungarian, are judged as singable as professional work.
   - Basis: REFFLY is English-only and compared with baselines, not professionals, and no benchmark tests singability in low-resource languages against professional lyricists.
   - Sources: @zhao2024reffly

## Research so far

The best language model counted syllables correctly 55% of the time on a benchmark of English phonology, against 90% for people, and GPT-4 found rhymes for 69.1% of common and 46.1% of rare words, against 86.4% and 60.4% for people; the models were tested in early 2024, before reasoning models [@suvarna2024phonologybench]. GPT-4 misaligns prominent words with prominent notes and drops syllables when fitting lyrics to a melody. A dedicated revision model beat GPT-4 by 25% in musicality and text quality [@zhao2024reffly]. This is English-only and judged against baselines rather than professionals. Speech-native models narrow the gap of modality: Moshi models speech directly and is designed to keep the emotion and non-speech sounds that a text pipeline loses, with a latency of 200 ms in practice [@defossez2024moshi]. No benchmark was found that tests singability in low-resource languages against professional lyricists. In the dubbing study of the example, the authors' own model, which also sees the audio and video and reasons about syllables step by step, missed 22–60%, fewer than the dubbed versions in Spanish, Korean and Japanese [@cho2025mavl]. Without tools, three Claude models left about four lines in five off-count when translating English lyrics into Chinese. Asked to count for itself, one model still left about one in four. With a deterministic syllable counter in the loop the error fell below 1% of the counts on completed items [@chiu2026ipa]. In listeners' ratings of sung translations, the syllable-count distance did not predict how singable the lyrics were judged, while a measure of consonant clusters and vowel openness did [@liu2026towards]. So counting can be fixed by tools; what remains is stress and sound. None of these studies measures whether stressed syllables fall on strong beats, and none covers Hungarian; for Czech, which also stresses the first syllable, GPT-4 is reported to struggle with the structure of strophes, though without numbers [@chudoba2024gpt].

How far from the criteria: the first is not met for the models tested, and the second is untested. The strongest counter is design: token-free and speech-native models narrow the gap, and a syllable counter in the loop nearly removes counting errors, so the limit is partly one of how text models are built and used. It holds most firmly for stress and for how the result sounds.
