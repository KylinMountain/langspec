<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   14/36 — Covariance and contravariance
Index:   ./INDEX.md
-->

## Covariance and contravariance

Consider a class `Employee` with a subclass `Manager`. Now suppose we have a function with an argument annotated with `List[Employee]`. Should we be allowed to call this function with a variable of type `List[Manager]` as its argument? Many people would answer "yes, of course" without even considering the consequences. But unless we know more about the function, a type checker should reject such a call: the function might append an `Employee` instance to the list, which would violate the variable's type in the caller.

It turns out such an argument acts *contravariantly*, whereas the intuitive answer (which is correct in case the function doesn't mutate its argument!) requires the argument to act *covariantly*. A longer introduction to these concepts can be found on [Wikipedia](https://en.wikipedia.org/wiki/Covariance_and_contravariance_%28computer_science%29) and in `483`; here we just show how to control a type checker's behavior.

By default generic types are considered *invariant* in all type variables, which means that values for variables annotated with types like `List[Employee]` must exactly match the type annotation -- no subclasses or superclasses of the type parameter (in this example `Employee`) are allowed.

To facilitate the declaration of container types where covariant or contravariant type checking is acceptable, type variables accept keyword arguments `covariant=True` or `contravariant=True`. At most one of these may be passed. Generic types defined with such variables are considered covariant or contravariant in the corresponding variable. By convention, it is recommended to use names ending in `_co` for type variables defined with `covariant=True` and names ending in `_contra` for that defined with `contravariant=True`.

A typical example involves defining an immutable (or read-only) container class:

    from typing import TypeVar, Generic, Iterable, Iterator

    T_co = TypeVar('T_co', covariant=True)

    class ImmutableList(Generic[T_co]):
        def __init__(self, items: Iterable[T_co]) -> None: ...
        def __iter__(self) -> Iterator[T_co]: ...
        ...

    class Employee: ...

    class Manager(Employee): ...

    def dump_employees(emps: ImmutableList[Employee]) -> None:
        for emp in emps:
            ...

    mgrs = ImmutableList([Manager()])  # type: ImmutableList[Manager]
    dump_employees(mgrs)  # OK

The read-only collection classes in `typing` are all declared covariant in their type variable (e.g. `Mapping` and `Sequence`). The mutable collection classes (e.g. `MutableMapping` and `MutableSequence`) are declared invariant. The one example of a contravariant type is the `Generator` type, which is contravariant in the `send()` argument type (see below).

Note: Covariance or contravariance is *not* a property of a type variable, but a property of a generic class defined using this variable. Variance is only applicable to generic types; generic functions do not have this property. The latter should be defined using only type variables without `covariant` or `contravariant` keyword arguments. For example, the following example is fine:

    from typing import TypeVar

    class Employee: ...

    class Manager(Employee): ...

    E = TypeVar('E', bound=Employee)

    def dump_employee(e: E) -> None: ...

    dump_employee(Manager())  # OK

while the following is prohibited:

    B_co = TypeVar('B_co', covariant=True)

    def bad_func(x: B_co) -> B_co:  # Flagged as error by a type checker
        ...
