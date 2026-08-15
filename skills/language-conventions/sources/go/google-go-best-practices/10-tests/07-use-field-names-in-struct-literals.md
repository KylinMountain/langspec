<!--
Vendored copy for offline reference. Do not edit.
Title:   Google Go Best Practices
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/go/best-practices.md
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   24/28 — Tests › Use field names in struct literals
Index:   ./INDEX.md
-->

### Use field names in struct literals

<a id="t-field-labels"></a>

In table-driven tests, prefer to specify field names when initializing test case
struct literals. This is helpful when the test cases cover a large amount of
vertical space (e.g. more than 20-30 lines), when there are adjacent fields with
the same type, and also when you wish to omit fields which have the zero value.
For example:

```go
// Good:
func TestStrJoin(t *testing.T) {
    tests := []struct {
        slice     []string
        separator string
        skipEmpty bool
        want      string
    }{
        {
            slice:     []string{"a", "b", ""},
            separator: ",",
            want:      "a,b,",
        },
        {
            slice:     []string{"a", "b", ""},
            separator: ",",
            skipEmpty: true,
            want:      "a,b",
        },
        // ...
    }
    // ...
}
```

<a id="t-common-setup-scope"></a>
