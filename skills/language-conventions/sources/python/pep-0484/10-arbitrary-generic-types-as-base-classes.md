<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   11/36 — Arbitrary generic types as base classes
Index:   ./INDEX.md
-->

## Arbitrary generic types as base classes

`Generic[T]` is only valid as a base class -- it's not a proper type. However, user-defined generic types such as `LinkedList[T]` from the above example and built-in generic types and ABCs such as `List[T]` and `Iterable[T]` are valid both as types and as base classes. For example, we can define a subclass of `Dict` that specializes type arguments:

    from typing import Dict, List, Optional

    class Node:
        ...

    class SymbolTable(Dict[str, List[Node]]):
        def push(self, name: str, node: Node) -> None:
            self.setdefault(name, []).append(node)

        def pop(self, name: str) -> Node:
            return self[name].pop()

        def lookup(self, name: str) -> Optional[Node]:
            nodes = self.get(name)
            if nodes:
                return nodes[-1]
            return None

`SymbolTable` is a subclass of `dict` and a subtype of `Dict[str, List[Node]]`.

If a generic base class has a type variable as a type argument, this makes the defined class generic. For example, we can define a generic `LinkedList` class that is iterable and a container:

    from typing import TypeVar, Iterable, Container

    T = TypeVar('T')

    class LinkedList(Iterable[T], Container[T]):
        ...

Now `LinkedList[int]` is a valid type. Note that we can use `T` multiple times in the base class list, as long as we don't use the same type variable `T` multiple times within `Generic[...]`.

Also consider the following example:

    from typing import TypeVar, Mapping

    T = TypeVar('T')

    class MyDict(Mapping[str, T]):
        ...

In this case MyDict has a single parameter, T.
