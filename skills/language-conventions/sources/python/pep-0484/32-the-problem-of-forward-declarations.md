<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   33/36 — The problem of forward declarations
Index:   ./INDEX.md
-->

## The problem of forward declarations

The current proposal is admittedly sub-optimal when type hints must contain forward references. Python requires all names to be defined by the time they are used. Apart from circular imports this is rarely a problem: "use" here means "look up at runtime", and with most "forward" references there is no problem in ensuring that a name is defined before the function using it is called.

The problem with type hints is that annotations (per `3107`, and similar to default values) are evaluated at the time a function is defined, and thus any names used in an annotation must be already defined when the function is being defined. A common scenario is a class definition whose methods need to reference the class itself in their annotations. (More general, it can also occur with mutually recursive classes.) This is natural for container types, for example:

    class Node:
        """Binary tree node."""

        def __init__(self, left: Node, right: Node):
            self.left = left
            self.right = right

As written this will not work, because of the peculiarity in Python that class names become defined once the entire body of the class has been executed. Our solution, which isn't particularly elegant, but gets the job done, is to allow using string literals in annotations. Most of the time you won't have to use this though -- most *uses* of type hints are expected to reference builtin types or types defined in other modules.

A counterproposal would change the semantics of type hints so they aren't evaluated at runtime at all (after all, type checking happens off-line, so why would type hints need to be evaluated at runtime at all). This of course would run afoul of backwards compatibility, since the Python interpreter doesn't actually know whether a particular annotation is meant to be a type hint or something else.

A compromise is possible where a `__future__` import could enable turning *all* annotations in a given module into string literals, as follows:

    from __future__ import annotations

    class ImSet:
        def add(self, a: ImSet) -> List[ImSet]: ...

    assert ImSet.add.__annotations__ == {'a': 'ImSet', 'return': 'List[ImSet]'}

Such a `__future__` import statement may be proposed in a separate PEP.

(*UPDATE:* That `__future__` import statement and its consequences are discussed in `563`.)
