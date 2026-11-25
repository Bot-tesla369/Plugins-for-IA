---
name: film-vocabulary
description: Extract English vocabulary from film or television dialogue and song lyrics in transcripts, scripts, SRT, VTT, or TXT. Use when the user wants vocabulary that recurs or helps them understand scenes, songs, idioms, or figurative lyrics.
---

# Objective

Choose words and expressions that help the user follow dialogue in a film or episode, or understand and reuse vocabulary from an English song. Keep the existing `film-vocabulary` identifier for both uses.

## Inputs

An English transcript, script, subtitle file, or song lyrics. Record the title and version when supplied and preserve available timestamps, scene or section identifiers, and line numbers. For songs, distinguish the studio, live, cover or edited version when known; do not invent missing metadata.

## Procedure

1. Verify that the source contains the spoken or sung English text. If only a synopsis, translation, or audio/video without an accessible transcript is available, request the English dialogue or lyrics and report what you could review. Do not reconstruct missing lyrics from memory. For mixed-language songs, analyze the English portions and report that scope unless the user requests more.
2. Separate speech or sung text from cue numbers, scene headings, stage directions, sound effects, credits, and speaker labels. Keep speakers, timestamps and section labels as context. Include narration and songs within films when they contribute to comprehension. In lyrics, retain meaningful interjections, contractions and nonstandard grammar; exclude meaningless vocalizations from vocabulary candidates.
3. Join subtitle cues that continue one utterance. Remove overlapping cues and duplicated transcript copies of the same audio, while preserving repetitions actually spoken or sung. Use a segment per turn, sentence or lyric line; preserve scene boundaries or song sections such as verse, chorus and bridge. Record line numbers when no timestamps exist. A printed instruction such as `[chorus x2]` is a repetition marker: do not invent missing occurrences; report explicit-text counts and the unexpanded marker.
4. For songs, keep a raw count of explicitly transcribed occurrences and separately report distribution across sections and, for multiple songs, tracks. Repeated choruses are real repetitions, but a phrase sung ten times in one chorus is not ten independent contexts. Review this distinction when ranking; do not let chorus repetition alone dominate the selection. If section boundaries are unavailable, report line or time-block distribution and its limits.
5. Apply the [shared workflow](../prepare-anki-cards/SKILL.md), including the active project's exclusion inventory and mandatory bundled lexical lookup before translation. For films, prioritize recurring expressions, reusable colloquial phrases, and terms that explain an action, relationship or plot. For songs, prioritize reusable phrases, key thematic words, idioms, and expressions needed to understand the lyrics. Include a single occurrence when it has clear value. Keep complete phrasal verbs and idioms; distinguish attested lyric forms such as `gonna` from proposed standard study forms such as `going to` and check the final front against the inventory.
6. Translate the intended meaning in the scene or lyric using the shared local-first procedure. Check register, slang and the full phrase. For a conventional idiom, verify its idiomatic sense. For a metaphor or ambiguous poetic line, explain the supported interpretation briefly and distinguish it from the literal meaning when useful. Do not invent an author's intent or present an uncertain interpretation as a verified dictionary translation. Flag nonstandard usage so the user does not learn it as ordinary formal prose.

## Outputs

Return a ranked selection with frequency, distribution, source locators, translation provenance, and reasons for including rare entries. For songs, distinguish explicit repetition from section or track coverage and state the version and analyzed scope when known. Quote only brief excerpts needed for evidence, not full lyrics. List unresolved senses separately and prepare an Anki CSV when requested.
