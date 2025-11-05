# SI 506: Nested Data Structures

## Python 3.x Glossary

## 1.0 New for this week

* __JSON__. [JSON](https://www.json.org/json-en.html) (JavaScript Object Notation) is a lightweight
  data interchange format for exchanging information between systems.

* __deserialize__. Decode a JSON document into a Python object such as a list or dictionary.

* __nested Loop__. A `for` or `while` loop located within the code block of another loop.

* __serialize__. Encode a Python object as a JSON formatted stream or a JSON formatted string.

## 1.0 Environment

* __Python_interpreter__. The "engine" that parses, compiles, and executes Python code.

* __Python_interactive console__. Also known as the Python shell, the interactive console is a
  command line interpreter or REPL (Read-Evaluate-Print-Loop) that executes Python code on a
  line-by-line basis. The interactive console is especially useful for testing snippets of code,
  debugging, performing quick calculations, or learning Python.

## 2.0 Basic syntax and semantics

* __accumulator pattern__. A design pattern that employs a variable to accumulate or aggregate
  values. The accumulator pattern is often used in conjunction with a loop to iterate over a
  sequence of values.

* __comment__. Explanatory text embedded in code with no impact on the runtime
  characteristics of the program or script. Single line comments are delineated by prefacing
  the line with a hash (`#`) character.

* __conditional statement__. A statement that controls the flow of execution based on a condition.
  The `if`, `elif`, and `else` statements are examples of conditional statements.

* __expression__. An accumulation of values, operators, and/or function calls that return a value.
  `len(< some_sequence >)` is considered an expression.

* __flow of execution__. The order in which statements in a program are executed. Also referred to
  as _control flow_.

* __immutable__. A characteristic of certain object types that renders them incapable of change.
  Strings and tuples are examples of an immutable type.

* __index__. Numeric position of an element or item contained in an ordered sequence. Python
  indexes are _zero-based_, i.e., the first element's index value is `0` not `1`.

* __iterable__. An object capable of returning its members one at a time. Strings, lists, tuples,
  and dictionaries are examples of an iterable.

* __mutable__. A characteristic of certain object types that render them modifiable. Lists and
  dictionaries are examples of a mutable type.

* __object__. A data [abstraction](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types)
  that possesses, at a minimum, an identity, type, and value. An object's attributes may also include
  defined behaviors (known as _methods_) that can be accessed by a user.

* __operator__. A [symbol](https://www.w3schools.com/python/python_operators.asp) for performing
  operations on values and variables. The assignment operator (`=`) and arithmetic operators
  (`+`, `-`, `*`, `/`, `**`, `%`, `//`).

* __scope__. The part of a script or program in which a variable and the object to which it is
  assigned is visible and accessible.

* __sequence__. An [iterable](https://docs.python.org/3/glossary.html#term-iterable) such as a
  `str`, `list`, `tuple`, or `set` whose members (e.g., characters, elements, items) can be
  accessed individually or in groups by employing integer indices in the case of sequences or keys
  in the case of dictionaries.

* __slice__. A subset of a sequence. A slice is created using the slice notation operator `[]` with
  colons separating numbers when several are given, such as in `variable_name[1:3:5]`. The bracket
  notation uses slice objects internally.

* __statement__. An instruction that the Python interpreter can execute. For example, assigning a
  variable to a value such as `name = "arwhyte"` is considered a statement. A statement can be
  composed of one or more expressions (the reverse is not true).

* __subscript operator__. Square brackets (`[]`) appended to a sequence that enclose either an
  index value or a slicing expression. The resulting expression is used to access individual or
  groups of characters, elements, or items.

* __truth value__. In Python any object can be tested for its
  [truth value](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) using an `if`
  or `while` condition or when it is used as an operand in a
  [Boolean operation](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not).

* __variable__. A name, label or pointer that refers to an object in memory.

* __value__. Data attached to an object. Data can range from a "primitive" type such as a
  number or boolean to more complex data types such as sequences, maps, date, and time, or even a
  the absence of a value as represented by `None`.

## 3.0 Data types

A data type (or type) is a data structure that contains a value or values. Each data type also
possess attributes that determine the operations that can be performed on it.

* __boolean__. A [truth value](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
  type ([`bool`](https://docs.python.org/3/library/functions.html#bool)) or expression that
  evaluates to `True` or `False`.

* __dictionary__. A _mutable_ [mapping](https://docs.python.org/3/glossary.html#term-mapping) type
  ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict)) wherein each referenced value is
  associated with or mapped to a defined key that is used to access the value. A dictionary is
  delineated by the use of curly braces (`{}`) and each `key: value` pair is separated by a comma
  (`,`) as in `{"institution": "University of Michigan", "fight_song": "The Victors"}`.

* __float__. A numeric type ([`float`](https://docs.python.org/3/library/functions.html#float))
  that references a floating point number.

* __integer__. A numeric type ([`int`](https://docs.python.org/3/library/functions.html#int))
  that references a whole number.

* __list__. A _mutable_ [sequence](https://docs.python.org/3/glossary.html#term-sequence) type
  ([`list`](https://docs.python.org/3/library/stdtypes.html#list)) of object references
  (i.e., elements) that can be _mutated_ after creation. A list is delineated by the use of square
  braces (`[]`) as in `["arwhyte", "csev", "cteplovs"]`. List elements can be accessed either
  individually or in groups by employing integer indices.

* __range__. The `range` type is not a function but an immutable sequence type like a string or a
  tuple. When instantiated (i.e., created) the `range` object represents a sequence of numbers that
  can be looped over.

* __string__. An _immutable_ [sequence](https://docs.python.org/3/glossary.html#term-sequence) type
  ([`str`](https://docs.python.org/3/library/stdtypes.html#str)) of character references. Strings
  are delineated by the use of double (`""`) or single quotes (`''`) as in `"SI 506"`. Individual
  characters can be accessed either individually or in groups employing integer indices.

* __tuple__. A _immutable_ [sequence](https://docs.python.org/3/glossary.html#term-sequence) type
  ([`tuple`](https://docs.python.org/3/library/stdtypes.html#tuple)) of item references. Tuples are
  delineated by the use of parentheses (`()`) as in `("Ann Arbor", "MI")`. Tuple items can be
  accessed individually or in groups employing integer indices. Single item tuples _must_ include a
  trailing comma (`,`) as in `("Go Blue",)` or the expression will be treated as a string.

## 4.0 Files

* __absolute path__. A file system path that includes the root element (i.e., `/`, `C:`) and the
  directory list required to reach the target directory or file. Path segments are delimited by
  either a forward `/` slash (macOS/*nix) or a backwords slash `\` (Windows).

* __file object__. An object that provides a file-oriented application programming interface
  (API) to a either a text file, binary file (e.g., image file), or a buffered binary file. File
  objects include read and write methods for interacting with a file stored locally or remotely.

* __relative path__. A file system path defined in relation to the current working directory (cwd).

* __UTF-8__. [UTF-8](https://en.wikipedia.org/wiki/UTF-8) is a variable-width character encoding
  that uses one to four one-byte (8-bit) code units to represent individual characters. The encoding
  encompases the older US-ASCII character set as well nearly all Latin-script alphabets as well as
  IPA extensions, Greek, Cyrillic, Coptic, Armenian, Hebrew, Arabic, Syriac, Thaana, N'Ko alphabets
  and most Chinese, Japanese, and Korean characters. UTF-8 is the dominant encoding used on the Web.

## 5.0 Functions

* __built-in function__. A [function](https://docs.python.org/3/library/functions.html) defined by
  the Standard Library that is always available for use in your code. The `print()` function is an
  example of a built-in function.

* __argument__. A value passed to a function or method that corresponds to a parameter defined for
  the function or method.

* __caller__. The act of invoking or calling a function via an expression or statement.

* __docstring__. String literal that appears as the first statement in a function, class, or
  module. The docstring provides a terse description of an object's purpose, attributes, and
  behavior. The docstring is assigned to an object's __doc__ attribute and is available via
  introspection.

* __keyword argument__. Argument passed to a function or object method that is assigned a specified
  parameter name (i.e., `< keyword >=< argument >`). A keyword argument is not subject to positional
  ordering as is the case with an unnamed argument. Keyword arguments also tend to enhance code
  readability.

* __method__. A function defined by and _bound to_ a particular object. Dot notation (`.`) is
  employed to call an object method. For example the `str` type is provisioned with a number of
  methods including `str.lower()`, `str.split()`, and `str.strip()`.

* __parameter__. A named entity in a function or method definition that specifies an argument that
  the function or method can accept from a caller.

## 6.0 Operations

* __concatenation__. Joining one object value to another in order to create a new object. Combining
  two strings together (e.g., `greeting = "Hello " + "SI 506"`) to create a new string is an example
  of string concatenation.

* __formatted string literal (f-string)__. An [f-string](https://docs.python.org/3/reference/lexical_analysis.html#formatted-string-literals)
  provides an economical syntax for constructing a string literal based on some combination of
  alphanumeric characters, object references (i.e., variables), spaces, and escape sequences. A
  formatted string literal is prefixed with `f` or `F` as in `f"email = {uniqname}@umich.edu"`.

* __iterable packing__. Assigning items to an iterable such as list or tuple.

* __iterable unpacking__. Assigning list elements or tuple items to an equal number of variables in
  a single assignment. This feature of the language has now been extended to all _iterables_
  including lists and sets.

* __iteration__. Repetition of a computational procedure in order to generate a possible sequence of
  outcomes. Iterating over a `list` using a `for` loop is an example of iteration.

* __method chaining__. A programming technique that involves calling multiple object methods in a
  single statement.

* __slicing__. Accessing a subset of a sequence. A slice is created using the slice operator `[]`
  to define a `stop` index, and optionally, `start` and/or `step` indices, as in
  `some_sequence[1:10:2]` or by calling the built-in function
  [`slice()`](https://docs.python.org/3/library/functions.html#slice).

* __variable assignment__. Assigning a variable to an object (e.g. `uniqname = "arwhyte"`).
  A variable is nothing more than a name, label, or pointer to an object containing a value. It can
  be reassigned to another object at any time.
