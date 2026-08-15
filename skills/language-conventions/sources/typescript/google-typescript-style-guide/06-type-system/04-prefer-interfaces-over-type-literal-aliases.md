<!--
Vendored copy for offline reference. Do not edit.
Title:   Google TypeScript Style Guide
Source:  https://raw.githubusercontent.com/google/styleguide/gh-pages/tsguide.html
License: CC-BY-3.0 (google/styleguide)
Fetched: 2026-08-15
Chunk:   21/32 — Type system › Prefer interfaces over type literal aliases
Index:   ./INDEX.md
-->

### Prefer interfaces over type literal aliases

TypeScript supports [type aliases](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-aliases) for naming a type expression. This can be used to name primitives, unions, tuples, and any other types.

However, when declaring types for objects, use interfaces instead of a type alias for the object literal expression.

``` ts
interface User {
  firstName: string;
  lastName: string;
}
```

``` ts
type User = {
  firstName: string,
  lastName: string,
}
```

<div class="section zippy">

Why?

These forms are nearly equivalent, so under the principle of just choosing one out of two forms to prevent variation, we should choose one. Additionally, there are also [interesting technical reasons to prefer interface](https://ncjamieson.com/prefer-interfaces/). That page quotes the TypeScript team lead: “Honestly, my take is that it should really just be interfaces for anything that they can model. There is no benefit to type aliases when there are so many issues around display/perf.”

</div>
