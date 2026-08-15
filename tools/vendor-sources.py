#!/usr/bin/env python3
"""Vendor upstream language-convention sources into skills/language-conventions/sources/.

Re-run to refresh the offline copies:  python3 tools/vendor-sources.py
Requires pandoc (HTML/reStructuredText -> GitHub-flavored Markdown).
After refreshing, update the "fetched on" date in sources/NOTICE.md.

Large documents are split into per-section chunks so an agent can read the one
section it needs instead of pulling 20k+ tokens (or hitting a truncated read).
Every document that gets split becomes a directory with an INDEX.md; small
documents stay as a single file.
"""
import datetime
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "skills/language-conventions/sources"
TODAY = datetime.date.today().isoformat()
UA = {"User-Agent": "langspec-vendor/1.0"}

# A document under this many words stays whole; a section over SUBSPLIT_WORDS
# with enough subsections gets split one level deeper.
WHOLE_DOC_WORDS = 6000
SUBSPLIT_WORDS = 2500


# --------------------------------------------------------------------------- io

def get(url: str, attempts: int = 3) -> str:
    """Fetch a URL, retrying transient network/TLS failures."""
    req = urllib.request.Request(url, headers=UA)
    for n in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8")
        except Exception as e:  # noqa: BLE001
            if n == attempts:
                raise
            print(f"    retry {n}/{attempts - 1} after {type(e).__name__}: {url}",
                  file=sys.stderr)
            time.sleep(2 * n)
    raise AssertionError("unreachable")


def convert(text: str, frm: str) -> str:
    p = subprocess.run(
        ["pandoc", "-f", frm, "-t", "gfm", "--wrap=none"],
        input=text, capture_output=True, text=True, check=True,
    )
    return p.stdout


def slugify(title: str) -> str:
    s = re.sub(r"`|\*|\[|\]", "", title).strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60] or "section"


def words(text: str) -> int:
    return len(text.split())


# ---------------------------------------------------------------- header blocks

def header(title: str, url: str, lic: str, extra: str = "") -> str:
    return (
        f"<!--\nVendored copy for offline reference. Do not edit.\n"
        f"Title:   {title}\nSource:  {url}\nLicense: {lic}\n"
        f"Fetched: {TODAY}\n{extra}-->\n\n"
    )


def chunk_header(title: str, url: str, lic: str, section: str, i: int, n: int) -> str:
    return header(title, url, lic,
                  f"Chunk:   {i}/{n} — {section}\nIndex:   ./INDEX.md\n")


# ------------------------------------------------------------------- splitting

def sections(md: str, level: int):
    """Split markdown on headings of `level`, returning (preamble, [(title, body)])."""
    parts = re.split(rf"^({'#' * level} .*)$", md, flags=re.M)
    return parts[0], [(parts[i].lstrip("# ").strip(), parts[i] + parts[i + 1])
                      for i in range(1, len(parts), 2)]


def plan_chunks(md: str):
    """Return [(relative_path, section_title, body, [subsection titles])]."""
    preamble, secs = sections(md, 2)
    out = []
    for n, (title, body) in enumerate(secs, 1):
        subs = [t for t, _ in sections(body, 3)[1]]
        stem = f"{n:02d}-{slugify(title)}"
        if words(body) > SUBSPLIT_WORDS and len(subs) >= 2:
            intro, subsecs = sections(body, 3)
            if words(intro) > 40:
                out.append((f"{stem}/00-overview.md", title, intro, []))
            for m, (sub, subbody) in enumerate(subsecs, 1):
                out.append((f"{stem}/{m:02d}-{slugify(sub)}.md", f"{title} › {sub}", subbody, []))
        else:
            out.append((f"{stem}.md", title, body, subs))
    if words(preamble) > 40:
        out.insert(0, ("00-preamble.md", "(preamble)", preamble, []))
    return out


