# Products

The products that iLang itself publishes live here, in the canon repository, under the rule the canon sets for them: `::MODULE::PRODUCT` in [SPEC-v5.0.md](../SPEC-v5.0.md), Part I. In short:

- **PRODUCT-1** A product is written in iLang. Natural language stands in values only.
- **PRODUCT-2** A product ships with its IML form: the same document compiled with the reference codec of [iml-protocol](https://github.com/ilang-ai/iml-protocol), at the current stable version of IML. The iLang file is for people and models; the IML file is for programs.
- **PRODUCT-3** Its acceptance items are `::RUBRIC` declarations with a check that [goal-check](https://github.com/ilang-ai/ilang-conformance/tree/main/goal) can run; an item code cannot decide is `check:human` and waits for a person. The one who did the work does not confirm its own items.
- **PRODUCT-4** When a product has finished a task it ends with one line giving the action score S, to two decimals; the full `::JUDGE{v5.0}` block is written when the user asks.

Nothing in this directory is normative. The canon is the five `SPEC*.md` files at the root; a product reads the canon and does not change it. The runtime bundles do not include products.

## Why here

Decision of the owner, 2026-10-29: products, templates and engineering books published by iLang go into this directory, not into new repositories. The repository's release carries them: a product is archived and cited through the version of ilang-spec that first ships it, and through the versions that change it. Concept DOI of the repository: [10.5281/zenodo.21821452](https://doi.org/10.5281/zenodo.21821452).

## Index

| Product | Version | iLang | IML | Acceptance | First shipped in |
|---|---|---|---|---|---|
| SOUL: a judgment layer for an AI's default persona | 2.1 (2026-11-28) | [soul/SOUL.ilang.md](soul/SOUL.ilang.md) | [soul/SOUL.iml](soul/SOUL.iml) | [soul/ACCEPTANCE.ilang.md](soul/ACCEPTANCE.ilang.md) | 5.0.2 |
| Source Book: the engineering book every engineering book is anchored to; a tutorial in, an executable iLang engineering book out | 2.10 (2026-11-28) | [source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.ilang.md](source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.ilang.md) | [source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.iml](source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.iml) | [source-book/ACCEPTANCE.ilang.md](source-book/ACCEPTANCE.ilang.md) | 5.0.3 |
| Mem-Forever: the memory layer; memory as a derivation from the keys: a ledger of every door, encoded at rest in the owner's private repository (reversible, not encryption), opened on a machine after the owner's grant and sealed only when pairing, a key that reaches the model only when the work reaches its door, the owner recognized by trajectory, a source on every block, one review gate for every writer, a hand-off at every milestone (MODULE::MEMORY implemented; template repository github.com/ilang-ai/Mem-Forever) | 3.3 (2026-11-29) | [mem-forever/MEM-FOREVER.ilang.md](mem-forever/MEM-FOREVER.ilang.md) | [mem-forever/MEM-FOREVER.iml](mem-forever/MEM-FOREVER.iml) | [mem-forever/ACCEPTANCE.ilang.md](mem-forever/ACCEPTANCE.ilang.md) | 5.0.6 |
| Media Chain: the judgment chain of a generated image or video, one GEN line and one JUDGE block, stored verbatim in the file before the generator platform signs it, as a C2PA assertion when we sign, as an XMP sidecar when the format carries no C2PA | 1.2 (2026-11-18) | [media-chain/MEDIA-CHAIN.ilang.md](media-chain/MEDIA-CHAIN.ilang.md) | [media-chain/MEDIA-CHAIN.iml](media-chain/MEDIA-CHAIN.iml) | [media-chain/ACCEPTANCE.ilang.md](media-chain/ACCEPTANCE.ilang.md) | 5.0.14 |
| Code Chain: the same judgment chain for a change to a repository, one FACT line with the owner's words verbatim and one JUDGE block, stored verbatim at the end of the commit message under the label ai.ilang.chain, read back from git log by a gate; first run on DeepSeekHarness | 1.1 (2026-11-19) | [code-chain/CODE-CHAIN.ilang.md](code-chain/CODE-CHAIN.ilang.md) | [code-chain/CODE-CHAIN.iml](code-chain/CODE-CHAIN.iml) | [code-chain/ACCEPTANCE.ilang.md](code-chain/ACCEPTANCE.ilang.md) | 5.0.17 |
| Paper Chain: the same judgment chain for a paper, one FACT line with the author's declaration verbatim (what the AI did, the hash of the process record) and one JUDGE block, stored verbatim in the PDF's XMP, a docx custom XML part or a tex comment block; a verifier reports the chain and the marker counts and never a verdict on a person; since 1.1 the verifier's report is the subtraction of DNA-2; first verifier humanizer.solutions | 1.1 (2026-12-09) | [paper-chain/PAPER-CHAIN.ilang.md](paper-chain/PAPER-CHAIN.ilang.md) | [paper-chain/PAPER-CHAIN.iml](paper-chain/PAPER-CHAIN.iml) | [paper-chain/ACCEPTANCE.ilang.md](paper-chain/ACCEPTANCE.ilang.md) | 5.1.8 |

## Layout of a product directory

```
products/<name>/
  <NAME>.ilang.md        the product, an iLang document; its own version and date are in its header line
  <NAME>.iml             the same document compiled by the reference codec of IML
  ACCEPTANCE.ilang.md    the acceptance items (::RUBRIC), and the ::EVIDENCE lines a person adds for the human items
  README.md              the explanation in plain English: what the product is, where it goes, what each line makes the AI do; the
                         page on ilang.ai is generated from it, so the explanation carries the product's version and DOI
  (checks)               products/check_product.py runs the IML round trip, the length and the site check for any product directory
```

## Checks

The CI of this repository lints every `*.ilang.md` under `products/` in strict mode and runs each product's IML round trip. The acceptance file is read by goal-check from the repository root:

```
python ../ilang-conformance/goal/goal_check.py products/soul/ACCEPTANCE.ilang.md --allow-cmd
```

Exit code 0 means every item passed; 2 means the human items are still waiting for a person; 1 means an item failed.
