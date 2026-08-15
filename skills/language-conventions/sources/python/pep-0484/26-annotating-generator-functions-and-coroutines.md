<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   27/36 — Annotating generator functions and coroutines
Index:   ./INDEX.md
-->

## Annotating generator functions and coroutines

The return type of generator functions can be annotated by the generic type `Generator[yield_type, send_type, return_type]` provided by `typing.py` module:

    def echo_round() -> Generator[int, float, str]:
        res = yield
        while res:
            res = yield round(res)
        return 'OK'

Coroutines introduced in `492` are annotated with the same syntax as ordinary functions. However, the return type annotation corresponds to the type of `await` expression, not to the coroutine type:

    async def spam(ignored: int) -> str:
        return 'spam'

    async def foo() -> None:
        bar = await spam(42)  # type: str

The `typing.py` module provides a generic version of ABC `collections.abc.Coroutine` to specify awaitables that also support `send()` and `throw()` methods. The variance and order of type variables correspond to those of `Generator`, namely `Coroutine[T_co, T_contra, V_co]`, for example:

    from typing import List, Coroutine
    c = None  # type: Coroutine[List[str], str, int]
    ...
    x = c.send('hi')  # type: List[str]
    async def bar() -> None:
        x = await c  # type: int

The module also provides generic ABCs `Awaitable`, `AsyncIterable`, and `AsyncIterator` for situations where more precise types cannot be specified:

    def op() -> typing.Awaitable[str]:
        if cond:
            return spam(42)
        else:
            return asyncio.Future(...)

# Compatibility with other uses of function annotations

A number of existing or potential use cases for function annotations exist, which are incompatible with type hinting. These may confuse a static type checker. However, since type hinting annotations have no runtime behavior (other than evaluation of the annotation expression and storing annotations in the `__annotations__` attribute of the function object), this does not make the program incorrect -- it just may cause a type checker to emit spurious warnings or errors.

To mark portions of the program that should not be covered by type hinting, you can use one or more of the following:

- a `# type: ignore` comment;
- a `@no_type_check` decorator on a class or function;
- a custom class or function decorator marked with `@no_type_check_decorator`.

For more details see later sections.

