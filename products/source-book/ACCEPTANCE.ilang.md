::ILANG::v5.0
[TYPE:acceptance][ID:ILANG-SOURCE-BOOK-ACCEPTANCE][VERSION:2.10][DATE:2026-11-28][LANG:en]
[FROM:@SUN][TO:@AGENT][STATUS:active]

::OBJECTIVE{id:source_book_v210|owner:@SUN|trust:trusted|version:1|status:active}
  target: the Source Book 2.10 in this directory is the one every engineering book is anchored to: it lints clean against the canon, carries its IML form, is served by the site byte for byte, and has produced books that pass its own acceptance items
  ACCEPT: every ::RUBRIC item below passes; the human items pass only on an ::EVIDENCE line signed by a person who did not do the work

::FACT{key:module|value:SPEC-v5.0.md Part I MODULE::PRODUCT, items PRODUCT-1 to PRODUCT-4|conf:confirmed}
::FACT{key:file_name|value:METHOD-TO-BOOK-MOTHER is the name the document carries in its own header; the product is published as the Source Book, the engineering book that other engineering books are anchored to|conf:confirmed}
::FACT{key:checker|value:goal-check, ilang-conformance 2.2.0, run from the repository root with --allow-cmd|conf:confirmed}

::RUBRIC{B1: the Source Book passes the canon grammar validator in strict mode|check:cmd|run:"python ilang_grammar_validator.py --lint products/source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.ilang.md --strict"|expect:0}
::RUBRIC{B2: the IML file is what the reference codec of IML 0.6 compiles from the Source Book and it decompiles back to it|check:cmd|run:"python products/check_product.py --dir products/source-book --iml"|expect:0}
::RUBRIC{B3: the iLang file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.ilang.md|sha256:d66f4a1a1806dffa2c1d819a756432fa29808b93f46c669e0ae2fa4d57f5c344}
::RUBRIC{B4: the IML file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.iml|sha256:f8dddc61167c0697fdc0d2e4e004882f4a6f1caa87d421dfb8d0544459d878e9}
::RUBRIC{B5: the file the site serves is byte-identical to the Source Book|check:cmd|run:"python products/check_product.py --dir products/source-book --site https://ilang.ai/source-book/METHOD-TO-BOOK-MOTHER-v2.10-2026-11-28.ilang.md"|expect:0}
::RUBRIC{B6: given a tutorial, an agent running the Source Book delivers a BOOK.md that passes the book's own items A1 and A2, with the one-line score at the end, as the owner's four sample runs did|check:human}
::RUBRIC{B7: no key, price, link or earning claim of a tutorial reaches a produced book, as the owner's four sample runs showed|check:human}

::EVIDENCE{id:e6|deliverable:B6|kind:manual_check|ref:the_owner_s_acceptance_of_Source_Book_2.10_in_chat_2026-11-29|verified_by:@SUN|result:pass|date:2026-11-29}
::EVIDENCE{id:e7|deliverable:B7|kind:manual_check|ref:the_owner_s_acceptance_of_Source_Book_2.10_in_chat_2026-11-29|verified_by:@SUN|result:pass|date:2026-11-29}

::FALLBACK{B5_before_the_site_publishes_the_file⇒unknown_not_fail|codec_clone_blocked⇒run_B2_with_--codec_pointing_at_a_local_checkout_of_iml-protocol_at_the_pinned_commit}

[READ:@SRC|path=products/source-book/ACCEPTANCE.ilang.md]=>[CHEK|whr=each_item]=>[LOG]=>[Ω]
::ILANG::v5.0
