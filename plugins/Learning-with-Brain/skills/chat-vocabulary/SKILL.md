---
name: chat-vocabulary
description: Extract vocabulary from the user's own messages in Spanish, English, or bilingual chats. Use when the user wants to learn how to express recurring ideas in English.
---

# Objective

Turn recurring ideas in the user's messages into English words and expressions they can reuse.

## Inputs

An accessible chat, export, or pasted transcript with identifiable authorship. The user may specify which chats or topics to analyze.

## Procedure

1. Identify the user's messages by role or label. Use the visible branch unless the user specifies another. Remove duplicate copies of messages, quoted material from other authors, pasted blocks, and code. If authorship is unclear, ask which messages are theirs or work from the messages you can verify and report the scope.
2. Keep a locator for each message. Use other speakers' messages only to interpret references or meaning. Count words and expressions from the user's own messages before translating them.
3. Group Spanish inflections or paraphrases when they express the same intent. For example, “revisar los datos” and “revisé los datos” can support the same entry. Apply the shared lemma rules to English. In mixed chats, record the observed forms by language and merge mentions that support the same English expression. Count one bilingual mention of the same idea once. Mark English equivalents of Spanish source text as proposed translations.
4. Apply the [shared workflow](../prepare-anki-cards/SKILL.md), including the active project's exclusion inventory and mandatory bundled lexical lookup before proposing or translating each English entry. Prioritize recurring expressions the user can reuse to make requests, explain ideas, or make decisions. If an English attempt sounds unnatural, keep the source use as evidence and suggest an idiomatic equivalent. Frequency indicates usage. Knowledge of an expression requires separate evidence.

## Outputs

Return English entries and their Spanish equivalents, mention and message counts, locators, and reasons for prioritizing them. Distinguish observed English from proposed translations. Use brief excerpts and omit unrelated personal details. Include translation provenance and flag unresolved senses according to the shared workflow. Prepare an Anki CSV when requested.
