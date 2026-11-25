"""Count observed candidate forms in prepared source segments."""

import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

WORD = re.compile(r"[^\W_]+(?:['-][^\W_]+)*")
ENGLISH_HEADERS = {"english", "front", "word", "palabra", "inglés", "ingles"}


def normalize(text):
    """Normalize Unicode and curly apostrophes."""
    return unicodedata.normalize("NFC", text).replace("’", "'")


def dictionary_key(text):
    return " ".join(normalize(text).casefold().split())


def read_dictionary(project_root):
    """Read the project inventory without modifying or copying it."""
    path = project_root / "dictionary.csv"
    try:
        path.stat()
    except FileNotFoundError:
        if not path.is_symlink():
            return None
        raise

    plugin_root = Path(__file__).resolve().parent.parent
    if path.resolve().is_relative_to(plugin_root):
        raise ValueError("Keep dictionary.csv in the active project, outside the plugin folder.")

    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        header = next(rows, [])
        columns = [i for i, name in enumerate(header) if dictionary_key(name) in ENGLISH_HEADERS]
        if len(columns) != 1:
            raise ValueError(f"{path}: expected one English vocabulary column (e.g. Front or Word).")

        keys = set()
        column = columns[0]
        for row in rows:
            if not row or not any(cell.strip() for cell in row):
                continue
            if len(row) != len(header):
                raise ValueError(f"{path}:{rows.line_num}: column count differs from header.")
            key = dictionary_key(row[column])
            if key:
                keys.add(key)
    return keys


def candidate_keys(identifier, record):
    front = record.get("front")
    variants = record.get("english_variants", [])
    if not isinstance(front, str) or not front.strip():
        raise ValueError(f"'{identifier}' needs an English 'front' for dictionary checks.")
    if not isinstance(variants, list) or any(
        not isinstance(form, str) or not form.strip() for form in variants
    ):
        raise ValueError(f"'{identifier}': english_variants must be a list of text forms.")
    return {dictionary_key(form) for form in [front, *variants]}


def read_records(data, key):
    """Validate records and preserve their original order."""
    records = data.get(key)
    if not isinstance(records, list) or not records:
        raise ValueError(f"'{key}' must be a non-empty list.")

    by_id = {}
    for record in records:
        identifier = record.get("id") if isinstance(record, dict) else None
        if not isinstance(identifier, str) or not identifier.strip():
            raise ValueError(f"Each record in '{key}' needs a text ID.")
        if identifier in by_id:
            raise ValueError(f"Duplicate ID in '{key}': {identifier}")
        by_id[identifier] = record
    return by_id


def prepare_segments(records):
    segments = {}
    for identifier, record in records.items():
        text = record.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Segment '{identifier}' needs text.")
        segments[identifier] = normalize(text)
    return segments


def candidate_pattern(identifier, record):
    forms = record.get("forms")
    if (
        not isinstance(forms, list)
        or not forms
        or any(not isinstance(form, str) or not form.strip() for form in forms)
    ):
        raise ValueError(f"'{identifier}' needs a list of text forms.")

    case_sensitive = record.get("case_sensitive", False)
    if not isinstance(case_sensitive, bool):
        raise ValueError(f"'{identifier}': case_sensitive must be a boolean.")

    variants = {" ".join(normalize(form).split()) for form in forms}
    ordered = sorted(variants, key=lambda form: (-len(form), form))
    alternatives = [r"\s+".join(map(re.escape, form.split())) for form in ordered]
    # Match longer alternatives first to avoid double-counting a passage.
    pattern = r"(?<!\w)(?<!\w['-])(?:" + "|".join(alternatives) + r")(?!\w|['-]\w)"
    return re.compile(pattern, 0 if case_sensitive else re.IGNORECASE)


def count(data, dictionary=None):
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object with segments and candidates.")

    segments = prepare_segments(read_records(data, "segments"))
    candidates = read_records(data, "candidates")
    results = []
    excluded = []
    for identifier, record in candidates.items():
        pattern = candidate_pattern(identifier, record)
        if dictionary is not None and candidate_keys(identifier, record) & dictionary:
            excluded.append(identifier)
            continue
        matches = []
        by_segment = {}
        for locator, text in segments.items():
            for match in pattern.finditer(text):
                start, end = match.span()
                by_segment[locator] = by_segment.get(locator, 0) + 1
                matches.append({
                    "segment": locator,
                    "start": start,
                    "end": end,
                    "form": match.group(),
                    "excerpt": text[max(start - 45, 0):end + 45],
                })

        results.append({
            "id": identifier,
            "raw_frequency": len(matches),
            "by_segment": by_segment,
            "matches": matches,
        })

    return {
        "segments_analyzed": len(segments),
        "words_analyzed": sum(len(WORD.findall(text)) for text in segments.values()),
        "candidates": results,
        "dictionary_status": "checked" if dictionary is not None else "missing",
        "excluded_by_dictionary": excluded,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON file with segments and candidates")
    parser.add_argument(
        "--project-root",
        type=Path,
        default=Path.cwd(),
        help="Active project directory containing dictionary.csv (default: working directory)",
    )
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        if not args.project_root.is_dir():
            raise ValueError(f"Project directory does not exist: {args.project_root}")
        result = count(data, read_dictionary(args.project_root))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Error: {error}\n")
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
