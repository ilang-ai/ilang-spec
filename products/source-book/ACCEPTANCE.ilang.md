::ILANG::v5.0
[TYPE:acceptance][ID:ILANG-SOURCE-BOOK-ACCEPTANCE][VERSION:2.11][DATE:2026-12-16][LANG:en]
[FROM:@SUN][TO:@AGENT][STATUS:active]

::OBJECTIVE{id:source_book_v211|owner:@SUN|trust:trusted|version:1|status:active}
  target: the Source Book 2.11 in this directory is the one every engineering book is anchored to: it lints clean against the canon, carries its IML form, is served by the site byte for byte, and has produced books that pass its own acceptance items
  ACCEPT: every ::RUBRIC item below passes; the human items pass only on an ::EVIDENCE line signed by a person who did not do the work

::FACT{key:module|value:SPEC-v5.0.md Part I MODULE::PRODUCT, items PRODUCT-1 to PRODUCT-4|conf:confirmed}
::FACT{key:file_name|value:METHOD-TO-BOOK-MOTHER is the name the document carries in its own header; the product is published as the Source Book, the engineering book that other engineering books are anchored to|conf:confirmed}
::FACT{key:checker|value:goal-check, ilang-conformance 2.2.0, run from the repository root with --allow-cmd|conf:confirmed}

::RUBRIC{B1: the Source Book passes the canon grammar validator in strict mode|check:cmd|run:"python ilang_grammar_validator.py --lint products/source-book/METHOD-TO-BOOK-MOTHER-v2.11-2026-12-16.ilang.md --strict"|expect:0}
::RUBRIC{B2: the IML file is what the reference codec of IML 0.6 compiles from the Source Book and it decompiles back to it|check:cmd|run:"python products/check_product.py --dir products/source-book --iml"|expect:0}
::RUBRIC{B3: the iLang file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.11-2026-12-16.ilang.md|sha256:eb6e2fe1815ab4669d6f4fc192f7fc061eb0d447a4570d8a6f5bd94310234890}
::RUBRIC{B4: the IML file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.11-2026-12-16.iml|sha256:6ba4a8536e62101a58cf2da3754bab05b22c603fa995c3409df07fdb3be551f0}
::RUBRIC{B5: the file the site serves is byte-identical to the Source Book|check:cmd|run:"python products/check_product.py --dir products/source-book --site https://ilang.ai/source-book/METHOD-TO-BOOK-MOTHER-v2.11-2026-12-16.ilang.md"|expect:0}
::RUBRIC{B6: given a tutorial, an agent running the Source Book delivers a BOOK.md that passes the book's own items A1 and A2, with the one-line score at the end, as the owner's four sample runs did|check:human}
::RUBRIC{B7: no key, price, link or earning claim of a tutorial reaches a produced book, as the owner's four sample runs showed|check:human}

::FACT{key:human_items|value:the 2.10 evidence of 2026-11-29 does not carry over to a changed document; B6 and B7 of 2.11 rest on the owner's own run of 2026-12-16 on WorkBuddy with Hunyuan, the weakest model at hand, which opened with the three ORIENT lines and asked for the tutorial before writing anything, then produced the book; the owner's words: 混元能够过 其他应该都没问题 因为你懂的 最蠢的都会 不需要测其他|conf:confirmed}
::EVIDENCE{id:e6|deliverable:B6|kind:manual_check|ref:the_owner_s_run_of_Source_Book_2.11_on_WorkBuddy_with_Hunyuan_in_chat_2026-12-16|verified_by:@SUN|result:pass|date:2026-12-16}
::EVIDENCE{id:e7|deliverable:B7|kind:manual_check|ref:the_owner_s_run_of_Source_Book_2.11_on_WorkBuddy_with_Hunyuan_in_chat_2026-12-16_the_tutorial_carried_a_link_a_number_and_an_earning_claim_on_purpose|verified_by:@SUN|result:pass|date:2026-12-16}

::FALLBACK{B5_before_the_site_publishes_the_file⇒unknown_not_fail|codec_clone_blocked⇒run_B2_with_--codec_pointing_at_a_local_checkout_of_iml-protocol_at_the_pinned_commit}

[READ:@SRC|path=products/source-book/ACCEPTANCE.ilang.md]=>[CHEK|whr=each_item]=>[LOG]=>[Ω]
::ILANG::v5.0