In order for maximal compatibility with offline type checking it may eventually be a good idea to change interfaces that rely on annotations to switch to a different mechanism, for example a decorator. In Python 3.5 there is no pressure to do this, however. See also the longer discussion under [Rejected alternatives](#rejected-alternatives) below.

# Type comments

No first-class syntax support for explicitly marking variables as being of a specific type is added by this PEP. To help with type inference in complex cases, a comment of the following format may be used:

    x = []                # type: List[Employee]
    x, y, z = [], [], []  # type: List[int], List[int], List[str]
    x, y, z = [], [], []  # type: (List[int], List[int], List[str])
    a, b, *c = range(5)   # type: float, float, List[float]
    x = [1, 2]            # type: List[int]

Type comments should be put on the last line of the statement that contains the variable definition. They can also be placed on `with` statements and `for` statements, right after the colon.

Examples of type comments on `with` and `for` statements:

    with frobnicate() as foo:  # type: int
        # Here foo is an int
        ...

    for x, y in points:  # type: float, float
        # Here x and y are floats
        ...

In stubs it may be useful to declare the existence of a variable without giving it an initial value. This can be done using `526` variable annotation syntax:

    from typing import IO

    stream: IO[str]

The above syntax is acceptable in stubs for all versions of Python. However, in non-stub code for versions of Python 3.5 and earlier there is a special case:

    from typing import IO

    stream = None  # type: IO[str]

Type checkers should not complain about this (despite the value `None` not matching the given type), nor should they change the inferred type to `Optional[...]` (despite the rule that does this for annotated arguments with a default value of `None`). The assumption here is that other code will ensure that the variable is given a value of the proper type, and all uses can assume that the variable has the given type.

The `# type: ignore` comment should be put on the line that the error refers to:

    import http.client
    errors = {
        'not_found': http.client.NOT_FOUND  # type: ignore
    }

A `# type: ignore` comment on a line by itself at the top of a file, before any docstrings, imports, or other executable code, silences all errors in the file. Blank lines and other comments, such as shebang lines and coding cookies, may precede the `# type: ignore` comment.

In some cases, linting tools or other comments may be needed on the same line as a type comment. In these cases, the type comment should be before other comments and linting markers:

> \# type: ignore \# \<comment or other marker\>

If type hinting proves useful in general, a syntax for typing variables may be provided in a future Python version. (**UPDATE**: This syntax was added in Python 3.6 through `526`.)

# Casts

Occasionally the type checker may need a different kind of hint: the programmer may know that an expression is of a more constrained type than a type checker may be able to infer. For example:

    from typing import List, cast

    def find_first_str(a: List[object]) -> str:
        index = next(i for i, x in enumerate(a) if isinstance(x, str))
        # We only get here if there's at least one string in a
        return cast(str, a[index])

Some type checkers may not be able to infer that the type of `a[index]` is `str` and only infer `object` or `Any`, but we know that (if the code gets to that point) it must be a string. The `cast(t, x)` call tells the type checker that we are confident that the type of `x` is `t`. At runtime a cast always returns the expression unchanged -- it does not check the type, and it does not convert or coerce the value.

Casts differ from type comments (see the previous section). When using a type comment, the type checker should still verify that the inferred type is consistent with the stated type. When using a cast, the type checker should blindly believe the programmer. Also, casts can be used in expressions, while type comments only apply to assignments.

# NewType helper function

There are also situations where a programmer might want to avoid logical errors by creating simple classes. For example:

    class UserId(int):
        pass

    def get_by_user_id(user_id: UserId):
        ...

However, this approach introduces a runtime overhead. To avoid this, `typing.py` provides a helper function `NewType` that creates simple unique types with almost zero runtime overhead. For a static type checker `Derived = NewType('Derived', Base)` is roughly equivalent to a definition:

    class Derived(Base):
        def __init__(self, _x: Base) -> None:
            ...

While at runtime, `NewType('Derived', Base)` returns a dummy function that simply returns its argument. Type checkers require explicit casts from `int` where `UserId` is expected, while implicitly casting from `UserId` where `int` is expected. Examples:

    UserId = NewType('UserId', int)

    def name_by_id(user_id: UserId) -> str:
        ...

    UserId('user')          # Fails type check

    name_by_id(42)          # Fails type check
    name_by_id(UserId(42))  # OK

    num = UserId(5) + 1     # type: int

`NewType` accepts exactly two arguments: a name for the new unique type, and a base class. The latter should be a proper class (i.e., not a type construct like `Union`, etc.), or another unique type created by calling `NewType`. The function returned by `NewType` accepts only one argument; this is equivalent to supporting only one constructor accepting an instance of the base class (see above). Example:

    class PacketId:
        def __init__(self, major: int, minor: int) -> None:
            self._major = major
            self._minor = minor

    TcpPacketId = NewType('TcpPacketId', PacketId)

    packet = PacketId(100, 100)
    tcp_packet = TcpPacketId(packet)  # OK

    tcp_packet = TcpPacketId(127, 0)  # Fails in type checker and at runtime

Both `isinstance` and `issubclass`, as well as subclassing will fail for `NewType('Derived', Base)` since function objects don't support these operations.

# Stub Files

Stub files are files containing type hints that are only for use by the type checker, not at runtime. There are several use cases for stub files:

- Extension modules
- Third-party modules whose authors have not yet added type hints
- Standard library modules for which type hints have not yet been written
- Modules that must be compatible with Python 2 and 3
- Modules that use annotations for other purposes

Stub files have the same syntax as regular Python modules. There is one feature of the `typing` module that is different in stub files: the `@overload` decorator described below.

The type checker should only check function signatures in stub files; It is recommended that function bodies in stub files just be a single ellipsis (`...`).

The type checker should have a configurable search path for stub files. If a stub file is found the type checker should not read the corresponding "real" module.

While stub files are syntactically valid Python modules, they use the `.pyi` extension to make it possible to maintain stub files in the same directory as the corresponding real module. This also reinforces the notion that no runtime behavior should be expected of stub files.

Additional notes on stub files:

- Modules and variables imported into the stub are not considered exported from the stub unless the import uses the `import ... as ...` form or the equivalent `from ... import ... as ...` form. (*UPDATE:* To clarify, the intention here is that only names imported using the form `X as X` will be exported, i.e. the name before and after `as` must be the same.)

- However, as an exception to the previous bullet, all objects imported into a stub using `from ... import *` are considered exported. (This makes it easier to re-export all objects from a given module that may vary by Python version.)

- Just like in [normal Python files](https://docs.python.org/3/reference/import.html#submodules), submodules automatically become exported attributes of their parent module when imported. For example, if the `spam` package has the following directory structure:

      spam/
          __init__.pyi
          ham.pyi

  where `__init__.pyi` contains a line such as `from . import ham` or `from .ham import Ham`, then `ham` is an exported attribute of `spam`.

- Stub files may be incomplete. To make type checkers aware of this, the file can contain the following code:

      def __getattr__(name) -> Any: ...

  Any identifier not defined in the stub is therefore assumed to be of type `Any`.
