---
name: book-vocabulary
description: Extract English words, expressions, and technical terms from PDF books and Markdown notes. Use when the user wants vocabulary that recurs or helps them understand a reading or its concepts.
---

# Objective

Choose vocabulary that helps the user understand an argument, story, or subject.

## Inputs

A PDF or Markdown notes with optional chapter or section limits. Notes may be in English, Spanish, or both. The user may identify a topic to focus on.

## Procedure

1. Identify the scope and language. For a text PDF, use an available PDF reader or `pdftotext` and preserve page references. Sample reading order and check columns and line-end hyphenation. For scanned pages, use OCR if available, check uncertain terms against the page, and report unreadable or excluded sections.
2. Preserve headings and line references in Markdown. Remove markup, navigation, metadata, and accidental duplicates. Separate the main text from repeated page headers, page numbers, and indexes. Use a sentence or paragraph per segment and record its section. Include examples, footnotes, or code when they matter to the reading. Count technical commands in context, discount repeated boilerplate, and preserve identifier spelling.
3. Keep book and note counts distinct. If the notes are in Spanish, mark proposed English equivalents as translations and attribute only verified English occurrences to the original.
4. Apply the [shared workflow](../prepare-anki-cards/SKILL.md), including the active project's exclusion inventory and mandatory bundled lexical lookup before proposing or translating entries. Consider frequency and distribution by chapter or section. Prioritize recurring expressions, words that support the argument, and technical terms essential to a concept. Explain why any rare technical term merits inclusion.
5. Verify the translation against the source page or section. Use established Spanish terminology or a short Spanish gloss when the term is normally used in English. Check the bundled lexical evidence first; if specialist terminology is absent, follow the shared fallback and provenance rules.

## Outputs

Return a ranked selection with counts, distribution, source references, and reasons for priority. State how much of the material you analyzed. Include translation provenance and flag unresolved senses according to the shared workflow. Prepare an Anki CSV when requested.
