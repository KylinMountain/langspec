<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   10/36 — Instantiating generic classes and type erasure
Index:   ./INDEX.md
-->

## Instantiating generic classes and type erasure

User-defined generic classes can be instantiated. Suppose we write a `Node` class inheriting from `Generic[T]`:

    from typing import TypeVar, Generic

    T = TypeVar('T')

    class Node(Generic[T]):
        ...

To create `Node` instances you call `Node()` just as for a regular class. At runtime the type (class) of the instance will be `Node`. But what type does it have to the type checker? The answer depends on how much information is available in the call. If the constructor (`__init__` or `__new__`) uses `T` in its signature, and a corresponding argument value is passed, the type of the corresponding argument(s) is substituted. Otherwise, `Any` is assumed. Example:

    from typing import TypeVar, Generic

    T = TypeVar('T')

    class Node(Generic[T]):
        x = None  # type: T # Instance attribute (see below)
        def __init__(self, label: T = None) -> None:
            ...

    x = Node('')  # Inferred type is Node[str]
    y = Node(0)   # Inferred type is Node[int]
    z = Node()    # Inferred type is Node[Any]

In case the inferred type uses `[Any]` but the intended type is more specific, you can use a type comment (see below) to force the type of the variable, e.g.:

    # (continued from previous example)
    a = Node()  # type: Node[int]
    b = Node()  # type: Node[str]

Alternatively, you can instantiate a specific concrete type, e.g.:

    # (continued from previous example)
    p = Node[int]()
    q = Node[str]()
    r = Node[int]('')  # Error
    s = Node[str](0)   # Error

Note that the runtime type (class) of `p` and `q` is still just `Node` -- `Node[int]` and `Node[str]` are distinguishable class objects, but the runtime class of the objects created by instantiating them doesn't record the distinction. This behavior is called "type erasure"; it is common practice in languages with generics (e.g. Java, TypeScript).

Using generic classes (parameterized or not) to access attributes will result in type check failure. Outside the class definition body, a class attribute cannot be assigned, and can only be looked up by accessing it through a class instance that does not have an instance attribute with the same name:

    # (continued from previous example)
    Node[int].x = 1  # Error
    Node[int].x      # Error
    Node.x = 1       # Error
    Node.x           # Error
    type(p).x        # Error
    p.x              # Ok (evaluates to None)
    Node[int]().x    # Ok (evaluates to None)
    p.x = 1          # Ok, but assigning to instance attribute

Generic versions of abstract collections like `Mapping` or `Sequence` and generic versions of built-in classes -- `List`, `Dict`, `Set`, and `FrozenSet` -- cannot be instantiated. However, concrete user-defined subclasses thereof and generic versions of concrete collections can be instantiated:

    data = DefaultDict[int, bytes]()

Note that one should not confuse static types and runtime classes. The type is still erased in this case and the above expression is just a shorthand for:

    data = collections.defaultdict()  # type: DefaultDict[int, bytes]

It is not recommended to use the subscripted class (e.g. `Node[int]`) directly in an expression -- using a type alias (e.g. `IntNode = Node[int]`) instead is preferred. (First, creating the subscripted class, e.g. `Node[int]`, has a runtime cost. Second, using a type alias is more readable.)
