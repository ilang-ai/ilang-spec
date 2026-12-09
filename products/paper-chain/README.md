# Paper Chain 1.1

**Prove it's yours.** One line inside your paper says, in your own words, what you wrote and what the AI did. A hash of your drafts goes with it. Anyone with the file can read it back and check it; nobody has to guess.

Paper Chain is the third iLang chain, after [Media Chain](../media-chain/) (inside a generated image or video) and [Code Chain](../code-chain/) (inside a git commit). The same two texts, the request and the judgment, travel inside the artifact where its hash covers them.

## The problem it answers

Journals ask authors to disclose AI use. Nature Portfolio lists disclosure as the permitted path that "demonstrates human accountability"; Elsevier requires a disclosure statement at submission. Today that disclosure is a sentence in a cover letter: unverifiable, and useless to a reader two years later.

On the other side, AI detectors answer a question nobody can answer. Our own 2,880-passage benchmark ([SAS-03](https://humanizer.solutions/)) found commercial detectors flagging **26.4%** of authentic ESL grant proposals; its counterexample SX-001 records **61.4%** on pre-2022 non-native STEM abstracts. A score like "87% AI" names no checker, so under the canon's DNA-2 VERIFY it is inferred at most; written as a verdict on a person it is a fabricated certainty. iLang does not do that, and this product is built so that it cannot.

## What the author does

1. Write one `::FACT{key:authorship ...}` line: your handle, your declaration in your own words, what the AI did in one clause (`drafted_§2`, `translated`, `edited_grammar`, or `none`), and the sha256 of your process record.
2. The process record is yours and stays with you: one manifest line per draft (time, then the draft's sha256), from git, Overleaf history or your editor's versions. Only its hash goes in the paper.
3. The model perceives the eleven values of the act of submitting this text under this declaration; code computes the mode with f_v5; the `::JUDGE{v5.0}` block passes the judge validator.
4. Seal: the two texts go into the PDF as one XMP property (`ai.ilang:chain`) before you sign, into a docx as one custom XML part, or into the main `.tex` as a comment block at the end. One chain per submission; a revision gets its own.

## What a verifier does

The verifier reads the chain back and reports five things: chain present or absent; chain intact or broken; the declaration verbatim; the counts of the 168 observable SAS-01 markers, with the lexicon version named, as evidence only; and the mode f_v5 computes. When certainty or evidence is below the gate it reports **M5** and says: ask the author for the record. It never prints a probability, and never a sentence that says a person or a passage is AI-written.

No chain means no evidence, not guilt. A journal or a school adopts Paper Chain by asking for the chain at submission; an absent chain is a request to the author, never a sanction; a count or a mode alone gates nothing (SAS-03).

## What it proves, and what it does not

The chain proves that the declaration was made in these words, that the record existed and had this hash when the paper was sealed, and, where the author signed after sealing, that neither has been altered since. It does not prove who typed each sentence. The product says so in its own BOUNDARY, because a product of the honesty item cannot claim more than its checker gives.

## Files

| File | What |
|---|---|
| `PAPER-CHAIN.ilang.md` | the product, 1.1 (2026-12-09), the document an agent loads |
| `PAPER-CHAIN.iml` | the same document compiled with the reference codec of IML 0.6 |
| `ACCEPTANCE.ilang.md` | the acceptance items; C1 to C5 by code, C6 to C12 by a tester |

First verifier: [humanizer.solutions](https://humanizer.solutions/), the SAS-v0.1 site (`/api/v1/audit`, `/mcp`); since 2026-12-09 it reports the counts with the lexicon version, the chain read back, the mode of its own act and the subtraction of DNA-2; C8 and C12 wait for a tester. Markers: [ilang-ai/humanizer](https://github.com/ilang-ai/humanizer), DOI 10.5281/zenodo.24882865. Canon: [SPEC-v5.0.md](../../SPEC-v5.0.md), MODULE::PRODUCT and MODULE::DNA DNA-2 VERIFY.
