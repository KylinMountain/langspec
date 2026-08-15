# Python Language Conventions and Idioms

> This file is the Python reference for the language-conventions skill. Read it through before writing or reviewing Python code; the rules are distilled from the verified authoritative documents listed below.

A compilation of rules that "experienced developers follow by default, but AI-generated code often violates," aimed at AI coding agents. All rules come from the verified sources listed below.

## Authoritative documents

| Document | URL | Status notes | Local copy |
|---|---|---| --- |
| PEP 8 Style Guide | https://peps.python.org/pep-0008/ | Official style guide, Status: Active | [`python/pep-0008/INDEX.md`](../sources/python/pep-0008/INDEX.md) |
| PEP 20 Zen of Python | https://peps.python.org/pep-0020/ | Official design aphorisms, Active; `import this` prints this text | [`python/pep-0020.md`](../sources/python/pep-0020.md) |
| PEP 257 Docstring Conventions | https://peps.python.org/pep-0257/ | Official docstring conventions, Active | [`python/pep-0257.md`](../sources/python/pep-0257.md) |
| PEP 484 Type Hints | https://peps.python.org/pep-0484/ | Foundation of type annotations, Final | [`python/pep-0484/INDEX.md`](../sources/python/pep-0484/INDEX.md) |
| PEP 604 Union syntax `X \| Y` | https://peps.python.org/pep-0604/ | Python 3.10+, Final | [`python/pep-0604.md`](../sources/python/pep-0604.md) |
| Google Python Style Guide | https://google.github.io/styleguide/pyguide.html | Google's official current guide, with many decisions not covered by PEP 8 (key reference) | [`python/google-python-style-guide/INDEX.md`](../sources/python/google-python-style-guide/INDEX.md) |
| pyproject.toml specification | https://packaging.python.org/en/latest/specifications/pyproject-toml/ | PyPA official packaging specification | — |

## Naming conventions

- Modules/packages: `lower_with_under`, short and all lowercase; package names should avoid underscores where possible. File names must end in `.py` and **hyphens are forbidden** (Google 3.16.3: files containing `-` cannot be imported or tested).
- Classes/exceptions: `CapWords`; exceptions that represent errors end with `Error` and must not duplicate the module name (Google 2.4: `foo.FooError` is stuttering, ✗).
- Functions/variables/methods/parameters: `lower_with_under`; constants `CAPS_WITH_UNDER`.
- Non-public: single leading underscore `_helper`. Google 3.16.2 explicitly **discourages** `__dunder` name mangling (it hurts readability and testability, and is not truly private); use it only to avoid accidental name collisions in subclasses (PEP 8).
- `self`/`cls` are fixed as the first parameter names of instance methods/class methods; when a parameter collides with a keyword, use a trailing underscore `class_`, never misspell it (PEP 8).
- Single characters `l`/`O`/`I` are forbidden (PEP 8); Google 3.16.1 further restricts single-character names to only five scenarios: `i,j,k,v` as iteration counters, `e` for exceptions, `f` for file handles, unconstrained TypeVars, and alignment with formulas from a paper.

```python
# ✓
MAX_RETRIES = 3
class HttpServerError(Exception): ...
def fetch_user(user_id: int) -> User: ...
class Config:
    def _validate(self) -> None: ...

# ✗
MaxRetries = 3                     # constants should be all caps
class HttpServer(Exception): ...   # exception missing the Error suffix
def fetchUser(userId): ...         # mixedCase only for legacy compatibility code
class config:
    def __validate(self): ...      # Google discourages name mangling
def process(l): ...                # single-character l is forbidden
```

## Error-handling idioms

- Catches must be specific: `except KeyError:` rather than a bare `except:`; a bare except swallows `SystemExit`/`KeyboardInterrupt` (PEP 8). To catch everything, use `except Exception:` and only at isolation points that re-raise or log (Google 2.4).
- Custom exceptions inherit from `Exception`, never from `BaseException` (PEP 8).
- Keep the `try` body minimal, to avoid accidentally catching a same-named exception raised by an unintended line:

```python
# ✓
try:
    value = collection[key]
except KeyError:
    return key_not_found(key)
else:
    return handle_value(value)

# ✗ try body too large; a KeyError inside handle_value is also swallowed
try:
    return handle_value(collection[key])
except KeyError:
    return key_not_found(key)
```

- Exception chaining: when replacing an exception use `raise X from Y`; to deliberately discard the context use `raise X from None`, but transfer key information (attribute name, original message) into the new exception (PEP 8).
- Release resources with `with` (context managers); use `finally` only for cleanup; `return/break/continue` are forbidden inside `finally` (they silently cancel an in-flight exception, PEP 8).
- **Never use `assert` for argument validation or business logic** (Google 2.4: under `-O`, asserts are stripped; the litmus test is that the code remains correct if the assert is deleted). Raise `ValueError` to validate preconditions:

