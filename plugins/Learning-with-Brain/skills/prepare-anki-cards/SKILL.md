---
name: prepare-anki-cards
description: Apply the shared vocabulary filter, exclude entries in the active project's dictionary.csv, verify counts with Python, and prepare a two-field English–Spanish Anki CSV. Consult bundled dictionaries before translating. Use for chat, film, song, and book extraction or for candidates supplied by the user.
---

# Objective

Select useful vocabulary that is new across the user's Anki decks and prepare it for study.

## Inputs

Clean source segments with locators and a candidate list. Find `dictionary.csv` at the root of the active user project, where the user keeps their vocabulary data. The project root and the plugin installation folder are separate paths. Use the active project root even if the source file is in a subfolder.

## Translation rule

Before proposing an English equivalent of Spanish source text or writing any Spanish translation, follow [the local lexical workflow](references/translation-workflow.md). This is required for lists as well as decks. Consult the bundled resources before Google Translate or an AI-only translation. Select by sense and context; use external or model fallbacks only when local evidence is insufficient and identify them in the summary. Keep unresolved translations out of the deck.

The bundled `dictionaries/` supports translation. The active project's `dictionary.csv` only excludes known vocabulary. Never substitute one for the other.

## Procedure

1. Before selecting or ranking vocabulary, identify the active project directory and check for its `dictionary.csv`. Read it in place. Keep the dictionary outside the plugin and out of plugin archives and publication. Use the file only as a read-only exclusion list across all decks. If it is missing, check duplicates within the batch and report that cross-deck deduplication could not be verified. If it exists but cannot be parsed or read, report the problem and withhold any claim that an export has been checked against it.
2. Propose candidates after reviewing the source scope. Preserve meaningful units such as `figure out`, `give up`, and `make a decision`. Look for attested forms of the whole expression, including separable forms. Use frequent word sequences as leads and check their meaning.
3. Group regular inflections by lemma, part of speech, and sense. For example, `works`, `worked`, and `working` in the sense of “trabajar” contribute to `work`. Apply the same approach to predictable plurals and comparisons. Group irregular forms such as `went` and `gone` under `go`, adding irregular forms to the back only when useful. Keep derivatives such as `decision` when they add an independent meaning or use. Check homographs in context and avoid mechanically stripping suffixes. For Spanish source material, count observed Spanish forms and consult the local lexical workflow before proposing an English front.
4. Create UTF-8 JSON as shown below. Give each candidate a sense-specific `id`, an English `front`, and the observed source `forms`. Use `english_variants` for verified English inflections or equivalent spellings of the same entry that could appear in the dictionary. Include relevant forms even when they are absent from the source. Keep related expressions and words with different meanings separate. Use `"case_sensitive": true` for case-sensitive source matches. Run `python3 /path/to/plugin/src/count_vocabulary.py /path/to/input.json --project-root /path/to/active-project`. The working directory is the default if `--project-root` is omitted.
5. Check `dictionary_status` and `excluded_by_dictionary` before ranking. The counter excludes matches against the English column after normalizing case, whitespace, Unicode, and curly apostrophes. It compares whole entries, so `work` can exclude its inflections while `work out` remains eligible unless already listed. Apply the same check to any candidate or final front added or changed afterward. Do not create a second card with the same front for a newly observed sense. Report the sense separately if it is useful.
6. Review the count excerpts for ambiguous uses and adjust or flag provisional counts. If reporting relative frequency, state the denominator and analyzed scope. Combine repetition, distribution, importance for comprehension, and usefulness for the user. Follow the source skill's priorities. Exclude noise, names, and known vocabulary the user identifies. Keep functional words where their use warrants study. Stop when further entries add little value. Set no fixed quota.
7. Consult and record local lexical evidence for each selected entry using the linked translation workflow; verify the intended sense against the source excerpt. If this changes a front, rerun its project exclusion check. Keep provenance, adaptations and unresolved items in the accompanying summary.
8. For a requested deck, write a UTF-8, comma-separated CSV with `csv.writer`. Add `#separator:Comma` and `#columns:Front,Back` on separate lines, followed by exactly two fields per row. Put the English word or expression in `Front` and its natural Spanish translation in `Back`. Sort by priority. Keep counts, source details, and selection reasons in the accompanying summary.
9. Verify the final CSV with `csv.reader` after skipping the two Anki headers. Check card count, nonempty fields, accents, quoting, and duplicate fronts. If no candidates remain, explain why instead of delivering an empty deck. The user selects the target deck and the option to ignore existing notes when importing.

## Dictionary format

Use a UTF-8 comma-separated file with a header. Supported English column names are `English`, `Front`, `Word`, `Palabra`, `Inglés`, and `Ingles`, regardless of case. Every nonempty entry in that column is excluded, regardless of any deck column or its value. The dictionary and the new cards CSV are separate files.

## Counter input example

```json
{
  "segments": [
    {"id": "scene-1:turn-4", "text": "I worked late. I'm still working."},
    {"id": "scene-2:turn-2", "text": "We work together."}
  ],
  "candidates": [
    {
      "id": "work:verb",
      "front": "work",
      "forms": ["worked", "working", "work"],
      "english_variants": ["works", "worked", "working"]
    }
  ]
}
```

The example produces three matches across two segments if the candidate is eligible. A dictionary entry such as `work` or `worked` excludes the candidate before ranking.

## Outputs

Provide the selection with evidence and, on request, an Anki CSV without tags, flags, images, or audio. Report the project exclusion check, analyzed sources or sections, and per-entry translation provenance required by the lexical workflow. Distinguish local support, contextual adaptations, external lookups and AI proposals. List unresolved entries separately. Combine counts only across nonoverlapping parts.
