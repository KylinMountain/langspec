<!--
Vendored copy for offline reference. Do not edit.
Title:   Uber Go Style Guide
Source:  https://raw.githubusercontent.com/uber-go/guide/master/style.md
License: Apache-2.0 (Uber Technologies)
Fetched: 2026-08-15
Chunk:   45/47 — Style › Naming Printf-style Functions
Index:   ./INDEX.md
-->

### Naming Printf-style Functions

When you declare a `Printf`-style function, make sure that `go vet` can detect
it and check the format string.

This means that you should use predefined `Printf`-style function
names if possible. `go vet` will check these by default. See [Printf family](https://pkg.go.dev/cmd/vet#hdr-Printf_family)
for more information.

If using the predefined names is not an option, end the name you choose with
f: `Wrapf`, not `Wrap`. `go vet` can be asked to check specific `Printf`-style
names but they must end with f.

```shell
go vet -printfuncs=wrapf,statusf
```

See also [go vet: Printf family check](https://kuzminva.wordpress.com/2017/11/07/go-vet-printf-family-check/).
