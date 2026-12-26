# 01 - Introduction: Python Basics

> Summary of exercise sheet 01 of Principles of Artificial Intelligence. Not official material.

## What the sheet is about
A warm-up in Jupyter and core Python, because every later search and learning exercise is written in Python. The sheet walks through types, sequences, control flow, comprehensions, sets and dictionaries, with a small exercise after each block.

## Notebook workflow
A notebook mixes Markdown cells and code cells; a kernel runs the code cells and keeps variables alive between them.

| Key (command mode) | Effect |
|---|---|
| Shift+Enter | run cell, move to next |
| Alt+Enter | run cell, insert a new one below |
| a / b | new cell above / below |
| x | delete cell |
| Enter / Esc | edit mode / command mode |
| Shift+Tab (editing) | show help for the name under the cursor |

## Names, objects and types
> **Definition (dynamic typing).** A type belongs to the object, not to the name. `a = 3` binds the name `a` to an int; later `a = 4.2` simply rebinds it.

> **Rule (strong typing).** Python does not silently convert between unrelated types: `'x' + 1` raises a `TypeError`.

## Sequences
- `str` and `tuple` are immutable; `list` is mutable and may mix types.
- A tuple is created by the comma, so `a, b = 1, 2` is tuple packing and unpacking.
- Indexing starts at 0; negative indices count from the end (`s[-1]` is the last item).
- Slicing `s[i:j]` takes items from `i` up to but not including `j`; `s[:k] + s[k:]` rebuilds `s`.
- `len`, `append`, `pop()` (last) and `pop(0)` (first). For frequent removal from the front use `collections.deque`.

> **Example.** `s = 'python'`: `s[1:4]` is `'yth'`, `s[-2]` is `'o'`, `s[:2] + s[2:]` is `'python'`.

## Operators and control flow
- `/` is true division, `//` floor division, `%` remainder.
- Comparisons can be chained: `1 < x < 5` means `1 < x and x < 5`.
- `if / elif / else`, `for x in iterable`, `while cond`.
- `break` leaves a loop; `continue` jumps to the next iteration.
- A loop's `else` block runs only if the loop finished **without** `break` - handy for "not found" messages.
- `enumerate(seq)` yields `(index, item)` pairs, so no manual counter is needed.

> **Example (search with for-else).** Loop `for i, x in enumerate(data)`, stop with `break` when `x == target`; the loop's `else` branch prints "not found".

## Comprehensions and generators
> **Notation.** `[f(x) for x in it if cond(x)]` builds a list; `{...}` builds a set; `{k: v for ...}` builds a dict; `(...)` builds a lazy generator.

A generator expression produces values one at a time, so `sum(x for x in nums if x % 2 == 0)` adds even numbers without creating an intermediate list.

## Sets and dictionaries
- A set stores unique elements; `add` ignores duplicates; `in` is a fast membership test. `set(lst)` removes duplicates.
- A dict maps keys to values. Assigning `d[k] = v` creates or overwrites; reading a missing key raises `KeyError`.
- Iterate keys with `for k in d`, pairs with `for k, v in d.items()`.

> **Pitfall.** Reading `d['missing']` crashes; use `k in d` or `d.get(k, default)` when the key may be absent.

## The exercises and how to solve them
1. **Sum of even numbers.** Loop with an accumulator and a `% 2 == 0` test, or one line: `sum(x for x in nums if x % 2 == 0)`.
2. **Collect the even numbers.** Append inside a loop, or a list comprehension with a filter.
3. **FizzBuzz.** Test divisibility by 15 *first*, then 3, then 5, otherwise print the number. Checking 3 before 15 would never reach the combined case.
4. **Largest even number.** Keep a flag "seen any even yet?" plus the current best; update when a larger even value appears. Report separately if none exists. Shorter: `max((x for x in nums if x % 2 == 0), default=None)`.
5. **Strings of length 3.** Comprehension filter on `len(s) == 3`.
6. **Sum of unique elements.** Turn the list into a set first, then sum: `sum(set(nums))`.
7. **Invert a dictionary.** Swap pairs in a dict comprehension: `{v: k for k, v in d.items()}` (only safe when values are unique).

> **Example.** For `nums = [7, 2, 9, 4, 4]`: evens are `[2, 4, 4]`, their sum is 10, the largest even is 4, and the sum of unique elements is $7+2+9+4 = 22$.

## Methods
- Accumulator loop: initialise, update per element, read result after the loop.
- Filtering with a comprehension or generator expression.
- Ordered `if/elif` chain, most specific condition first.
- Flag-plus-best pattern for "maximum with a condition".
- Set conversion for deduplication.
- Dict comprehension to swap keys and values.
