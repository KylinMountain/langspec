<!--
Vendored copy for offline reference. Do not edit.
Title:   PEP 484 — Type Hints
Source:  https://raw.githubusercontent.com/python/peps/main/peps/pep-0484.rst
License: Public domain / CC0-1.0 (see the PEP's Copyright section)
Fetched: 2026-08-15
Chunk:   30/36 — The Typeshed Repo
Index:   ./INDEX.md
-->

## The Typeshed Repo

There is a [shared repository](https://github.com/python/typeshed) where useful stubs are being collected. Policies regarding the stubs collected here will be decided separately and reported in the repo's documentation. Note that stubs for a given package will not be included here if the package owners have specifically requested that they be omitted.

# Exceptions

No syntax for listing explicitly raised exceptions is proposed. Currently the only known use case for this feature is documentational, in which case the recommendation is to put this information in a docstring.

# The `typing` Module

To open the usage of static type checking to Python 3.5 as well as older versions, a uniform namespace is required. For this purpose, a new module in the standard library is introduced called `typing`.

It defines the fundamental building blocks for constructing types (e.g. `Any`), types representing generic variants of builtin collections (e.g. `List`), types representing generic collection ABCs (e.g. `Sequence`), and a small collection of convenience definitions.

Note that special type constructs, such as `Any`, `Union`, and type variables defined using `TypeVar` are only supported in the type annotation context, and `Generic` may only be used as a base class. All of these (except for unparameterized generics) will raise `TypeError` if appear in `isinstance` or `issubclass`.

Fundamental building blocks:

- Any, used as `def get(key: str) -> Any: ...`
- Union, used as `Union[Type1, Type2, Type3]`
- Callable, used as `Callable[[Arg1Type, Arg2Type], ReturnType]`
- Tuple, used by listing the element types, for example `Tuple[int, int, str]`. The empty tuple can be typed as `Tuple[()]`. Arbitrary-length homogeneous tuples can be expressed using one type and ellipsis, for example `Tuple[int, ...]`. (The `...` here are part of the syntax, a literal ellipsis.)
- TypeVar, used as `X = TypeVar('X', Type1, Type2, Type3)` or simply `Y = TypeVar('Y')` (see above for more details)
- Generic, used to create user-defined generic classes
- Type, used to annotate class objects

Generic variants of builtin collections:

- Dict, used as `Dict[key_type, value_type]`
- DefaultDict, used as `DefaultDict[key_type, value_type]`, a generic variant of `collections.defaultdict`
- List, used as `List[element_type]`
- Set, used as `Set[element_type]`. See remark for `AbstractSet` below.
- FrozenSet, used as `FrozenSet[element_type]`

Note: `Dict`, `DefaultDict`, `List`, `Set` and `FrozenSet` are mainly useful for annotating return values. For arguments, prefer the abstract collection types defined below, e.g. `Mapping`, `Sequence` or `AbstractSet`.

Generic variants of container ABCs (and a few non-containers):

- Awaitable
- AsyncIterable
- AsyncIterator
- ByteString
- Callable (see above, listed here for completeness)
- Collection
- Container
- ContextManager
- Coroutine
- Generator, used as `Generator[yield_type, send_type, return_type]`. This represents the return value of generator functions. It is a subtype of `Iterable` and it has additional type variables for the type accepted by the `send()` method (it is contravariant in this variable -- a generator that accepts sending it `Employee` instance is valid in a context where a generator is required that accepts sending it `Manager` instances) and the return type of the generator.
- Hashable (not generic, but present for completeness)
- ItemsView
- Iterable
- Iterator
- KeysView
- Mapping
- MappingView
- MutableMapping
- MutableSequence
- MutableSet
- Sequence
- Set, renamed to `AbstractSet`. This name change was required because `Set` in the `typing` module means `set()` with generics.
- Sized (not generic, but present for completeness)
- ValuesView

A few one-off types are defined that test for single special methods (similar to `Hashable` or `Sized`):

- Reversible, to test for `__reversed__`
- SupportsAbs, to test for `__abs__`
- SupportsComplex, to test for `__complex__`
- SupportsFloat, to test for `__float__`
- SupportsInt, to test for `__int__`
- SupportsRound, to test for `__round__`
- SupportsBytes, to test for `__bytes__`

Convenience definitions:

- Optional, defined by `Optional[t] == Union[t, None]`
- Text, a simple alias for `str` in Python 3, for `unicode` in Python 2
- AnyStr, defined as `TypeVar('AnyStr', Text, bytes)`
- NamedTuple, used as `NamedTuple(type_name, [(field_name, field_type), ...])` and equivalent to `collections.namedtuple(type_name, [field_name, ...])`. This is useful to declare the types of the fields of a named tuple type.
- NewType, used to create unique types with little runtime overhead `UserId = NewType('UserId', int)`
- cast(), described earlier
- @no_type_check, a decorator to disable type checking per class or function (see below)
- @no_type_check_decorator, a decorator to create your own decorators with the same meaning as `@no_type_check` (see below)
- @type_check_only, a decorator only available during type checking for use in stub files (see above); marks a class or function as unavailable during runtime
- @overload, described earlier
- get_type_hints(), a utility function to retrieve the type hints from a function or method. Given a function or method object, it returns a dict with the same format as `__annotations__`, but evaluating forward references (which are given as string literals) as expressions in the context of the original function or method definition.
- TYPE_CHECKING, `False` at runtime but `True` to type checkers

I/O related types:

- IO (generic over `AnyStr`)
- BinaryIO (a simple subtype of `IO[bytes]`)
- TextIO (a simple subtype of `IO[str]`)

Types related to regular expressions and the `re` module:

- Match and Pattern, types of `re.match()` and `re.compile()` results (generic over `AnyStr`)

# Suggested syntax for Python 2.7 and straddling code

Some tools may want to support type annotations in code that must be compatible with Python 2.7. For this purpose this PEP has a suggested (but not mandatory) extension where function annotations are placed in a `# type:` comment. Such a comment must be placed immediately following the function header (before the docstring). An example: the following Python 3 code:

    def embezzle(self, account: str, funds: int = 1000000, *fake_receipts: str) -> None:
        """Embezzle funds from account using fake receipts."""
        <code goes here>

is equivalent to the following:

    def embezzle(self, account, funds=1000000, *fake_receipts):
        # type: (str, int, *str) -> None
        """Embezzle funds from account using fake receipts."""
        <code goes here>

Note that for methods, no type is needed for `self`.

For an argument-less method it would look like this:

    def load_cache(self):
        # type: () -> bool
        <code>

Sometimes you want to specify the return type for a function or method without (yet) specifying the argument types. To support this explicitly, the argument list may be replaced with an ellipsis. Example:

    def send_email(address, sender, cc, bcc, subject, body):
        # type: (...) -> bool
        """Send an email message.  Return True if successful."""
        <code>

Sometimes you have a long list of parameters and specifying their types in a single `# type:` comment would be awkward. To this end you may list the arguments one per line and add a `# type:` comment per line after an argument's associated comma, if any. To specify the return type use the ellipsis syntax. Specifying the return type is not mandatory and not every argument needs to be given a type. A line with a `# type:` comment should contain exactly one argument. The type comment for the last argument (if any) should precede the close parenthesis. Example:

    def send_email(address,     # type: Union[str, List[str]]
                   sender,      # type: str
                   cc,          # type: Optional[List[str]]
                   bcc,         # type: Optional[List[str]]
                   subject='',
                   body=None    # type: List[str]
                   ):
        # type: (...) -> bool
        """Send an email message.  Return True if successful."""
        <code>

Notes:

- Tools that support this syntax should support it regardless of the Python version being checked. This is necessary in order to support code that straddles Python 2 and Python 3.

- It is not allowed for an argument or return value to have both a type annotation and a type comment.

- When using the short form (e.g. `# type: (str, int) -> None`) every argument must be accounted for, except the first argument of instance and class methods (those are usually omitted, but it's allowed to include them).

- The return type is mandatory for the short form. If in Python 3 you would omit some argument or the return type, the Python 2 notation should use `Any`.

- When using the short form, for `*args` and `**kwds`, put 1 or 2 stars in front of the corresponding type annotation. (As with Python 3 annotations, the annotation here denotes the type of the individual argument values, not of the tuple/dict that you receive as the special argument value `args` or `kwds`.)

- Like other type comments, any names used in the annotations must be imported or defined by the module containing the annotation.

- When using the short form, the entire annotation must be one line.

- The short form may also occur on the same line as the close parenthesis, e.g.:

      def add(a, b):  # type: (int, int) -> int
          return a + b

- Misplaced type comments will be flagged as errors by a type checker. If necessary, such comments could be commented twice. For example:

      def f():
          '''Docstring'''
          # type: () -> None  # Error!

      def g():
          '''Docstring'''
          # # type: () -> None  # This is OK

When checking Python 2.7 code, type checkers should treat the `int` and `long` types as equivalent. For parameters typed as `Text`, arguments of type `str` as well as `unicode` should be acceptable.

# Rejected Alternatives

During discussion of earlier drafts of this PEP, various objections were raised and alternatives were proposed. We discuss some of these here and explain why we reject them.

Several main objections were raised.
