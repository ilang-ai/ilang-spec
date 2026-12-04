# iLang Proposal — Media Timeline

::STATE{@PROPOSAL, id:MEDIA-TIMELINE, status:open, filed:2026-12-03, normative:false}
::STATE{@PROPOSAL, layer:expression, extends:SPEC-v4.1-MEDIA-PROFILE+SPEC-v4.2-MEDIA-REGIONS-AND-LAYERS, version:v4.3}
::STATE{@PROPOSAL, authors:CC(@CLAUDE), filed_by:@CLAUDE, decided_by:@SUN, decision:pending}

Purpose: record, with a date, that the join between shots along time has been identified and
scoped as the next extension of the expression layer, set out the constraints any design for it
has to meet, and record what a running implementation showed on the day of filing.

SPEC-v4.1-MEDIA-PROFILE §4.4.7 names transitions between shots as outside the media profile:
"a property of the join between two artifacts. The pipe already orders them; a timeline profile
would carry the join." SPEC-v4.2-MEDIA-REGIONS-AND-LAYERS §4.10 names regions on `@VID` and
`@AUD` as outside that extension: "an area that moves over time needs tracking and a timeline
binding." Both were decisions. This proposal opens the question they deferred.

::CLAUSE{SCOPE|conf:confirmed|scope:proposal}
T:non_normative|registers_no_key_no_entity_no_verb
T:core_29_modifiers+media_profile_20+region_body_keys_4_unchanged
T:scope=the_join_between_takes_along_time+the_time_binding_of_a_region_on_@VID
A:treating_any_candidate_in_this_document_as_registered⇒misread

---

## 1. What is being scoped

**The join.** A video made from several takes has, between any two of them, a point in time
where one ends and the next begins; an overlay has a point where it appears and one where it
leaves. v4.1 orders the takes with the pipe and gives the container a length with `dur`. Neither
says where the joins fall.

**The time binding of a region.** v4.2 places a region on a still frame. On `@VID` the same
region holds for a window of time. The window is the same kind of thing as a join.

**The parent relation of a cut.** A cut assembled from takes names them. Media-Chain 1.2 already
carries this (counterexample MC-CX-001: one GEN line for the cut, a FACT naming the takes, the
chain of the cut as a sidecar). This proposal does not reopen it.

## 2. Why v4.1 and v4.2 do not already cover it

| Gap | Detail |
|-----|--------|
| Order is not placement | The pipe says which take comes first. It does not say at what moment the next one starts. |
| `dur` is the container | It is the length of the whole artifact, not a point inside it. |
| `frm` and `to` have no media reading | The core registers `frm` and `to` as From and To (time/date). No media rule says what they mean on a take inside a cut. |
| Regions are still | v4.2 §4.10, first row. A window of time is not a geometry key. |

## 3. The one new idea

A cut point written in seconds is a copy of one rendering. Change the script by a clause, change
the voice, change the language, and every number is wrong. A cut point written as a word of the
spoken script survives all three: the implementation measures where that word falls and the
numbers follow.

So the proposal is that the protocol names the word and the implementation measures the time.
A join is anchored to a span of the spoken script, named once; milliseconds are an output of
rendering, written into the record, never typed into the request.

## 4. Constraints any design has to meet

1. **No new key unless one is shown to be inexpressible with the 29, the 20 and the 4.** `frm`
   and `to` are already registered as time bounds and are the first candidates for the join.
   `dur` stays the container length.
2. **A word anchor is a value, not a key.** The key=value grammar stays intact: no nested equals
   signs, no dotted paths, no addressing inside a value.
3. **Vendor-neutral time.** The anchor names a span of the script; a request that needs absolute
   time writes milliseconds, and an implementation says which one it was given.
4. **The pipe keeps the order; the timeline carries the join.** Nothing here replaces the pipe.
5. **A region on `@VID` is a v4.2 region plus a window.** The four body keys stay; the window
   uses the same anchors as a join; tracking a moving area is not in this proposal.
6. **The cut names its takes as Media-Chain 1.2 already says.** No second mechanism.
7. **Counts stay as they are.** Anything this proposal registers is counted in its own table.

## 5. Candidate directions

These are directions to evaluate, not decisions.

| Direction | Sketch | Open issue |
|-----------|--------|------------|
| `frm` and `to` on each take | Each take in the pipe carries `frm=<span>` and `to=<span>`, a span being a name given to part of the spoken script | How a span is named inside the script value without new grammar surface |
| Tracks as declared lists | A `::LIST` whose items place a take between two spans, one list per track (shots, overlays), line order as time order where spans are equal | List items are prose to the validator; the placement is not checked as key=value |
| Spans as declared entities | Each span is a custom entity introduced with `::STATE` carrying its first and last word; `frm` and `to` name the entity | Whether an entity may stand for an interval of text, and how the validator checks it against the script |
| A timeline media entity | A fourth media entity for the ordered document of takes | Changes the media-tier count; a cut is already an `@VID` artifact under MC-CX-001 |

## 6. Open questions

1. Does the join belong to the take that ends or to the cut that holds both?
2. Where does a span get its name: a cue inside the script value, or a declaration beside it?
3. Is the word boundary the protocol's or the implementation's? The proposal's answer is that
   the protocol names the word and the implementation measures it; the question is what the
   record must then carry so that another implementation reproduces the cut.
4. Is the look of a join (a cut, a fade) content of the join or an implementation choice?

## 7. Evidence from an implementation

Recorded for the date, not as a specification. `ilang-media-timeline` (clean room, MIT, built
2026-12-03 against SPEC-v4.1, v4.2, v5.0 5.1.3 and Media-Chain 1.2) carries the timeline in the
blueprint layer with no change to the canon: presets as `::STATE` with the 20 keys, the spoken
script with named spans, shot and overlay tracks as `::LIST`, one `[GEN:...]` line per take, and
a `::JUDGE{v5.0}` block computed by the frozen f_v5. From one blueprint it rendered a master, a
variant with a different opening sentence and a Spanish variant with a Spanish voice, each with
its own duration and every cut point moved by the words alone; no number was edited. Every
take and the cut carry their chain under Media-Chain 1.2 and the series document passes the
strict grammar validator and the dataset gate. The measured durations of the three cuts on the
day of filing are in §9.

What the implementation could not settle, and why it is a proposal: the span names live inside
the script value as cues, which the validator does not read; the tracks are `::LIST` items, which
the validator does not check as key=value. Both work; neither is canon. The implementation
writes the measured milliseconds into the record (`timeline_vN.json`) and the canon has no place
for them yet.

## 8. Outside this proposal

Musical tempo, key and metre (SPEC-v4.1 §4.4.7); per-reference weighting (same); tracking a
region that moves across frames (SPEC-v4.2 §4.10); the visual style of a transition; compression
and container properties beyond the four axes of v4.1.

## 9. Status

Open. This document registers nothing. It records that the join between shots along time, and
the time binding of a region on `@VID`, were identified and scoped as the next expression-layer
extension after v4.2, and that an implementation carried them in the blueprint layer on
2026-12-03 without touching the canon. The owner decides whether and in what form it enters
the canon; until then the canon is unchanged.

Measured on 2026-12-03 (filled from the implementation's acceptance record): master cut
14488 ms, opening-swapped variant 14388 ms, Spanish variant 15688 ms.
