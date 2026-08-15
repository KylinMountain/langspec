# TypeScript Language Conventions and Idioms

> This file is the TypeScript reference for the language-conventions skill. Read it through before writing or reviewing TypeScript code; the rules are distilled from the verified authoritative documents listed below.

## Authoritative documents

- **Google TypeScript Style Guide** — https://google.github.io/styleguide/tsguide.html — Google's official public edition (an abridged version of the internal guide, updated by volunteers as needed). Most rules in this file on naming, classes, functions, the type system, and banned features come from here. Offline copy: [`typescript/google-typescript-style-guide/INDEX.md`](../sources/typescript/google-typescript-style-guide/INDEX.md).
- **TypeScript Handbook** — https://www.typescriptlang.org/docs/handbook/intro.html — the official handbook entry point; for type narrowing see https://www.typescriptlang.org/docs/handbook/2/narrowing.html . Offline copy of the Narrowing chapter: [`typescript/handbook-narrowing.md`](../sources/typescript/handbook-narrowing.md).
- **Do's and Don'ts (Declaration Files)** — https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html — the official API type-design guidelines, equally applicable to ordinary source code. Offline copy: [`typescript/declaration-files-dos-and-donts.md`](../sources/typescript/declaration-files-dos-and-donts.md).
- **typescript-eslint Rules** — https://typescript-eslint.io/rules/ — the official rule index (100+ rules), annotated with ✅ recommended / 🔒 strict / 🎨 stylistic / 💭 requires type information.
- **typescript-eslint Getting Started / Typed Linting** — https://typescript-eslint.io/getting-started/ and https://typescript-eslint.io/getting-started/typed-linting — the official way to configure flat config and type-aware linting.
- **tsconfig reference** — https://www.typescriptlang.org/tsconfig
- **Prettier configuration docs** — https://prettier.io/docs/configuration — the official formatter.
- **Biome getting-started docs** — https://biomejs.dev/guides/getting-started/ — an all-in-one formatter+linter tool, official site.

## Naming conventions

- Case by role: `class / interface / type / enum / decorator / type parameters / TSX components` use `UpperCamelCase`; `variables / parameters / functions / methods / properties / module aliases` use `lowerCamelCase`; only **module-level** immutable constants (including enum values and `static readonly`) use `CONSTANT_CASE`.

```ts
const MAX_RETRY_COUNT = 3;                 // ✓ module-level constant
class UserService { private static readonly TIMEOUT_MS = 500; }  // ✓
function fetchData(userId: string) { const resultCount = 0; }    // ✓ function-local variable in lowerCamelCase
const maxRetryCount = 3;                   // ✗ module-level constant should be CONSTANT_CASE
const MAXRETRYCOUNT = 3;                   // ✗ missing word boundaries
```

- Interface names take **no `I` prefix** (unless the surrounding codebase has that convention); the name should express the interface's reason for existing.

```ts
interface TodoItemStorage { ... }   // ✓ expresses its purpose
class TodoItem implements TodoItemStorage { ... }
interface ITodoItem { ... }         // ✗ Hungarian-style prefix
```

- Treat abbreviations as words: `loadHttpUrl` ✓, `loadHTTPURL` ✗; `customerId` ✓, `customerID` ✗.
- Do not decorate names with type information: no `opt_` prefix, no Hungarian notation, **no leading/trailing underscores** (not even a lone `_`; leave unused parameters empty via destructuring).

```ts
function onReady(opt_callback?: () => void) {}  // ✗
function onReady(callback?: () => void) {}      // ✓
class A { private count_ = 0; }                 // ✗ trailing underscore
const [a, , b] = [1, 5, 10];                    // ✓ leave unused elements empty, not `const [a, _, b]`
```

- Names must be descriptive: short names are allowed only in scopes of ≤10 lines. `errorCount`, `referrerUrl` ✓; `n`, `nErr`, `cstmrId` (letter-dropping abbreviations), `wgcConnections` (in-group jargon) ✗.
- Identifiers use only ASCII letters, digits, underscores (in constants and test names), and very rare `$` (the Observable `$` suffix is an optional community convention); test method names may use structured underscores `testX_whenY_doesZ()`.
- File names use `snake_case`; namespace imports use lowerCamelCase — the mismatch between the two is normal: `import * as fooBar from './foo_bar';` ✓.

## Error-handling idioms

- Under `strict`, the `catch` variable has type `unknown` (`useUnknownInCatchVariables`) — **you must narrow it before use**.

```ts
try { await save(); } catch (e) {
  console.error(e.message);  // ✗ TS18046: e is of type 'unknown'
}
try { await save(); } catch (e) {
  if (e instanceof Error) console.error(e.message);  // ✓
  else throw e;                                      // ✓ rethrow non-Error values, don't swallow
}
```

