"""Look up exact headwords in bundled FreeDict and WordNet resources, offline."""

import argparse
import json
import re
import sys
import tarfile
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

RESOURCES = {
    "eng-spa": ("freedict-eng-spa-2025.11.23.src.tar.xz", "eng-spa/eng-spa.tei"),
    "spa-eng": ("freedict-spa-eng-0.3.1.src.tar.xz", "spa-eng/spa-eng.tei"),
    "wordnet": ("wordnet-significados-sinonimos-antonimos.txt", None),
}
NS = {"t": "http://www.tei-c.org/ns/1.0"}
WORDNET_HEADER = re.compile(r"^(.+) \[([nvars])\]$")


def key(text):
    return " ".join(unicodedata.normalize("NFC", text).replace("’", "'").casefold().split())


def text_of(element):
    return " ".join("".join(element.itertext()).split())


def texts(element, path):
    return list(dict.fromkeys(text_of(item) for item in element.findall(path, NS) if text_of(item)))


def freedict_matches(path, member, wanted):
    """Read original TEI without extracting files or flattening sense boundaries."""
    results = {term: [] for term in wanted}
    with tarfile.open(path, "r:xz") as archive:
        with archive.extractfile(member) as source:
            body = None
            for event, entry in ET.iterparse(source, events=("start", "end")):
                if event == "start":
                    if entry.tag == "{" + NS["t"] + "}body":
                        body = entry
                    continue
                if entry.tag != "{" + NS["t"] + "}entry":
                    continue
                headwords = texts(entry, "./t:form/t:orth")
                matches = {key(word) for word in headwords} & wanted
                if matches:
                    # Keep the original sense tree, including its translations,
                    # definitions and usage labels, for contextual review.
                    record = {
                        "headwords": headwords,
                        "part_of_speech": texts(entry, "./t:gramGrp/t:pos"),
                        "senses_xml": [ET.tostring(s, encoding="unicode") for s in entry.findall("./t:sense", NS)],
                    }
                    for match in matches:
                        results[match].append(record)
                entry.clear()
                if body is not None:
                    body.remove(entry)
    return results


def wordnet_matches(path, wanted):
    """Return complete matching blocks, never a mention inside a definition."""
    results = {term: [] for term in wanted}
    current = None
    record = None
    with path.open(encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            header = WORDNET_HEADER.fullmatch(line.rstrip("\n\r"))
            if header:
                current = key(header[1])
                record = None
                if current in wanted:
                    record = {
                        "headword": header[1],
                        "part_of_speech": header[2],
                        "line": line_number,
                        "entry": [],
                    }
                    results[current].append(record)
            elif record is not None and line.strip():
                record["entry"].append(line.rstrip("\n\r"))
    return results


def lookup(terms, resources, dictionary_dir):
    if not isinstance(terms, list) or not terms or any(
        not isinstance(term, str) or not term.strip() for term in terms
    ):
        raise ValueError("Expected a non-empty list of non-empty text terms.")
    wanted = {key(term) for term in terms}
    sources = {}
    for resource in resources:
        filename, member = RESOURCES[resource]
        path = dictionary_dir / filename
        try:
            matches = (freedict_matches(path, member, wanted) if member
                       else wordnet_matches(path, wanted))
            sources[resource] = {"status": "checked", "file": filename, "matches": matches}
        except (OSError, ValueError, KeyError, tarfile.TarError, ET.ParseError) as error:
            sources[resource] = {"status": "unavailable", "file": filename, "error": str(error)}
    results = []
    for term in terms:
        evidence = {}
        for resource, source in sources.items():
            records = source.get("matches", {}).get(key(term), [])
            evidence[resource] = {
                "status": ("unavailable" if source["status"] != "checked"
                           else "found" if records else "not_found"),
                "records": records,
            }
        results.append({"term": term, "evidence": evidence})
    return {
        "sources": {name: {k: v for k, v in source.items() if k != "matches"}
                    for name, source in sources.items()},
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="Exact headwords; quote multiword expressions")
    parser.add_argument("--input", type=Path, help="UTF-8 JSON array of terms for batch lookup")
    parser.add_argument("--resource", choices=["all", *RESOURCES], default="all")
    parser.add_argument("--dictionary-dir", type=Path,
                        default=Path(__file__).resolve().parent.parent / "dictionaries")
    args = parser.parse_args()
    if args.input and args.terms:
        parser.error("Use terms or --input, not both.")
    try:
        terms = json.loads(args.input.read_text(encoding="utf-8-sig")) if args.input else args.terms
        resources = list(RESOURCES) if args.resource == "all" else [args.resource]
        result = lookup(terms, resources, args.dictionary_dir)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    # Keep partial evidence available, but make resource failures visible to callers.
    if any(source["status"] == "unavailable" for source in result["sources"].values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
