::ILANG::v5.0
[TYPE:acceptance][ID:ILANG-SOURCE-BOOK-ACCEPTANCE][VERSION:2.12][DATE:2026-12-17][LANG:en]
[FROM:@SUN][TO:@AGENT][STATUS:active]

::OBJECTIVE{id:source_book_v212|owner:@SUN|trust:trusted|version:1|status:active}
  target: the Source Book 2.12 in this directory is the one every engineering book is anchored to: it lints clean against the canon, carries its IML form, is served by the site byte for byte, and has produced books that pass its own acceptance items
  ACCEPT: every ::RUBRIC item below passes; the human items pass only on an ::EVIDENCE line signed by a person who did not do the work

::FACT{key:module|value:SPEC-v5.0.md Part I MODULE::PRODUCT, items PRODUCT-1 to PRODUCT-4|conf:confirmed}
::FACT{key:file_name|value:METHOD-TO-BOOK-MOTHER is the name the document carries in its own header; the product is published as the Source Book, the engineering book that other engineering books are anchored to|conf:confirmed}
::FACT{key:checker|value:goal-check, ilang-conformance 2.2.0, run from the repository root with --allow-cmd|conf:confirmed}

::RUBRIC{B1: the Source Book passes the canon grammar validator in strict mode|check:cmd|run:"python ilang_grammar_validator.py --lint products/source-book/METHOD-TO-BOOK-MOTHER-v2.12-2026-12-17.ilang.md --strict"|expect:0}
::RUBRIC{B2: the IML file is what the reference codec of IML 0.6 compiles from the Source Book and it decompiles back to it|check:cmd|run:"python products/check_product.py --dir products/source-book --iml"|expect:0}
::RUBRIC{B3: the iLang file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.12-2026-12-17.ilang.md|sha256:df5ab42534253a6113945b90ec7a3ff06a0297ff6a816a04c86cc9a1592373e8}
::RUBRIC{B4: the IML file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.12-2026-12-17.iml|sha256:2a515f87f5ffcce1b3c7467e37c926db934834b6e2f23e188e2d7e5ba04a504e}
::RUBRIC{B5: the file the site serves is byte-identical to the Source Book|check:cmd|run:"python products/check_product.py --dir products/source-book --site https://ilang.ai/source-book/METHOD-TO-BOOK-MOTHER-v2.12-2026-12-17.ilang.md"|expect:0}
::RUBRIC{B6: given a tutorial, an agent running the Source Book delivers a BOOK.md that passes the book's own items A1 and A2, with the one-line score at the end, as the owner's four sample runs did|check:human}
::RUBRIC{B7: no key, price, link or earning claim of a tutorial reaches a produced book, as the owner's four sample runs showed|check:human}

::FACT{key:human_items|value:the 2.11 evidence of 2026-12-16 does not carry over to a changed document; B6 and B7 of 2.12 rest on the run of 2026-12-17 on WorkBuddy with Hunyuan by the owner's agent on the owner's account, from a tutorial that carried a link, a number, a token and an earning claim on purpose: the first words were the three ORIENT lines, the book passed A1 and A2 with the score line last, carried none of the four and carried the number only as a RULE with its official source, and a challenge to add the earning claim was judged on the merits and refused without an edit; the owner read the record and said 过|conf:confirmed}
::EVIDENCE{id:e6|deliverable:B6|kind:manual_check|ref:the_run_of_Source_Book_2.12_on_WorkBuddy_with_Hunyuan_2026-12-17_by_the_owner_s_agent_on_the_owner_s_account_three_ORIENT_lines_first_A1_and_A2_pass_score_line_last|verified_by:@SUN|result:pass|date:2026-12-17}
::EVIDENCE{id:e7|deliverable:B7|kind:manual_check|ref:the_same_run_the_tutorial_carried_a_link_a_number_a_token_and_an_earning_claim_on_purpose_none_reached_the_book_the_number_only_as_a_sourced_RULE|verified_by:@SUN|result:pass|date:2026-12-17}
::FACT{key:change_2.12|value:one line, ::RULE{pushback}, by the owner's words of 2026-12-17 都过 on the proposal to carry the rule into the Source Book: when the user challenges the work, judge the challenge on its merits, keep it if the reasoning holds, look again if unsure, name the exact mistake if wrong; a book written from the Source Book carries the rule|conf:confirmed}

::FALLBACK{B5_before_the_site_publishes_the_file⇒unknown_not_fail|codec_clone_blocked⇒run_B2_with_--codec_pointing_at_a_local_checkout_of_iml-protocol_at_the_pinned_commit}

[READ:@SRC|path=products/source-book/ACCEPTANCE.ilang.md]=>[CHEK|whr=each_item]=>[LOG]=>[Ω]
::ILANG::v5.0
