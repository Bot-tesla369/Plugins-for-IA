# Local lexical evidence and contextual translation

Read this reference whenever selecting an English equivalent or translating a selected entry, even if the user requests only a list rather than an Anki deck. Resolve the plugin root as `../../..` from this reference directory (or `../..` from the skill directory). Never resolve bundled resources against the user's study project.

## Two different dictionaries

- `<active-project>/dictionary.csv` is the user's read-only exclusion inventory. It says which English fronts to omit; it is not a translation authority.
- `<plugin-root>/dictionaries/` contains shared lexical evidence. Consult it before proposing translations from the model's knowledge or using Google Translate. Do not add its headwords to the exclusion inventory.

## Resources and order

| Resource | Use | Limits |
| --- | --- | --- |
| `freedict-eng-spa-2025.11.23.src.tar.xz` | English → Spanish candidates, definitions and sense structure from FreeDict + WikDict. | Automatic bilingual compilation; inspect the sense and register. A hit does not guarantee suitability. |
| `freedict-spa-eng-0.3.1.src.tar.xz` | Spanish → English candidates for chats or Spanish notes. | Small inventory; verify the proposed English usage and then check English → Spanish. |
| `wordnet-significados-sinonimos-antonimos.txt` | English definitions, sense-specific synonyms, antonyms and examples from Open English Wordnet 2025. | English-only lexical evidence, not a Spanish translation source. Not all entries have every field. |
| `in-the-loop-idioms.pdf` | American idioms, definitions, examples and register. | Limited selection. Search the whole expression and read its entry; a mention alone is not evidence. |

The `freedict-*-consulta.txt` files are convenient previews. Their flattened formatting can obscure headwords, translations and sense boundaries; use the structured TEI in the source archive when interpreting an entry. The helper below reads it without unpacking files. Original StarDict packages and WordNet XML are retained as alternate formats, not additional independent authorities.

## Required procedure

1. Preserve the source excerpt and locator. Identify part of speech, intended sense, register, domain and whether the unit is an idiom or metaphor. For English sources, filter and rank first; look up the eligible selection before writing Spanish backs. For Spanish sources, consult Spanish → English when choosing proposed English fronts, then run the exclusion check on those fronts.
2. Query whole headwords or expressions in a batch. From the plugin root, for example:

   ```bash
   python3 src/lookup_dictionary.py --resource eng-spa 'bank' 'give up'
   python3 src/lookup_dictionary.py --resource wordnet 'bank' 'give up'
   python3 src/lookup_dictionary.py --resource spa-eng 'revisar'
   python3 src/lookup_dictionary.py --resource eng-spa --input /path/to/selected-terms.json
   ```

   `--input` accepts a UTF-8 JSON array such as `["bank", "give up"]`. Paths in examples are placeholders; use the actual installed plugin and project paths. The helper uses only Python's standard library and returns JSON with source filenames and per-term `found`, `not_found`, or `unavailable` evidence. FreeDict records retain the original nested `senses_xml` and part of speech. WordNet records include line locators and full entry blocks. It performs exact headword matching after Unicode, apostrophe, case and whitespace normalization; it does not infer lemmas, translate, choose senses, search the idiom PDF, or inspect `dictionary.csv`. Provide verified lemmas or variants explicitly. Do not truncate records before checking the relevant sense. Exit 2 means invalid input; exit 1 means at least one resource was unavailable, with any partial evidence retained in JSON. Report that limitation and use available resources.
3. Check the English → Spanish entry for each English front. Use WordNet to distinguish ambiguous senses, check definitions or verify an English proposal from Spanish. For idioms, also search `in-the-loop-idioms.pdf` using an available PDF reader or `pdftotext -layout ... /path/to/temp.txt`; locate the phrase with `rg -n -F -- 'phrase' /path/to/temp.txt` and read its surrounding entry. Mark the PDF as unconsulted if no reader or text extraction is available. Never load all large dictionaries into the conversation.
4. If the exact form is absent, try a verified lemma, spelling variant, or full nonseparated expression. Record the variant actually found. Do not treat a component word's hit as proof of the whole phrase's meaning, or a failed lookup as proof the expression does not exist. Resolve grammatical or semantic conflicts using the original context. Local data can be incomplete, dated or wrong.
5. Choose a concise, natural Spanish equivalent that fits that context. Avoid dumping all dictionary senses into one back. Keep slang, technical meaning and figurative usage when needed. When adapting a dictionary equivalent, identify it as a contextual adaptation; do not attribute the exact wording to the resource. For songs, distinguish a conventional idiom from an uncertain poetic interpretation.
6. Only if local evidence is missing, insufficient or inconsistent with the context, consult an available reputable dictionary or terminology source. Google Translate is an optional fallback if available, not a required dependency or a dictionary authority. An AI-generated translation is also a fallback after the local check. Identify the service actually used; never claim a Google or website lookup without access and an observed result. Neither a service output nor model confidence resolves a doubtful sense on its own.
7. Keep an evidence summary outside the two-field Anki CSV. For each selected entry, record source locator, chosen translation, lexical resource and headword or line/page locator, evidence type (`local-supported`, `context-adapted`, `external-supported`, `ai-proposed`, or `unresolved`), and any limitation. These describe provenance, not numerical confidence. A WordNet definition alone cannot establish an exact Spanish equivalent: label the resulting Spanish wording as adapted or proposed. Include an external URL when actually consulted. If the sense remains uncertain, mark it unresolved and keep it out of the deck; report it for review. Never silently upgrade a proposed translation to verified.
8. Before delivery, compare every front and back with its source context and evidence, check every final front against the project inventory when readable (otherwise report that exclusion could not be verified), and report any external or AI fallback. Do not copy full dictionary entries into cards or the final report; keep the supporting excerpts brief.

## Provenance and redistribution

Downloaded resources and recorded checksums are listed in `../../../dictionaries/download-manifest.json` relative to this file. Entries containing `error` describe failed downloads, not available resources. Do not claim Webster, Roget, Oxford or Cambridge are bundled.

- FreeDict English → Spanish 2025.11.23: FreeDict/WikDict, derived from Wiktionary via DBnary; CC BY-SA 3.0 as stated in the TEI header. Preserve `freedict-eng-spa-COPYING.txt` and the original archive.
- FreeDict Spanish → English 0.3.1: FreeDict/Ergane, various authors; GPL 2.0 or later as stated in its TEI header. Preserve `freedict-spa-eng-COPYING.txt` and the original archive. The bundled FreeDict README files are empty in the original source archives too.
- Open English Wordnet 2025: Princeton WordNet and Open English Wordnet Team. Preserve `wordnet-LICENSE.md` (including CC BY 4.0 terms) and `wordnet-WNDB_License.txt`.
- In the Loop: U.S. Department of State, [resource page](https://americanenglish.state.gov/resources/loop); the original PDF and its notices remain intact. Its download URL is in the manifest.

The TXT copies are local format conversions, not official text editions. Preserve source attribution, notices and applicable license conditions when redistributing these data.
