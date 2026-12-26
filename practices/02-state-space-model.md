# 02 - State-Space Model: Advanced Python

> Summary of exercise sheet 02 of Principles of Artificial Intelligence. Not official material.

## What the sheet is about
The second Python sheet covers the tools needed to code search problems: functions as values, generators (used later to stream search steps to a GUI), recursion, closures, classes for problem states, exceptions and files. One exercise asks for a class that stores an 8-queens state - the first state-space model of the course.

## Functions are objects
> **Rule.** `def` is an assignment: it binds a function object to a name at run time. Functions can be stored in lists or dicts, passed around and called later.

- Parameters can be positional, keyword (`f(y=2, x=1)`) or have defaults (`def f(x, y=3)`); parameters without a default must be supplied.
- Returning `a, b` returns a tuple.
- Arguments are passed as references: an in-place change such as `lst += [1]` inside a function is visible to the caller, rebinding is not.
- `lambda x, y: x + y` is a one-expression anonymous function; `map(f, it)` applies `f` to every item.

> **Pitfall.** A mutable argument changed in place changes the caller's object. Copy it first if the caller must not see the change.

## Generators
> **Definition.** A generator yields values lazily. A generator expression `(x*x for x in it)` or a function containing `yield` pauses after each value and resumes on `next()`.

- Once exhausted it raises `StopIteration` and a second loop over it produces nothing.
- `yield from g` forwards every value of another generator - the clean way to write recursive generators.

> **Example.** With the function below, `list(countdown(3))` gives `[3, 2, 1]`.

```
def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

## Recursion, nested functions, closures
- Recursion needs a base case and a step that moves toward it ($n! = n \cdot (n-1)!$, $0! = 1$).
- For nested lists, test `isinstance(x, list)`: recurse into lists, treat everything else as a leaf.
- An inner function may modify a variable of the outer function after declaring it `nonlocal`.
- A **closure** is an inner function returned from the outer one; it remembers the outer variables (e.g. `make_adder(10)` returns a function that adds 10).

## Classes
- `__init__` sets instance attributes on `self`; attributes defined in the class body are shared by all instances (class attributes, e.g. a counter of created objects).
- Inheritance: a subclass overrides methods; method lookup walks up the hierarchy, so a subclass without its own method uses the parent's.
- Classes are objects too: a list of classes can be looped over and each one instantiated.
- Dunder methods customise syntax: `__getitem__` makes `obj[i, j]` work, `__repr__` controls printing, `__call__` makes an instance callable like a function.

## Exceptions and files
- `try / except KeyError / finally`: `except` handles the named error, `finally` always runs.
- `raise` throws an exception; it unwinds the call stack until some `try` catches it.
- `with open(path) as f:` closes the file automatically, even if an error occurs.

## The exercises and how to solve them
1. **Reverse a list.** Build the result by prepending each element, or use `deque.appendleft` (fast at the front), or simply `lst[::-1]`.
2. **Translate words.** Function taking a word list, a translation dict and a keyword flag `reverse=False`; look each word up in a list comprehension, reversing the order of the words first when the flag is set.
3. **Dict of lambdas.** Map operation names to lambdas (`'add'`, `'sub'`, `'mul'`) and call `ops[name](a, b)`.
4. **Filter single alphabetic words.** Generator expression keeping strings where `s.isalpha()` holds (a space already makes `isalpha` false).
5. **Text from a bigram model.** The model is a dict: word $\to$ {next word: probability}. Start at a word, `yield` it, draw the next one with `random.choices(words, weights)[0]` (the call returns a list), stop at `STOP`.
6. **Sum a nested list recursively.** Leaf: return the number; list: return the sum of recursive calls.
7. **Flatten a nested list** twice: with a nested helper that appends to an outer list, and with a recursive generator using `yield from`.
8. **"Have I seen this number?"** A factory creating a private `set` and returning a closure that checks membership, then adds the number. Each factory call gets its own memory.
9. **Animal hierarchy.** Add a `Pet` subclass with `Cat` and `Dog` overriding `make_sound`; instantiate from a list of classes.
10. **8-queens state class.** Store one column (or row) index per queen, e.g. a list of 8 ints, plus a method that checks two queens for conflicts.
11. **Three different exceptions** and a **CSV matrix class** that parses float rows and supports `obj[i, j]` through `__getitem__`.

> **Example (bigram).** Model: `start` $\to$ {`hi`: 1.0}, `hi` $\to$ {`there`: 0.5, `STOP`: 0.5}, `there` $\to$ {`STOP`: 1.0}. A run yields `start, hi` and then, with probability 1/2, `there` before stopping.

> **Rule (queens conflict).** Queens at $(r_1,c_1)$ and $(r_2,c_2)$ attack each other if $r_1=r_2$, $c_1=c_2$ or $|r_1-r_2| = |c_1-c_2|$.

## Methods
- Higher-order functions: store functions in containers, pass and call them.
- Keyword arguments with defaults for optional behaviour.
- Weighted random choice to sample from a probability table.
- Recursion with an `isinstance` leaf test; `yield from` for recursive generators.
- Closures with `nonlocal` or a captured mutable object for private state.
- Subclassing and overriding; dunder methods for indexing and calling.
- `try/except/finally` and `with` for safe error and file handling.
