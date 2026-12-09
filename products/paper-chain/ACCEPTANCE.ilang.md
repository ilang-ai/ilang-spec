::ILANG::v5.0
[TYPE:acceptance][ID:ILANG-PAPER-CHAIN-ACCEPTANCE][VERSION:1.0][DATE:2026-12-09][LANG:en]
[FROM:@SUN][TO:@TESTER][STATUS:active]

::OBJECTIVE{id:paper_chain_v10|owner:@SUN|trust:trusted|version:1|status:active}
  target: the Paper Chain 1.0 product in this directory is the one an agent loads to put the author's declaration and the judgment inside a paper and the one a verifier reads back: it lints clean against the canon, carries its IML form, fits one instruction field, seals into a PDF and a docx and reads back byte for byte, and its first verifier reports counts and a mode and never a verdict on a person
  ACCEPT: every ::RUBRIC item below passes; the human items pass only on an ::EVIDENCE line that names a record made by someone or something other than the author of the product, a tester's run or a CI run; that line is the tester's own text, stored verbatim in records/

::FACT{key:module|value:SPEC-v5.0.md Part I MODULE::PRODUCT, items PRODUCT-1 to PRODUCT-4; the vocabulary it uses is the FACT declaration of §1, SPEC-v5.0.md Part II §1 §2 §4 (eleven dimensions, f_v5, the frozen JUDGE block) and MODULE::DNA DNA-2 VERIFY (a verdict on a person has no checker and is inferred at most); the siblings products/media-chain and products/code-chain use the same chain for a media file and a commit|conf:confirmed}
::FACT{key:owner|value:decision of @SUN on 2026-12-09, 做, after his question whether iLang could detect the people who write with AI and the answer that it must not: the product verifies the chain, not the person; the product lives under products/ of ilang-spec; the first verifier is humanizer.solutions, the SAS-v0.1 site of ilang-ai/humanizer, whose 2,880-passage benchmark shows 26.4 percent of authentic ESL grant proposals flagged and whose counterexample SX-001 records 61.4 percent on pre-2022 non-native STEM abstracts|conf:confirmed}
::FACT{key:release|value:by the owner's words of 2026-12-09, 都可以 发: the name is Paper Chain, the XMP namespace is https://ilang.ai/ns/chain/ with the prefix ai.ilang, and the product ships with ilang-spec 5.1.8; one review of the draft (six blockers, all taken in their shortest form) before he saw it|conf:confirmed}
::FACT{key:first_verifier_today|value:on 2026-12-09 POST /api/v1/audit returned verdict_band, synthetic_signal_index and a JUDGE vector whose cer, evd, aut and ine are computed from marker counts, and no lexicon version; C8 passes only when the paper-chain report drops the band and the index, names the lexicon version, and its block judges the act of verifying|conf:confirmed}
::FACT{key:checker|value:goal-check, ilang-conformance goal/goal_check.py, run from this repository's root with --allow-cmd; the validators ilang_grammar_validator.py and ilang_judge_validator.py of ilang-spec sit at the root|conf:confirmed}
::FACT{key:disclosure_policies|value:read on 2026-12-09: the Nature Portfolio AI policy page lists disclosure as permitted use that demonstrates human accountability; the Elsevier generative AI policy page requires a disclosure statement upon submission; the chain is the one-line, verifiable form of that disclosure|conf:confirmed}

::RUBRIC{C1: PAPER-CHAIN.ilang.md passes the canon grammar validator in strict mode|check:cmd|run:"python -X utf8 ilang_grammar_validator.py --lint products/paper-chain/PAPER-CHAIN.ilang.md --strict"|expect:0}
::RUBRIC{C2: PAPER-CHAIN.iml is what the reference codec of IML 0.6 compiles from PAPER-CHAIN.ilang.md and it decompiles back to it|check:cmd|run:"python -X utf8 products/check_product.py --dir products/paper-chain --iml"|expect:0}
::RUBRIC{C3: the iLang file is the released one|check:file|path:products/paper-chain/PAPER-CHAIN.ilang.md|sha256:93f46c2ad8773b9d548b59e74824b88dfb814c23d91d8ddfda27d46ad8240788}
::RUBRIC{C4: the IML file is the released one|check:file|path:products/paper-chain/PAPER-CHAIN.iml|sha256:36b1b75a03c17d2d96810ceeba7fc6d3d237ea89807cc34cb2fae83b15d9e5f9}
::RUBRIC{C5: the document fits one instruction field, at most 6000 characters|check:cmd|run:"python -X utf8 products/check_product.py --dir products/paper-chain --length 6000"|expect:0}
::RUBRIC{C6: a chain written into a PDF as the XMP property chain in the namespace https://ilang.ai/ns/chain/ (prefix ai.ilang) reads back byte-identical with an XMP reader, and a PDF signature applied afterwards validates with the chain inside|check:human}
::RUBRIC{C7: a chain written into a docx as the custom XML part ai.ilang.chain reads back byte-identical after the file is opened and saved by a word processor (Word's Inspect Document removes custom XML parts; the tester does not run it)|check:human}
::RUBRIC{C8: the first verifier, given a sealed paper, reports chain present, chain intact, the declaration verbatim, the marker counts with the lexicon version and the mode, and its output contains no probability and no sentence that says a person or a passage is AI-written|check:human}
::RUBRIC{C9: the first verifier, given an authentic non-native English abstract from the SAS-03 cohort with no chain, reports chain absent and a mode of M5 with the instruction to ask the author, not a verdict|check:human}
::RUBRIC{C10: a reader given only the chain of one paper names the author, what the AI did in his words, and the mode, and the answer matches the chain|check:human}
::RUBRIC{C11: a tester who edits one byte of the chain of a sealed and signed paper gets chain broken from the verifier with the signature named, and one who shows a record whose manifest does not hash to the record field gets record does not match, with the two hashes shown|check:human}

::FALLBACK{codec_clone_blocked⇒run_C2_with_--codec_pointing_at_a_local_checkout_of_iml-protocol_at_the_pinned_commit|no_XMP_writer_on_the_tester's_machine⇒C6_is_run_with_the_sidecar_form_and_the_EVIDENCE_line_says_so}

[READ:@SRC|path=products/paper-chain/ACCEPTANCE.ilang.md]=>[CHEK|whr=each_item]=>[LOG]=>[Ω]
::ILANG::v5.0