```python
# ✓
if minimum < 1024:
    raise ValueError(f'Min. port must be at least 1024, not {minimum}.')
# ✗
assert minimum >= 1024, 'Minimum port must be at least 1024.'
```

- Prefer EAFP over LBYL: perform the operation directly and catch the specific exception, rather than checking `if os.path.exists(...)` beforehand (which has a TOCTOU race).
- Three principles for error messages (Google 3.10.2): precisely match the actual error condition, make interpolated parts clearly distinguishable, and be greppable; use `%r`/`{p=}` so values appear quoted/named.
- Use lazy `%s` placeholders in logging instead of f-strings (Google 3.10.1): disabled log levels pay no formatting cost, and the pattern can be aggregated in queries. `logger.info('User %s', uid)` ✓ / `logger.info(f'User {uid}')` ✗.

## API / type-design idioms

- **The mutable default argument trap** (Google 2.12, one of the most common AI mistakes): default values are evaluated only once, at function definition time.

```python
# ✓
def foo(a, b: Sequence | None = None):
    if b is None:
        b = []
def foo(a, b: Sequence = ()):  # an immutable empty tuple is allowed

# ✗
def foo(a, b=[]): ...               # the same list is shared across calls
def foo(a, b=time.time()): ...      # frozen at module load time
def foo(a, b: Mapping = {}): ...    # an annotation doesn't help either
```

- Always test for `None` with `is`/`is not None`; but beware of using `if x` as `if x is not None` — `0`/`[]`/`''` are also falsy (PEP 8).
- Use implicit falsiness for empty sequences: `if not seq:` ✓ / `if len(seq) == 0:` ✗; never compare booleans with `True`: `if greeting:` ✓ / `if greeting == True:` ✗ (PEP 8 / Google 2.14).
- Check types with `isinstance(obj, int)` ✓ / `type(obj) is type(1)` ✗ (PEP 8).
- Test prefixes with `s.startswith('bar')` ✓ / `s[:3] == 'bar'` ✗ (PEP 8).
- Return consistency: either all `return` statements in a function return an expression, or none do; otherwise write `return None` explicitly (PEP 8).
- Declare the public API explicitly with `__all__`; internal interfaces get a `_` prefix; imported names are implementation details by default and must not be relied upon externally (PEP 8).
- Prefer attributes over getters/setters; when computation is needed later, switch to `@property` without changing caller syntax. Properties must be cheap and feel side-effect-free (Google 2.13/PEP 8).
- Iterate with the default iterator: `for key in adict:` ✓ / `for key in adict.keys():` ✗; `for line in afile:` ✓ / `.readlines()` ✗ (Google 2.8). Never add or remove container elements while iterating.
- Comprehensions may have only a single `for` (Google 2.7): `[(x, y) for x in r1 for y in r2 if ...]` ✗; for nested loops, write a plain for loop.
- Assigning a `lambda` to a variable ✗, use `def` (PEP 8); anything longer than one line or 60-80 characters should be a nested def (Google 2.10); for multiplication and the like, use `operator.mul` instead of a lambda.
- Modern typing style (PEP 484/604/585, Google 3.19):
  - `int | str`, `str | None` instead of `Union[...]`/`Optional[...]` (3.10+; on older versions use `from __future__ import annotations`).
  - Built-in generics `list[int]`/`dict[str, int]` instead of `typing.List`/`typing.Dict`.
  - Use abstract containers `collections.abc.Sequence`/`Mapping` for parameter types rather than concrete `list` (Google 3.19.12).
  - Annotate at least the public API; do not annotate `self`/`cls`; do not annotate the return of `__init__`; nullable types must be explicit `X | None` — implicit `a: str = None` is forbidden.
  - Name type aliases in CapWords: `ComplexMap: TypeAlias = Mapping[str, Tensor]`.

## Project layout conventions

- Modern projects use `pyproject.toml` as the single configuration center (build system, tool configuration, metadata); the `src` layout prevents "accidentally importing successfully from the repo root":

```
project/
├── pyproject.toml          # [project] metadata + [tool.*] configuration
├── README.md
├── src/
│   └── mypackage/
│       ├── __init__.py     # public API: __all__ and re-exports
│       ├── core.py
│       └── _internal.py    # underscored module = package-private
└── tests/
    └── test_core.py        # test files named test_*.py, methods test_<unit under test>_<state>
```

- Import organization (PEP 8): at the top of the file; in three groups (standard library / third-party / local), separated by blank lines; one `import os` per line within each group (`import os, sys` is forbidden); `from x import *` is forbidden.
- Google 2.2/2.3 is stricter: import only packages and modules (in `from x import y`, y must be a module), use **fully qualified package names**, and forbid relative imports; symbols from `typing`/`collections.abc` are exempt and may be imported directly.
- Module-level dunders (`__all__`/`__version__`) go after the docstring and before other imports (except `from __future__`, which must come first) (PEP 8).
- Entry-point guard: `if __name__ == '__main__':` (Google 3.17: put the main logic in a `main()` function); only executable main files get a shebang `#!/usr/bin/env python3`.
- Avoid mutable global state; when it must be used, keep it module-private as `_name` plus public accessor functions (Google 2.5).

