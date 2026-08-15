<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   17/36 — Union types
Index:   ./INDEX.md
-->

## Union types

Since accepting a small, limited set of expected types for a single argument is common, there is a new special factory called `Union`. Example:

    from typing import Union

    def handle_employees(e: Union[Employee, Sequence[Employee]]) -> None:
        if isinstance(e, Employee):
            e = [e]
        ...

A type factored by `Union[T1, T2, ...]` is a supertype of all types `T1`, `T2`, etc., so that a value that is a member of one of these types is acceptable for an argument annotated by `Union[T1, T2, ...]`.

One common case of union types are *optional* types. By default, `None` is an invalid value for any type, unless a default value of `None` has been provided in the function definition. Examples:

    def handle_employee(e: Union[Employee, None]) -> None: ...

As a shorthand for `Union[T1, None]` you can write `Optional[T1]`; for example, the above is equivalent to:

    from typing import Optional

    def handle_employee(e: Optional[Employee]) -> None: ...

A past version of this PEP allowed type checkers to assume an optional type when the default value is `None`, as in this code:

    def handle_employee(e: Employee = None): ...

This would have been treated as equivalent to:

    def handle_employee(e: Optional[Employee] = None) -> None: ...

This is no longer the recommended behavior. Type checkers should move towards requiring the optional type to be made explicit.
