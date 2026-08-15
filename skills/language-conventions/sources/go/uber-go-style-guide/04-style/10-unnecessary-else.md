<!--
Vendored copy for offline reference. Do not edit.
Title:   Uber Go Style Guide
Source:  https://raw.githubusercontent.com/uber-go/guide/master/style.md
License: Apache-2.0 (Uber Technologies)
Fetched: 2026-08-15
Chunk:   33/47 — Style › Unnecessary Else
Index:   ./INDEX.md
-->

### Unnecessary Else

If a variable is set in both branches of an if, it can be replaced with a
single if.

<table>
<thead><tr><th>Bad</th><th>Good</th></tr></thead>
<tbody>
<tr><td>

```go
var a int
if b {
  a = 100
} else {
  a = 10
}
```

</td><td>

```go
a := 10
if b {
  a = 100
}
```

</td></tr>
</tbody></table>
