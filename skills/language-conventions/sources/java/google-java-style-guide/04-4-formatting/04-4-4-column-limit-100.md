<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Java Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/javaguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   8/15 — 4 Formatting › 4.4 Column limit: 100
Index:   ./INDEX.md
-->

### 4.4 Column limit: 100

Java code has a column limit of 100 characters. A "character" means any Unicode code point. Except as noted below, any line that would exceed this limit must be line-wrapped, as explained in Section 4.5, [Line-wrapping](#s4.5-line-wrapping).

Each Unicode code point counts as one character, even if its display width is greater or less. For example, if using [fullwidth characters](https://en.wikipedia.org/wiki/Halfwidth_and_fullwidth_forms), you may choose to wrap the line earlier than where this rule strictly requires.

**Exceptions:**

1.  Lines where obeying the column limit is not possible (for example, a long URL in Javadoc, or a long JSNI method reference).
2.  `package` declarations and imports (see Sections 3.2 [Package declarations](#s3.2-package-statement) and 3.3 [Imports](#s3.3-import-statements)).
3.  Contents of [text blocks](#s4.8.9-text-blocks).
4.  Command lines in a comment that may be copied-and-pasted into a shell.
5.  Very long identifiers, on the rare occasions they are called for, are allowed to exceed the column limit. In that case, the valid wrapping for the surrounding code is as produced by [google-java-format](https://github.com/google/google-java-format).
