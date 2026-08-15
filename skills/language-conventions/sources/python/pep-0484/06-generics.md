<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   7/36 — Generics
Index:   ./INDEX.md
-->

## Generics

Since type information about objects kept in containers cannot be statically inferred in a generic way, abstract base classes have been extended to support subscription to denote expected types for container elements. Example:

    from typing import Mapping, Set

    def notify_by_email(employees: Set[Employee], overrides: Mapping[str, str]) -> None: ...

Generics can be parameterized by using a new factory available in `typing` called `TypeVar`. Example:

    from typing import Sequence, TypeVar

    T = TypeVar('T')      # Declare type variable

    def first(l: Sequence[T]) -> T:   # Generic function
        return l[0]

In this case the contract is that the returned value is consistent with the elements held by the collection.

A `TypeVar()` expression must always directly be assigned to a variable (it should not be used as part of a larger expression). The argument to `TypeVar()` must be a string equal to the variable name to which it is assigned. Type variables must not be redefined.

`TypeVar` supports constraining parametric types to a fixed set of possible types (note: those types cannot be parameterized by type variables). For example, we can define a type variable that ranges over just `str` and `bytes`. By default, a type variable ranges over all possible types. Example of constraining a type variable:

    from typing import TypeVar, Text

    AnyStr = TypeVar('AnyStr', Text, bytes)

    def concat(x: AnyStr, y: AnyStr) -> AnyStr:
        return x + y

The function `concat` can be called with either two `str` arguments or two `bytes` arguments, but not with a mix of `str` and `bytes` arguments.

There should be at least two constraints, if any; specifying a single constraint is disallowed.

Subtypes of types constrained by a type variable should be treated as their respective explicitly listed base types in the context of the type variable. Consider this example:

    class MyStr(str): ...

    x = concat(MyStr('apple'), MyStr('pie'))

The call is valid but the type variable `AnyStr` will be set to `str` and not `MyStr`. In effect, the inferred type of the return value assigned to `x` will also be `str`.

Additionally, `Any` is a valid value for every type variable. Consider the following:

    def count_truthy(elements: List[Any]) -> int:
        return sum(1 for elem in elements if elem)

This is equivalent to omitting the generic notation and just saying `elements: List`.
