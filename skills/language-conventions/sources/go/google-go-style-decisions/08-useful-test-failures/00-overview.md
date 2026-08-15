<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Style Decisions
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/decisions.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   26/39 — Useful test failures
Index:   ./INDEX.md
-->

## Useful test failures

<a id="TOC-UsefulTestFailures"></a>

It should be possible to diagnose a test's failure without reading the test's
source. Tests should fail with helpful messages detailing:

*   What caused the failure
*   What inputs resulted in an error
*   The actual result
*   What was expected

Specific conventions for achieving this goal are outlined below.

<a id="assert"></a>
