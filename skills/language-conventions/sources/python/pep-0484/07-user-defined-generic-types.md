<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   8/36 — User-defined generic types
Index:   ./INDEX.md
-->

## User-defined generic types

You can include a `Generic` base class to define a user-defined class as generic. Example:

    from typing import TypeVar, Generic
    from logging import Logger

    T = TypeVar('T')

    class LoggedVar(Generic[T]):
        def __init__(self, value: T, name: str, logger: Logger) -> None:
            self.name = name
            self.logger = logger
            self.value = value

        def set(self, new: T) -> None:
            self.log('Set ' + repr(self.value))
            self.value = new

        def get(self) -> T:
            self.log('Get ' + repr(self.value))
            return self.value

        def log(self, message: str) -> None:
            self.logger.info('{}: {}'.format(self.name, message))

`Generic[T]` as a base class defines that the class `LoggedVar` takes a single type parameter `T`. This also makes `T` valid as a type within the class body.

The `Generic` base class uses a metaclass that defines `__getitem__` so that `LoggedVar[t]` is valid as a type:

    from typing import Iterable

    def zero_all_vars(vars: Iterable[LoggedVar[int]]) -> None:
        for var in vars:
            var.set(0)

A generic type can have any number of type variables, and type variables may be constrained. This is valid:

    from typing import TypeVar, Generic
    ...

    T = TypeVar('T')
    S = TypeVar('S')

    class Pair(Generic[T, S]):
        ...

Each type variable argument to `Generic` must be distinct. This is thus invalid:

    from typing import TypeVar, Generic
    ...

    T = TypeVar('T')

    class Pair(Generic[T, T]):   # INVALID
        ...

The `Generic[T]` base class is redundant in simple cases where you subclass some other generic class and specify type variables for its parameters:

    from typing import TypeVar, Iterator

    T = TypeVar('T')

    class MyIter(Iterator[T]):
        ...

That class definition is equivalent to:

    class MyIter(Iterator[T], Generic[T]):
        ...

You can use multiple inheritance with `Generic`:

    from typing import TypeVar, Generic, Sized, Iterable, Container, Tuple

    T = TypeVar('T')

    class LinkedList(Sized, Generic[T]):
        ...

    K = TypeVar('K')
    V = TypeVar('V')

    class MyMapping(Iterable[Tuple[K, V]],
                    Container[Tuple[K, V]],
                    Generic[K, V]):
        ...

Subclassing a generic class without specifying type parameters assumes `Any` for each position. In the following example, `MyIterable` is not generic but implicitly inherits from `Iterable[Any]`:

    from typing import Iterable

    class MyIterable(Iterable):  # Same as Iterable[Any]
        ...

Generic metaclasses are not supported.