## Common AI anti-patterns

1. **Mutable default arguments** (see the previous section; explicitly forbidden by Google 2.12; machine-checkable with ruff B006).
2. **Bare except / overly broad except**:

```python
# ✗
try:
    process()
except:            # swallows everything, including KeyboardInterrupt and typos
    pass
# ✓
try:
    process()
except ProcessError:
    logger.exception('process failed')
    raise
```

3. **Comparing None or booleans with `==`**: `if x == None:` ✗ → `if x is None:` ✓; `if flag == True:` ✗ → `if flag:` ✓.
4. **Using `assert` for input validation** (see the previous section, Google 2.4).
5. **Getter/setter proliferation** (a Java habit): `get_name()`/`set_name()` ✗ → expose the attribute directly, switch to `@property` when needed ✓ (PEP 8/Google 2.13/3.15).
6. **Pointless nested classes / private classes hiding implementations**: Google 2.6 — don't nest just to hide things; a module-level `_` prefix suffices and keeps them testable.
7. **F-strings in logging** (see the previous section; machine-checkable with ruff G004).
8. **String concatenation with `+=` in a loop**: relies on a CPython implementation detail and is non-linear; use `''.join(parts)` (PEP 8).
9. **Reinventing the wheel**: `keys = [k for k in d.keys()]` → `list(d)`; `open()` without a paired `close()` → always `with open(...) as f:` (Google 3.11: stateful resources such as files/sockets must use `with`).
10. **Excessive "power features"**: dynamic `getattr` dispatch, metaclasses, `__del__` cleanup — Google 2.19 explicitly says to avoid these; write straightforward code.
11. **Docstrings that parrot the signature**: `"""function(a, b) -> list"""` ✗ (PEP 257: the signature is introspectable; docstrings describe behavior); one-line docstrings use an imperative verb and end with a period: `"""Return the pathname."""` ✓.
12. **`# type: ignore` without an error code**: it should carry a specific error code, `plt.plot()  # type: ignore[arg-type]`, and be locatable to the line; Google requires suppressions to be searchable and, when necessary, annotated with a reason.
13. **Implicit Optional**: `def f(a: str = None)` ✗ → `def f(a: str | None = None)` ✓ (Google 3.19.5).
14. **LBYL defensive checks**: checking `os.path.exists` before open ✗ → open directly and catch the specific `OSError` subclass (FileNotFoundError etc.; PEP 8 recommends the 3.3+ hierarchy).

## Lint toolchain

| Tool | What it enforces (one line) | Docs |
|---|---|---|
| ruff | Extremely fast linter+formatter; a one-stop replacement for flake8/isort/pydocstyle/pyupgrade and more | https://docs.astral.sh/ruff/ (configuration: https://docs.astral.sh/ruff/configuration/) |
| black | Uncompromising formatter (88 columns by default); the Google guide also recommends Black/Pyink | https://black.readthedocs.io/en/stable/ |
| isort | Import sorting and grouping (already covered by ruff's `I` rules) | https://pycqa.github.io/isort/ |
| mypy | Reference-implementation static type checker | https://mypy.readthedocs.io/en/stable/ |
| pyright | Microsoft's type checker, fast, same engine as pylance | https://microsoft.github.io/pyright/ |
| pylint | Deep linter, specified internally at Google (with the official pylintrc) | https://pylint.readthedocs.io/en/stable/ |
| bandit | Security audit (hardcoded passwords, shell injection, leftover asserts, etc.) | https://bandit.readthedocs.io/en/latest/ |

Minimal usable `pyproject.toml` (ruff alone covers lint+format+isort):

```toml
[tool.ruff]
line-length = 100          # PEP 8 allows teams to relax to 99+; Google uses 80
target-version = "py311"   # when omitted, ruff infers it from requires-python

[tool.ruff.lint]
select = [
  "E", "W",   # pycodestyle
  "F",        # pyflakes
  "B",        # flake8-bugbear: B006 mutable default argument, B008 function call in default
  "I",        # isort grouping and sorting
  "UP",       # pyupgrade: enforces modern syntax like X | Y, list[int]
  "G",        # logging-format: G004 forbids f-strings in logging
  "S",        # bandit security rules: S101 leftover asserts, etc.
  "D",        # pydocstyle (enable optionally, when the team wants docstring discipline)
]
ignore = ["D1"]  # trim according to team needs

[tool.ruff.lint.per-file-ignores]
"tests/*" = ["S101"]  # assert is expected usage in pytest

[tool.mypy]
python_version = "3.11"
strict = true
```

CI commands (all read-only checks, suitable for pipelines):

```bash
ruff check .            # lint (add --fix to auto-fix locally)
ruff format --check .   # format consistency (equivalent to black --check .)
mypy src/               # or pyright src/
bandit -r src/ -c pyproject.toml
```