- Only `throw Error` and its subclasses; the same applies to Promise rejections (`@typescript-eslint/only-throw-error`, `prefer-promise-reject-errors`).

```ts
throw 'not found';                    // ✗ strings have no stack and can't be instanceof-checked
throw new NotFoundError(id);          // ✓
Promise.reject(new Error('boom'));    // ✓
```

- Custom errors: `class NotFoundError extends Error {}`; when you need machine-discriminable error codes, use a discriminated-union return value instead of exceptions (a common convention in libraries and boundary layers).
- Keep try blocks minimal so the reader can see exactly which line may throw (Google: keep try blocks focused): `let r; try { r = mayThrow(); } catch {...} use(r);` — do not stuff the entire function body into a try.
- Every Promise must be handled: `await`, `return`, `.catch()`, or an explicit `void` to mark intentional discard; enforced by `no-floating-promises` (requires type information).

```ts
function handler() { fetchData(); }   // ✗ silently swallows the rejection
async function handler() { await fetchData(); }        // ✓
function handler() { void fetchData(); }               // ✓ explicitly marks "fire and forget"
```

- An `async` function body must contain an `await` or return a Promise (`require-await`); do not mix `async` with `.then()` chains.

## API / type-design idioms

From the official Do's and Don'ts and the Google guide, all directly checkable by lint/tsc:

- Use lowercase primitive types: `string / number / boolean / symbol / object`; **never** use `String / Number / Boolean / Object` (boxed types), and never instantiate `new String()` etc.

```ts
function reverse(s: String): String;  // ✗
function reverse(s: string): string;  // ✓
```

- Do not use `any` (except during migration); use `unknown` for "I don't know what this is". Do not use `{}` either (any non-nullish value is assignable to it); use `Record<string, T>` for dictionaries.

```ts
function parse(data: any) { return data.foo; }  // ✗ property access completely unchecked
function parse(data: unknown) {                 // ✓
  if (typeof data === 'object' && data !== null && 'foo' in data) { ... }
}
```

- If a callback's return value is ignored, type it `() => void` rather than `() => any` (prevents misuse of the return value).
- Do **not** mark callback parameters optional: passing a callback with fewer parameters is legal anyway. `(data: unknown, elapsedTime?: number) => void` ✗ → `(data: unknown, elapsedTime: number) => void` ✓.
- Overload ordering: **specific first, general last** (TS picks the first matching overload).

```ts
declare function fn(x: unknown): unknown;        // ✗ placed first, it shadows every later overload
declare function fn(x: HTMLDivElement): string;
declare function fn(x: HTMLElement): number;
declare function fn(x: unknown): unknown;        // ✓
```

- Multiple overloads differing only in a trailing parameter → merge into an optional parameter; overloads differing only in one parameter's type → merge into a union type.

```ts
utcOffset(b: number): Moment; utcOffset(b: string): Moment;  // ✗
utcOffset(b: number | string): Moment;                       // ✓
```

- Use `interface` for object shapes rather than a type alias (Google; better performance and error messages); reserve `type` for unions/tuples/primitives. A generic that never uses its type parameter is an error.
- Arrays: use `T[]` / `readonly T[]` for simple element types; use `Array<T>` for complex elements (unions, object literals); decide per nesting level. `string[]` ✓, `(string|number)[]` ✗ → `Array<string|number>` ✓.
- Annotate object literals with `: Foo`, not `as Foo` — the annotation gets excess property checking, which catches leftover keys after a field rename.

```ts
const foo = { bar: 123, bam: 'x' } as Foo;  // ✗ bam was renamed to baz, no error reported
const foo: Foo = { bar: 123, bam: 'x' };    // ✓ compile error: 'bam' does not exist
```

- Type aliases **must not** embed `|null` / `|undefined`; add them at the actual point of use. Use `?` for optional fields rather than an explicit `|undefined`.

```ts
type CoffeeResponse = Latte | Americano | undefined;  // ✗
type CoffeeResponse = Latte | Americano;              // ✓
getLatte(): CoffeeResponse | undefined;               // ✓ annotate at the point of use
interface Order { milk?: Milk; }                      // ✓
interface Order { milk: Milk | undefined; }           // ✗ (Google style)
```

