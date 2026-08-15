#!/usr/bin/env python3
"""Build the by-topic index over the vendored sources.

The files under sources/ are organised by document, because that is what
provenance requires. Retrieval, though, is by topic: "how does Go name things"
spans six documents. This script adds that second view without moving a byte —
it writes sources/<lang>/BY-TOPIC.md and injects a short "primary sources"
block into the matching section of references/<lang>.md.

    python3 tools/build-topic-index.py            # rebuild
    python3 tools/build-topic-index.py --audit    # print every chunk's topics

Run it after tools/vendor-sources.py. A topic that matches nothing in a
document it used to cover is an error, not a silent omission: upstream probably
renamed a section and the rule needs updating.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills/language-conventions"
SOURCES = ROOT / "sources"
REFERENCES = ROOT / "references"

# Documents per language, ordered by how much weight a conflict should give them.
# `standing` is the one-line answer to "whom do I believe when these disagree?".
DOCS = {
    "go": [
        ("go-doc-comments.md", "Go Doc Comments", "official · spec"),
        ("go-code-review-comments.md", "Code Review Comments", "official · wiki"),
        ("effective-go", "Effective Go", "official · baseline (2009)"),
        ("google-go-style-guide.md", "Google Style Guide", "Google · normative + canonical"),
        ("google-go-style-decisions", "Google Style Decisions", "Google · normative"),
        ("google-go-best-practices", "Google Best Practices", "Google · non-normative"),
        ("uber-go-style-guide", "Uber Style Guide", "third-party · corporate"),
    ],
}

# topic key -> (heading, blurb, pattern, drop-pattern)
# Patterns match the section title only (never its subsection list) — matching
# subsections pulled in whole chapters that merely mention the word.
TOPICS = {
    "go": [
        ("naming", "Naming",
         "Package, identifier, receiver and initialism naming.",
         r"\bnam(e|ed|es|ing)\b|initialism|mixed ?caps|getter",
         r"field names in struct literals"),
        ("errors", "Error handling & panic",
         "Returning, wrapping, logging errors; when panic is allowed.",
         r"\berror|\bpanic\b|recover|must function",
         None),
        ("api-design", "API & type design",
         "Interfaces, receivers, method sets, generics, argument lists.",
         r"interface|receiver|generic|method|pass values|type alias|argument list|"
         r"\bfunctions\b|\bcontexts?\b|\bpatterns\b|embedding|constructor|option|"
         r"copying|zero-value|\bdefer\b|command-line",
         r"\bnames\b|function (formatting|grouping)"),
        ("concurrency", "Concurrency",
         "Goroutines, channels, synchronisation, lifetimes.",
         r"concurren|goroutine|channel|mutex|atomic|parallel|synchronous",
         None),
        ("testing", "Testing",
         "Test structure, failure messages, helpers, assertion libraries.",
         r"\btest|assertion|\bexamples?\b",
         None),
        ("docs", "Documentation & comments",
         "Doc comment syntax and conventions.",
         r"comment|documentation|doc link|\bsyntax\b",
         None),
        ("layout", "Package layout & imports",
         "Package size and boundaries, import grouping and aliasing.",
         r"import|package (size|names)|util packages|common libraries",
         None),
        ("style", "Formatting & declaration style",
         "Line length, declarations, control flow shape, literals.",
         r"formatting|indentation|\blines?\b|declaration|nesting|unnecessary else|"
         r"literal|conditionals and loops|switch|semicolons|be consistent|"
         r"group similar|raw string|scope of variables|naked|gofmt|use %q|use any|"
         r"blank identifier|style principles|core guidelines|control structures|"
         r"exit in main|function (formatting|grouping)",
         r"command-line"),
        ("data", "Data structures",
         "Slices, maps, structs, strings, allocation.",
         r"slice|\bmaps?\b|array|\bstructs?\b|\bstrings?\b|allocation|append|printing|"
         r"enum|\bdata\b|global|initiali[sz]|\binit\b|\binit\(\)|handle time",
         r"raw string|field names|error strings"),
        ("performance", "Performance", "Performance-motivated guidance.",
         r"performance", None),
        ("tooling", "Linting & tooling", "Lint configuration the documents recommend.",
         r"linting|\blint\b", None),
    ],
}

# Documents whose every section belongs to one topic, regardless of its title.
WHOLE_DOC = {
    "go": {"go-doc-comments.md": "docs"},
}

# Sections that are front matter or one-off asides, deliberately left unclassified.
IGNORE = {
    "go": r"^(About|Introduction|Non-decisions|A web server|Crypto Rand)$",
}

# Which references/<lang>.md section gets which topics appended.
REF_SECTIONS = [
    ("Naming conventions", ["naming"]),
    ("Error-handling idioms", ["errors"]),
    ("API / type-design idioms", ["api-design", "concurrency"]),
    ("Project layout conventions", ["layout"]),
]
REF_TOP_N = 6

BEGIN = "<!-- primary-sources: {} -->"
END = "<!-- /primary-sources -->"


def chunks(lang: str):
    """Yield (doc_label, standing, doc_order, section, relpath, words) for a language."""
    for order, (path, label, standing) in enumerate(DOCS[lang]):
        p = SOURCES / lang / path
        if p.is_dir():
            idx = (p / "INDEX.md").read_text()
            row = re.compile(r"^\| \[`([^`]+)`\]\([^)]+\) \| ([^|]+?) \| [^|]* \| *(\d+) \|", re.M)
            for rel, section, w in row.findall(idx):
                if section.strip() != "(preamble)":
                    yield label, standing, order, section.strip(), f"{path}/{rel}", int(w)
        elif p.exists():
            body = p.read_text()
            for m in re.finditer(r"^## (.+)$", body, re.M):
                title = m.group(1).strip()
                anchor = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
                yield label, standing, order, title, f"{path}#{anchor}", 0
        else:
            sys.exit(f"ERROR: {p} missing — run tools/vendor-sources.py first")


def classify(lang: str):
    """topic key -> [entry], each entry sorted by document standing."""
    out = {key: [] for key, *_ in TOPICS[lang]}
    seen_docs = {key: set() for key, *_ in TOPICS[lang]}
    whole = WHOLE_DOC.get(lang, {})
    ignore = IGNORE.get(lang)
    for label, standing, order, section, rel, w in chunks(lang):
        doc = rel.split("/")[0].split("#")[0]
        if doc in whole:
            key = whole[doc]
            out[key].append((order, label, standing, section, rel, w))
            seen_docs[key].add(label)
            continue
        if ignore and re.search(ignore, section, re.I):
            continue
        for key, _, _, pat, drop in TOPICS[lang]:
            if re.search(pat, section, re.I) and not (drop and re.search(drop, section, re.I)):
                out[key].append((order, label, standing, section, rel, w))
                seen_docs[key].add(label)
    for key in out:
        out[key].sort(key=lambda e: (e[0], e[3]))
    return out, seen_docs


def write_by_topic(lang: str, table) -> None:
    lines = [
        "<!-- Generated by tools/build-topic-index.py. Do not edit by hand. -->\n",
        f"# {lang.title()} primary sources, by topic\n",
        "The files under this directory are organised by document (provenance). This",
        "index is the other view: **one topic, every document that speaks to it**,",
        "ordered by how much weight to give each when they disagree.\n",
        "Read the distilled rules in [`references/"
        f"{lang}.md`](../../references/{lang}.md) first; come here for the exact",
        "upstream wording, and read only the chunk you need.\n",
    ]
    for key, heading, blurb, *_ in TOPICS[lang]:
        entries = table[key]
        if not entries:
            continue
        lines += [f"\n## {heading}\n", f"{blurb}\n",
                  "| Source | Standing | Section | Chunk | Words |", "|---|---|---|---|---|"]
        for _, label, standing, section, rel, w in entries:
            lines.append(f"| {label} | {standing} | {section} | [`{rel}`]({rel}) | {w or '—'} |")
    (SOURCES / lang / "BY-TOPIC.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def inject_references(lang: str, table) -> None:
    """Append a compact 'primary sources' block to each mapped reference section."""
    path = REFERENCES / f"{lang}.md"
    text = path.read_text()
    for section, keys in REF_SECTIONS:
        # One chunk per document, taking topics in the order the section maps them:
        # the section's primary topic wins over a secondary one for the same document.
        picked, used = [], set()
        for k in keys:
            for e in sorted(table.get(k, []), key=lambda e: (e[0], -e[5])):
                if e[1] not in used:
                    picked.append(e)
                    used.add(e[1])
        picked.sort(key=lambda e: e[0])
        picked = picked[:REF_TOP_N]
        if not picked:
            continue
        key = keys[0]
        block = [BEGIN.format(key), "",
                 "**Primary sources for this section** "
                 f"(full list: [`sources/{lang}/BY-TOPIC.md`](../sources/{lang}/BY-TOPIC.md)):", ""]
        block += [f"- {label} — {sec} → [`{rel}`](../sources/{lang}/{rel})"
                  for _, label, _, sec, rel, _ in picked]
        block += ["", END]
        new = "\n".join(block)

        pat = re.compile(rf"(^## {re.escape(section)}\s*\n)(.*?)(?=^## |\Z)", re.M | re.S)
        m = pat.search(text)
        if not m:
            sys.exit(f"ERROR: section '{section}' not found in {path}")
        body = re.sub(rf"{re.escape(BEGIN.format(key))}.*?{re.escape(END)}\n*",
                      "", m.group(2), flags=re.S).rstrip()
        text = text[:m.start()] + m.group(1) + body + "\n\n" + new + "\n\n" + text[m.end():]
    path.write_text(text, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit", action="store_true",
                    help="print every chunk with the topics it matched, then exit")
    args = ap.parse_args()

    for lang in DOCS:
        table, seen = classify(lang)
        if args.audit:
            assigned = {}
            for key, entries in table.items():
                for e in entries:
                    assigned.setdefault((e[0], e[3], e[4]), []).append(key)
            ignore = IGNORE.get(lang)
            for label, standing, order, section, rel, w in chunks(lang):
                topics = assigned.get((order, section, rel), [])
                flag = "  " if topics else ("--" if ignore and re.search(ignore, section, re.I) else "??")
                print(f"{flag} {','.join(topics) or '-':<28} {section[:52]:<54} {rel}")
            continue

        empty = [k for k, v in table.items() if not v]
        if empty:
            sys.exit(f"ERROR: topics with no match in {lang}: {empty}")
        write_by_topic(lang, table)
        inject_references(lang, table)
        print(f"{lang}: {sum(len(v) for v in table.values())} entries "
              f"across {len(table)} topics -> sources/{lang}/BY-TOPIC.md")


if __name__ == "__main__":
    main()
