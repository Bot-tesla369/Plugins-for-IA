# Learning with Brain

Learn English from your own chats, films, songs, and reading. The plugin selects useful words and expressions in context, consults bundled lexical resources, and prepares English–Spanish cards for Anki.

## 1. Objective

In chats, find ideas you express often and learn how to say them in English. In films, songs and books, prioritize vocabulary that helps you understand the material and that you can reuse. Ground translations in local lexical evidence and the original context.

## 2. Features

| Source | Input | Priority |
| --- | --- | --- |
| Chats | Your messages in Spanish, English, or both. | Recurring ideas and reusable expressions. |
| Films and series | Transcripts, scripts, SRT, VTT, or TXT subtitles. | Recurring dialogue and expressions needed to understand scenes. |
| Songs | English lyrics or transcripts, including timed subtitles. | Useful phrases, themes, idioms and figurative meanings; chorus repetition is distinguished from section coverage. |
| Books and notes | PDFs and Markdown. | Recurring vocabulary and terms essential to the reading. |

Inflections such as `worked` and `working` contribute to `work` when they share its sense. Complete expressions such as `figure out` can merit their own card. There is no fixed card quota.

Two resources have different roles:

- **Your project's `dictionary.csv`** excludes vocabulary already in your study inventory across decks. It stays outside the plugin and is read without modification.
- **The plugin's `dictionaries/`** supports translation: FreeDict English–Spanish and Spanish–English, Open English Wordnet 2025, and *In the Loop* for American idioms. These resources are consulted before Google Translate or AI-generated translations. Their coverage and accuracy vary; the assistant checks the intended sense in context and identifies adaptations and fallbacks.

## 3. Requirements

- Codex with access to the plugin and active study project, plus Python 3.9 or newer. Both helpers use the standard library and work offline.
- An available PDF reader or `pdftotext` for books and the idiom guide. Scanned pages may require OCR.
- Anki to import the resulting CSV. Online lookup is optional when local evidence is insufficient; no Google Translate integration is bundled.

## 4. Installation and use

Add the `Bot-tesla369/Plugins-for-IA` marketplace in Codex and install **Learning with Brain**; the [repository guide](https://github.com/Bot-tesla369/Plugins-for-IA#readme) (in Spanish) explains the steps. You can also ask Codex to follow a skill directly from the checkout. Updating this checkout does not automatically replace an installed cached copy; use your host's plugin update or reinstall mechanism to load this version.

1. Open your study project. Keep its UTF-8 `dictionary.csv` in the project root, with one English column named `English`, `Front`, `Word`, `Palabra`, `Inglés`, or `Ingles`. Every nonempty entry in that column is excluded across decks.
2. Supply your material and any scope limits. For example: “Extract useful vocabulary from these song lyrics, check my project inventory, consult the bundled dictionaries, and prepare an Anki CSV.”
3. Review the selection, counts, source locators and translation evidence. Unresolved senses stay outside the deck.
4. Import the CSV into Anki, map **Front** and **Back**, select your target deck, and choose how to ignore existing notes. See the [Anki import manual](https://docs.ankiweb.net/manual/importing/text-files).

## 5. Architecture

Source skills prepare segments and priorities. The [shared workflow](skills/prepare-anki-cards/SKILL.md) owns exclusion checks, counting, selection, lexical review and CSV validation. Its [translation reference](skills/prepare-anki-cards/references/translation-workflow.md) explains lookup commands, evidence and resource licenses.

```txt
[Chat / film / song / reading]
              ↓
[Source segments and contextual candidates]
              ↓
[Project inventory exclusion + frequency review]
              ↓
[Bundled lexical evidence + contextual translation]
              ├── Insufficient → [External or AI fallback, identified]
              └── Supported   → [Selection with provenance]
                                      ↓
                            [Verified optional Anki CSV]
```

For Spanish inputs, local Spanish → English lookup helps propose fronts before exclusion. `src/lookup_dictionary.py` reads exact FreeDict headwords from original TEI archives and WordNet entry blocks. It returns evidence, not automatic translations. `src/count_vocabulary.py` checks the project inventory and counts supplied source forms.

## 6. Limitations and resource provenance

Coverage depends on the supplied material and resource availability. Missing `dictionary.csv` prevents verification across decks. WordNet is English-only; FreeDict can be incomplete or dated, and the reverse dictionary is small. The idiom guide is selective. Poetic meaning can remain uncertain. External lookups require an available service; the plugin reports AI proposals explicitly.

Bundled FreeDict/WikDict English–Spanish is CC BY-SA 3.0; FreeDict/Ergane Spanish–English is GPL 2.0 or later. WordNet attribution belongs to Princeton WordNet and Open English Wordnet Team; retain both WordNet license files. *In the Loop* is a U.S. Department of State publication. Original files and notices remain in `dictionaries/`; `download-manifest.json` records URLs and checksums, including failed downloads. TXT files are local conversions. Preserve applicable attribution and license terms when redistributing data. No commercial Oxford or Cambridge dictionaries are included.

## 7. File index

```txt
Learning-with-Brain/
├── README.md
├── plugin.json
├── dictionaries/                 # Sources, TXT previews, PDF, licenses, manifest
├── skills/
│   ├── chat-vocabulary/SKILL.md
│   ├── film-vocabulary/SKILL.md   # Films, television and songs
│   ├── book-vocabulary/SKILL.md
│   └── prepare-anki-cards/
│       ├── SKILL.md
│       └── references/translation-workflow.md
├── src/
│   ├── count_vocabulary.py
│   └── lookup_dictionary.py
└── tests/
    └── test_lookup_dictionary.py
```