def write_index(docdir: Path, title: str, url: str, lic: str, rows) -> None:
    lines = [
        header(f"{title} — chunk index", url, lic),
        f"# {title} — chunk index\n",
        "Split from the upstream document for offline reading. **Read only the chunk you",
        "need** — each file carries its own provenance header. Grep this directory to",
        "locate a rule, then read the single file that matched.\n",
        "| Chunk | Section | Covers | Words |",
        "|---|---|---|---|",
    ]
    for rel, section, body, subs in rows:
        covers = "; ".join(subs)[:180] + ("…" if len("; ".join(subs)) > 180 else "")
        lines.append(f"| [`{rel}`]({rel}) | {section} | {covers or '—'} | {words(body)} |")
    lines.append("")
    (docdir / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def emit(lang: str, slug: str, title: str, url: str, lic: str, md: str) -> str:
    """Write a document, splitting it if large. Returns the path to link to."""
    target_dir = ROOT / lang / slug
    single = ROOT / lang / f"{slug}.md"
    for stale in (target_dir, single):
        if stale.is_dir():
            shutil.rmtree(stale)
        elif stale.exists():
            stale.unlink()

    if words(md) <= WHOLE_DOC_WORDS:
        single.parent.mkdir(parents=True, exist_ok=True)
        single.write_text(header(title, url, lic) + md.strip() + "\n", encoding="utf-8")
        print(f"  {lang}/{slug}.md{'':<{max(0, 34 - len(slug))}} {words(md):>6}w  (whole)")
        return f"{lang}/{slug}.md"

    rows = plan_chunks(md)
    for i, (rel, section, body, _) in enumerate(rows, 1):
        p = target_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(chunk_header(title, url, lic, section, i, len(rows)) + body.strip() + "\n",
                     encoding="utf-8")
    write_index(target_dir, title, url, lic, rows)
    big = max(words(b) for _, _, b, _ in rows)
    print(f"  {lang}/{slug}/{'':<{max(0, 33 - len(slug))}} {words(md):>6}w  "
          f"-> {len(rows)} chunks, largest {big}w")
    return f"{lang}/{slug}/INDEX.md"


# ----------------------------------------------------------------------- books

def emit_book(lang: str, slug: str, title: str, base: str, summary_url: str,
              lic: str, home_url: str) -> str:
    """mdBook: keep the upstream file tree, so the book's own relative links resolve."""
    target = ROOT / lang / slug
    if target.exists():
        shutil.rmtree(target)
    summary = get(summary_url)

    total, count = 0, 0
    for m in re.finditer(r"\]\((?!https?:)([^)#]+\.md)\)", summary):
        rel = m.group(1).lstrip("./")
        body = get(base + rel)
        p = target / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(header(title, home_url + rel.replace(".md", ".html"), lic,
                            "Index:   see INDEX.md at the root of this directory\n")
                     + body.strip() + "\n", encoding="utf-8")
        total += words(body)
        count += 1

    # The upstream SUMMARY.md already links every chapter by the same relative
    # path we just wrote, so it works verbatim as the local index.
    def annotate(m):
        rel = m.group(1).lstrip("./")
        f = target / rel
        return f"{m.group(0)} — {words(f.read_text())}w" if f.exists() else m.group(0)

    body = re.sub(r"\[[^\]]+\]\((?!https?:)([^)#]+\.md)\)", annotate, summary)
    body = re.sub(r"^#\s+Summary\s*$", "", body, flags=re.M)
    (target / "INDEX.md").write_text(
        header(f"{title} — chapter index", home_url, lic)
        + f"# {title} — chapter index\n\n"
        + "One file per upstream chapter, in the original tree (so the chapters'\n"
        + "own relative links resolve locally). **Read only the chapter you need.**\n\n"
        + body.strip() + "\n", encoding="utf-8")
    print(f"  {lang}/{slug}/{'':<{max(0, 33 - len(slug))}} {total:>6}w  -> {count} chapters")
    return f"{lang}/{slug}/INDEX.md"


# ------------------------------------------------------------------- documents

GH = "https://raw.githubusercontent.com"
CC3 = "CC-BY-3.0 (google/styleguide)"
RUST2 = "MIT OR Apache-2.0 (The Rust Project Developers)"
GO_LIC = "BSD-3-Clause + CC-BY-3.0 (The Go Authors)"
PEP_LIC = "Public domain / CC0-1.0 (see the PEP's Copyright section)"
MS_LIC = "CC-BY-4.0 (Microsoft, TypeScript-Website)"

PAGES = [
    ("go", "effective-go", "Effective Go",
     f"{GH}/golang/website/master/_content/doc/effective_go.html", GO_LIC, "html"),
    ("go", "go-doc-comments", "Go Doc Comments",
     f"{GH}/golang/website/master/_content/doc/comment.md", GO_LIC, None),
    ("go", "go-code-review-comments", "Go Code Review Comments (wiki)",
     f"{GH}/golang/wiki/master/CodeReviewComments.md", GO_LIC, None),
    ("go", "google-go-style-guide", "Google Go Style Guide",
     f"{GH}/google/styleguide/gh-pages/go/guide.md", CC3, None),
    ("go", "google-go-style-decisions", "Google Go Style Decisions",
     f"{GH}/google/styleguide/gh-pages/go/decisions.md", CC3, None),
    ("go", "google-go-best-practices", "Google Go Best Practices",
     f"{GH}/google/styleguide/gh-pages/go/best-practices.md", CC3, None),
    ("go", "uber-go-style-guide", "Uber Go Style Guide",
     f"{GH}/uber-go/guide/master/style.md", "Apache-2.0 (Uber Technologies)", None),
    ("python", "pep-0008", "PEP 8 — Style Guide for Python Code",
     f"{GH}/python/peps/main/peps/pep-0008.rst", PEP_LIC, "rst"),
    ("python", "pep-0020", "PEP 20 — The Zen of Python",
     f"{GH}/python/peps/main/peps/pep-0020.rst", PEP_LIC, "rst"),
    ("python", "pep-0257", "PEP 257 — Docstring Conventions",
     f"{GH}/python/peps/main/peps/pep-0257.rst", PEP_LIC, "rst"),
    ("python", "pep-0484", "PEP 484 — Type Hints",
     f"{GH}/python/peps/main/peps/pep-0484.rst", PEP_LIC, "rst"),
    ("python", "pep-0604", "PEP 604 — Allow writing union types as X | Y",
     f"{GH}/python/peps/main/peps/pep-0604.rst", PEP_LIC, "rst"),
    ("python", "google-python-style-guide", "Google Python Style Guide",
     f"{GH}/google/styleguide/gh-pages/pyguide.md", CC3, None),
    ("rust", "cargo-project-layout", "Cargo Package Layout",
     "https://doc.rust-lang.org/cargo/guide/project-layout.html", RUST2, "html"),
    ("typescript", "google-typescript-style-guide", "Google TypeScript Style Guide",
     f"{GH}/google/styleguide/gh-pages/tsguide.html", CC3, "html"),
    ("typescript", "handbook-narrowing", "TypeScript Handbook — Narrowing",
     f"{GH}/microsoft/TypeScript-Website/v2/packages/documentation/copy/en/handbook-v2/Narrowing.md",
     MS_LIC, None),
    ("typescript", "declaration-files-dos-and-donts", "TypeScript — Do's and Don'ts",
     f"{GH}/microsoft/TypeScript-Website/v2/packages/documentation/copy/en/declaration-files/Do's%20and%20Don'ts.md",
     MS_LIC, None),
    ("java", "google-java-style-guide", "Google Java Style Guide",
     f"{GH}/google/styleguide/gh-pages/javaguide.html", CC3, "html"),
]

BOOKS = [
    ("rust", "rust-api-guidelines", "Rust API Guidelines",
     f"{GH}/rust-lang/api-guidelines/master/src/",
     f"{GH}/rust-lang/api-guidelines/master/src/SUMMARY.md",
     RUST2, "https://rust-lang.github.io/api-guidelines/"),
    ("rust", "rust-style-guide", "Rust Style Guide",
     f"{GH}/rust-lang/rust/master/src/doc/style-guide/src/",
     f"{GH}/rust-lang/rust/master/src/doc/style-guide/src/SUMMARY.md",
     RUST2, "https://doc.rust-lang.org/stable/style-guide/"),
    ("rust", "rust-design-patterns", "Rust Design Patterns",
     f"{GH}/rust-unofficial/patterns/main/src/",
     f"{GH}/rust-unofficial/patterns/main/src/SUMMARY.md",
     "MPL-2.0 (rust-unofficial contributors)",
     "https://rust-unofficial.github.io/patterns/"),
]

LICENSES = [
    ("CC-BY-3.0.txt", f"{GH}/google/styleguide/gh-pages/LICENSE"),
    ("Apache-2.0.txt", f"{GH}/uber-go/guide/master/LICENSE"),
    ("MPL-2.0.txt", f"{GH}/rust-unofficial/patterns/main/LICENSE"),
    ("MIT-rust.txt", f"{GH}/rust-lang/api-guidelines/master/LICENSE-MIT"),
    ("BSD-3-Clause-go.txt", f"{GH}/golang/website/master/LICENSE"),
    ("CC-BY-4.0.txt", f"{GH}/microsoft/TypeScript-Website/v2/LICENSE"),
]


def verify() -> None:
    """Every chapter an INDEX links must exist on disk; a partial mirror is a bug."""
    missing = []
    for idx in sorted(ROOT.rglob("INDEX.md")):
        for m in re.finditer(r"\]\((?!https?:)([^)#]+\.md)\)", idx.read_text()):
            target = idx.parent / m.group(1)
            if not target.exists():
                missing.append(f"{idx.relative_to(ROOT)} -> {m.group(1)}")
    if missing:
        print("\nERROR: index entries with no file on disk:", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    entries = []
    for lang, slug, title, url, lic, frm in PAGES:
        md = get(url)
        if frm:
            md = convert(md, frm)
        entries.append((lang, title, emit(lang, slug, title, url, lic, md)))
    for lang, slug, title, base, summary, lic, home in BOOKS:
        entries.append((lang, title, emit_book(lang, slug, title, base, summary, lic, home)))

    verify()

    for name, url in LICENSES:
        p = ROOT / "LICENSES" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(get(url), encoding="utf-8")

    lines = [
        "<!-- Generated by tools/vendor-sources.py. Do not edit by hand. -->\n",
        "# Vendored sources — index\n",
        "Primary documents mirrored for offline use. Large ones are split into a",
        "directory of per-section chunks with their own `INDEX.md`; small ones are a",
        "single file. **Grep first, then read the one file that matched** — never read",
        "a whole document to answer one question.\n",
        "Licenses and provenance: [NOTICE.md](NOTICE.md).\n",
    ]
    for lang in ["go", "python", "rust", "typescript", "java"]:
        lines.append(f"\n## {lang}\n")
        for l, title, rel in entries:
            if l == lang:
                lines.append(f"- [{title}]({rel})")
    (ROOT / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWrote {ROOT}/INDEX.md with {len(entries)} documents")


if __name__ == "__main__":
    main()
