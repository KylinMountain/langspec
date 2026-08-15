<!--
Vendored copy for offline reference. Do not edit.
Title:   Uber Go Style Guide
Source:  https://raw.githubusercontent.com/uber-go/guide/master/style.md
License: Apache-2.0 (Uber Technologies)
Fetched: 2026-08-15
Chunk:   41/47 — Style › Use Raw String Literals to Avoid Escaping
Index:   ./INDEX.md
-->

### Use Raw String Literals to Avoid Escaping

Go supports [raw string literals](https://go.dev/ref/spec#raw_string_lit),
which can span multiple lines and include quotes. Use these to avoid
hand-escaped strings which are much harder to read.

<table>
<thead><tr><th>Bad</th><th>Good</th></tr></thead>
<tbody>
<tr><td>

```go
wantError := "unknown name:\"test\""
```

</td><td>

```go
wantError := `unknown error:"test"`
```

</td></tr>
</tbody></table>
