<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   22/36 — Annotating instance and class methods
Index:   ./INDEX.md
-->

## Annotating instance and class methods

In most cases the first argument of class and instance methods does not need to be annotated, and it is assumed to have the type of the containing class for instance methods, and a type object type corresponding to the containing class object for class methods. In addition, the first argument in an instance method can be annotated with a type variable. In this case the return type may use the same type variable, thus making that method a generic function. For example:

    T = TypeVar('T', bound='Copyable')
    class Copyable:
        def copy(self: T) -> T:
            # return a copy of self

    class C(Copyable): ...
    c = C()
    c2 = c.copy()  # type here should be C

The same applies to class methods using `Type[]` in an annotation of the first argument:

    T = TypeVar('T', bound='C')
    class C:
        @classmethod
        def factory(cls: Type[T]) -> T:
            # make a new instance of cls

    class D(C): ...
    d = D.factory()  # type here should be D

Note that some type checkers may apply restrictions on this use, such as requiring an appropriate upper bound for the type variable used (see examples).
