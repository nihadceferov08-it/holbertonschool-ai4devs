# Bug Reports

## Bug Report – bug1.py
- **File**: `bug_snippets/bug1.py` -> `bug_fixes/bug1_fixed.py`
- **Summary**: Off-by-one error in loop start index calculation.
- **Root Cause**: `start_index` was computed as `len(items) - n - 1`, starting one element too early and producing `-1` when `n == len(items)`.
- **Resolution**: AI suggested using `max(0, len(items) - n)`. Manually added an early guard (`if n <= 0 or not items: return []`) and assertion tests.
- **Lesson Learned**: Always test boundary cases such as `n == 0`, `n == len(items)`, and empty lists.

## Bug Report – bug2.py
- **File**: `bug_snippets/bug2.py` -> `bug_fixes/bug2_fixed.py`
- **Summary**: Unhandled `ZeroDivisionError` and `TypeError` during average calculation.
- **Root Cause**: Dividing by `len(scores)` without checking for an empty list, and summing elements without validating numeric types.
- **Resolution**: AI suggested empty-list and type checks. Manually excluded `bool` values (`isinstance(score, bool)`) since `bool` subclasses `int` in Python.
- **Lesson Learned**: Validate inputs and edge-case types before performing arithmetic.

## Bug Report – bug3.js
- **File**: `bug_snippets/bug3.js` -> `bug_fixes/bug3_fixed.js`
- **Summary**: Logical error and unintended object mutation in role check.
- **Root Cause**: Used assignment (`=`) instead of strict equality (`===`) inside `if (user.role = "admin")`.
- **Resolution**: AI-suggested fix replaced `=` with `===`; verified that `guestUser.role` remains unchanged.
- **Lesson Learned**: Enable linter rules that flag assignments inside conditional expressions.

## Bug Report – bug4.js
- **File**: `bug_snippets/bug4.js` -> `bug_fixes/bug4_fixed.js`
- **Summary**: Syntax error in `for` loop header.
- **Root Cause**: Missing closing parenthesis `)` before `{` in `for (let i = 0; i < users.length; i++ {`.
- **Resolution**: AI-suggested fix restored `)`; verified output with `node`.
- **Lesson Learned**: Run syntax checks/linters early to catch missing delimiters immediately.

## Bug Report – bug5.c
- **File**: `bug_snippets/bug5.c` -> `bug_fixes/bug5_fixed.c`
- **Summary**: Buffer sizing and missing null terminator in C string copy.
- **Root Cause**: `dest[9]` could not hold `"Holberton"` plus `'\0'`, and no terminator was written after the copy loop.
- **Resolution**: AI suggested a 10-byte buffer and `dest[i] = '\0'`. Manually used `char dest[sizeof(source)]` and compiled with `-Wall -Wextra -Werror`.
- **Lesson Learned**: Always account for `'\0'` in C buffers and compile with strict warnings enabled.
