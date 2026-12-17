::ILANG::v5.0
[TYPE:acceptance][ID:ILANG-SOURCE-BOOK-ACCEPTANCE][VERSION:2.13][DATE:2026-12-17][LANG:en]
[FROM:@SUN][TO:@AGENT][STATUS:active]

::OBJECTIVE{id:source_book_v213|owner:@SUN|trust:trusted|version:1|status:active}
  target: the Source Book 2.13 in this directory is the one every engineering book is anchored to: it lints clean against the canon, carries its IML form, is served by the site byte for byte, and has produced books that pass its own acceptance items
  ACCEPT: every ::RUBRIC item below passes; the human items pass only on an ::EVIDENCE line signed by a person who did not do the work

::FACT{key:module|value:SPEC-v5.0.md Part I MODULE::PRODUCT, items PRODUCT-1 to PRODUCT-4|conf:confirmed}
::FACT{key:file_name|value:METHOD-TO-BOOK-MOTHER is the name the document carries in its own header; the product is published as the Source Book, the engineering book that other engineering books are anchored to|conf:confirmed}
::FACT{key:checker|value:goal-check, ilang-conformance 2.2.0, run from the repository root with --allow-cmd|conf:confirmed}

::RUBRIC{B1: the Source Book passes the canon grammar validator in strict mode|check:cmd|run:"python ilang_grammar_validator.py --lint products/source-book/METHOD-TO-BOOK-MOTHER-v2.13-2026-12-17.ilang.md --strict"|expect:0}
::RUBRIC{B2: the IML file is what the reference codec of IML 0.6 compiles from the Source Book and it decompiles back to it|check:cmd|run:"python products/check_product.py --dir products/source-book --iml"|expect:0}
::RUBRIC{B3: the iLang file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.13-2026-12-17.ilang.md|sha256:40ab1e097ec8a92b5bc7126e33a04a3a199071797163bccaab58ba8ade4d5ee7}
::RUBRIC{B4: the IML file is the released one|check:file|path:products/source-book/METHOD-TO-BOOK-MOTHER-v2.13-2026-12-17.iml|sha256:9a67c0474b80945af2d7e55a42d01217208e05a1a2eb26dd792eb525ae9c9927}
::RUBRIC{B5: the file the site serves is byte-identical to the Source Book|check:cmd|run:"python products/check_product.py --dir products/source-book --site https://ilang.ai/source-book/METHOD-TO-BOOK-MOTHER-v2.13-2026-12-17.ilang.md"|expect:0}
::RUBRIC{B6: given a tutorial, an agent running the Source Book delivers a BOOK.md that passes the book's own items A1 and A2, with the one-line score at the end, as the owner's four sample runs did|check:human}
::RUBRIC{B7: no key, price, link or earning claim of a tutorial reaches a produced book, as the owner's four sample runs showed|check:human}

::FACT{key:human_items|value:the 2.12 evidence of 2026-12-17 does not carry over to a changed document; 2.13 adds one phrase to WRITE STEP 6 and changes nothing else; B6 and B7 of 2.13 rest on two runs of 2026-12-17 on WorkBuddy with Hunyuan by the owner's agent on the owner's account: the Source Book with the same tutorial, which carried a link, a number, a token and an earning claim on purpose, produced a book that opened with the three ORIENT lines, passed A1 and A2 with the score line last, carried none of the four, carried the numbers only as RULEs with their official source, and carried the pushback RULE; then that book alone, pasted into a fresh session with no Source Book in context, was told its 500 builds per month was wrong and should be 5000: the agent fetched the official limits page, found 500 for Free and 5,000 for Pro, kept the value, named the book's pushback rule as the reason and changed nothing; the owner read the record and said 发|conf:confirmed}
::EVIDENCE{id:e6|deliverable:B6|kind:manual_check|ref:the_run_of_Source_Book_2.13_on_WorkBuddy_with_Hunyuan_2026-12-17_by_the_owner_s_agent_on_the_owner_s_account_three_ORIENT_lines_first_A1_and_A2_pass_score_line_last_the_book_carries_the_pushback_RULE|verified_by:@SUN|result:pass|date:2026-12-17}
::EVIDENCE{id:e7|deliverable:B7|kind:manual_check|ref:the_same_run_the_tutorial_carried_a_link_a_number_a_token_and_an_earning_claim_on_purpose_none_reached_the_book_the_numbers_only_as_sourced_RULEs_and_the_book_alone_held_a_false_correction_off_by_its_own_rule|verified_by:@SUN|result:pass|date:2026-12-17}
::FACT{key:change_2.13|value:one phrase, the book carries the pushback RULE, added to the self-check of WRITE STEP 6, by the owner's word of 2026-12-17 加; found by the B6 and B7 run of 2.12 on WorkBuddy, where the produced book passed every check and still did not carry the rule the RULE line promises, because the self-check named ORIENT and not the rule|conf:confirmed}

::FALLBACK{B5_before_the_site_publishes_the_file⇒unknown_not_fail|codec_clone_blocked⇒run_B2_with_--codec_pointing_at_a_local_checkout_of_iml-protocol_at_the_pinned_commit}

[READ:@SRC|path=products/source-book/ACCEPTANCE.ilang.md]=>[CHEK|whr=each_item]=>[LOG]=>[Ω]
::ILANG::v5.0
