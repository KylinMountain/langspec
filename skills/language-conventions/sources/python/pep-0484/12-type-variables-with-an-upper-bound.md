<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   13/36 — Type variables with an upper bound
Index:   ./INDEX.md
-->

## Type variables with an upper bound

A type variable may specify an upper bound using `bound=<type>` (note: \<type\> itself cannot be parameterized by type variables). This means that an actual type substituted (explicitly or implicitly) for the type variable must be a subtype of the boundary type. Example:

    from typing import TypeVar, Sized

    ST = TypeVar('ST', bound=Sized)

    def longer(x: ST, y: ST) -> ST:
        if len(x) > len(y):
            return x
        else:
            return y

    longer([1], [1, 2])  # ok, return type List[int]
    longer({1}, {1, 2})  # ok, return type Set[int]
    longer([1], {1, 2})  # ok, return type Collection[int]

An upper bound cannot be combined with type constraints (as in used `AnyStr`, see the example earlier); type constraints cause the inferred type to be \_[exactly]() one of the constraint types, while an upper bound just requires that the actual type is a subtype of the boundary type.