- Assertions (`as`, `!`) produce no runtime check; they must have an obvious justification with a comment. Prefer writing a runtime check (`instanceof` / type guard). A double assertion must go through `unknown` (`(x as unknown as Foo)`), never through `any`. Use only `as` syntax for assertions; the angle-bracket form `<Foo>x` is banned (it also conflicts with JSX in TSX).
- `const enum` is banned (single-file transpilation breaks under `isolatedModules`); use a plain `enum` or an `as const` object + union type.
- No `namespace` / `import x = require()` / `/// <reference>` — always ES modules. No default exports; use named exports everywhere (Google; keeps imported names unique and searchable). No mutable `export let` exports; export a getter function when you need a mutable binding.
- Write type-only imports as `import type {Foo}`; write re-exported types as `export type {Foo}` (required by `isolatedModules` / `verbatimModuleSyntax`).
- Do not decorate functions with type information: a `getFoo(): Foo | null` is simply named `getFoo`, not `getFooOrNull`.
- Classes: use parameter properties for constructor injection, `constructor(private readonly svc: Svc) {}`; initializing fields at the declaration site can eliminate the constructor entirely; getters must be pure and side-effect free; mark properties `readonly` when they are never reassigned after construction; **do not write redundant `public`**; do not use `#private` (use TS's `private`).

```ts
class Foo {
  constructor(private readonly barService: BarService) {}  // ✓
}
class Foo {
  private readonly barService: BarService;                 // ✗ manual plumbing
  constructor(barService: BarService) { this.barService = barService; }
}
```

- Prefer `function` declarations over `const f = () => ...` for top-level named functions (Google); always use arrow functions for callbacks, not `function` expressions; if an arrow function's return value goes unused, use a block body or a `void` prefix.

## Project layout conventions

Hard requirements from the Google guide:

- Source files are UTF-8; file contents follow a fixed order: copyright JSDoc → `@fileoverview` JSDoc → imports → implementation, with **exactly one blank line** between sections.
- Import files within the same project by relative path (`./foo`), limiting `../../../` depth; use named imports for frequently used symbols; in large APIs where names collide easily, use a namespace import `import * as tableview` rather than a row of `as` aliases.
- Export only symbols used externally; minimize the API surface. File scope is the namespace — do not write static container classes (`export class Container { static FOO = 1; }` ✗ → simply `export const FOO = 1;` ✓).

Common community layout (not mandated by Google, for reference): source in `src/`, tests in a sibling `test/` or co-located `*.test.ts`; build output in `dist/`, not committed; `package.json` declares the entry point with `"type": "module"` + the `exports` field; barrel files (`index.ts` re-exports) control the package's public surface — watch out for circular dependencies.

## Common AI anti-patterns

Ordered by frequency of appearance in AI-generated TS code; each is "syntactically correct, but a veteran would never write it this way":

1. **Silencing the compiler with assertions instead of fixing the types** — the most common. `as any`, `as unknown as T`, and chained `!` everywhere.

```ts
const user = JSON.parse(raw) as User;          // ✗ runtime shape completely unvalidated
(user!.profile!.address as Address).city!;     // ✗
const data: unknown = JSON.parse(raw);         // ✓
if (isUser(data)) { useUser(data); }           // ✓ runtime type guard
user?.profile?.address.city ?? 'unknown';      // ✓ optional chaining + ??
```

2. **Redundant type annotations**: annotating trivially inferable initializations (Google explicitly requires omitting them).

```ts
const count: number = 0;                    // ✗
const flags: Set<string> = new Set();       // ✗
const count = 0;                            // ✓
const flags = new Set<string>();            // ✓ only empty containers need an explicit generic
```

3. **Casting `(e as Error)` in a catch or using it without narrowing**; also empty catches, and pure-noise catches like `catch { console.log(e); throw e; }`. ✓ See the `instanceof` narrowing in the "Error handling" section.
4. **`any` leaking into the public API**: `function process(data: any)`, `Promise<any>`. ✓ Switch to `unknown` + narrowing, or a generic `<T>`.
5. **Using `||` for defaults and swallowing legitimate falsy values**; also loose comparisons like `== null` / `==`.

```ts
const timeout = opts.timeout || 5000;   // ✗ an explicit 0 gets swallowed
const timeout = opts.timeout ?? 5000;   // ✓ only blocks null/undefined (prefer-nullish-coalescing)
if (a === b) { ... }                    // ✓ always strict equality
if (x == null) { ... }                  // acceptable only when tolerating null/undefined; the team must agree
```

6. **The direct-callback-passing trap**: `['11','5','10'].map(parseInt)` → `[11, NaN, 2]` (parseInt receives the index as its second argument). ✓ `arr.map((n) => parseInt(n, 10))`, forwarding arguments explicitly (Google's original example).
7. **Floating promises**: in event callbacks, `useEffect`, or tests, calling `doAsync();` without await or catch, so rejections are silently lost. ✓ `await` / `void doAsync()`, and enable `no-floating-promises`.
8. **Overloads in place of optional parameters/union types**: AI loves generating three or four overloads that differ only in the trailing parameter. ✓ See the "API design" section — merge them when possible; reserve overloads for cases where the return shape genuinely differs.
9. **`String`/`Number`/`Boolean` wrapper types and `new Number(5)`**. ✓ Use the lowercase primitives everywhere; when you need a coercion, call `String(x)` / `Number(x)` as functions (Google's recommendation, better than `'' + x` / `+x`).
10. **`I`-prefixed interfaces and underscore-prefixed private members**: `IService`, `private _name`, `name_` are all habits AI carried over from C#/legacy JS. ✓ `Service`, `private name`.
11. **`enum` overuse or `const enum`**: generating a `const enum` for a pure set of strings breaks outright under `isolatedModules` builds; or conversely, using bare strings where type safety is needed. ✓ For string sets: `const Role = { Admin: 'admin', User: 'user' } as const; type Role = typeof Role[keyof typeof Role];`.
12. **Classes as namespaces**: `export class Utils { static slugify() {...} }`. ✓ Export top-level functions directly (`no-extraneous-class`).
13. **Default exports + giant static classes** (explicitly banned by Google); also mutable exports like `export let config`. ✓ Named exports + getters.
14. **`for...in` over arrays, or unfiltered iteration over objects** (pulls in prototype-chain keys). ✓ Use `for...of` for arrays; for objects use `for (const [k, v] of Object.entries(obj))`.
15. **Suppressing real errors with `@ts-ignore` / `@ts-expect-error`**: AI often uses these to "fix" hard-to-understand type errors. ✓ Use only where genuinely unsolvable, always with a comment explaining why; prefer `@ts-expect-error` (it warns when the error disappears; `ban-ts-comment` can be configured to require a description).
16. **Writing useless empty constructors / pure-forwarding constructors**: `constructor() {}` ✗ just delete it (`no-useless-constructor`).
17. **Mutable global singleton state**: a module-level `let cache = new Map()` is shared by all importers, making tests impossible to isolate. ✓ Constructor injection or an exported factory function.
18. **Mixing async/await with .then() chains**, or wrapping a purely synchronous function in `async`. ✓ Standardize on async/await; if it's synchronous, don't mark it `async` (`require-await`).

## Lint toolchain

- **tsc**: the type checker itself; `--noEmit` checks without emitting. Minimal tsconfig:

```json
{
  "compilerOptions": {
    "target": "es2022",
    "module": "nodenext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true,
    "isolatedModules": true,
    "verbatimModuleSyntax": true,
    "skipLibCheck": true
  }
}
```

  `strict` includes `noImplicitAny / strictNullChecks / strictBindCallApply / strictFunctionTypes / strictPropertyInitialization / useUnknownInCatchVariables / alwaysStrict`; `noUncheckedIndexedAccess` automatically adds `|undefined` to indexed access — the key switch for catching the AI habit of "index into an array and use the result directly".

- **ESLint + typescript-eslint**: static checks for JS/TS; `recommended` catches obvious errors, `strict` is stricter, `stylistic` governs style; the `*TypeChecked` series requires type information and uniquely covers `no-floating-promises`, `no-misused-promises`, `no-unsafe-assignment/call/member-access`, `restrict-template-expressions`, `require-await`. Minimal flat config (`eslint.config.mjs`):

```js
// @ts-check
import js from '@eslint/js';
import {defineConfig} from 'eslint/config';
import tseslint from 'typescript-eslint';

export default defineConfig({
  files: ['**/*.{ts,tsx}'],
  extends: [js.configs.recommended, tseslint.configs.recommendedTypeChecked],
  languageOptions: {parserOptions: {projectService: true}},
});
```

  Install: `npm i -D eslint @eslint/js typescript typescript-eslint`; run: `npx eslint .`

- **Prettier**: a pure formatter (indentation, quotes, line width) with no logic checks; its responsibilities are separate from ESLint's — don't let ESLint manage formatting. Configure `.prettierrc.json`: `{"singleQuote": true, "trailingComma": "all"}`; run `npx prettier --check .`.
- **Biome**: an all-in-one formatter+linter (Rust-based, fast) that can replace Prettier+ESLint; but it has **no type-aware rules**, so it cannot replace typescript-eslint's `*TypeChecked` rules. `biome.json`: `{"linter": {"enabled": true, "rules": {"recommended": true}}}`; run `npx biome check .`.
- Minimal CI command chain: `npx tsc --noEmit && npx eslint . && npx prettier --check .` (or replace the last two with `npx biome check .`).
