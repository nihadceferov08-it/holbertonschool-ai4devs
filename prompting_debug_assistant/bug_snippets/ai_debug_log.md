# AI Debug Log

## Bug 1 – bug1.py
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: `start_index` is calculated as `len(items) - n - 1`, which introduces an off-by-one error. It starts one index too early, returning `n + 1` elements when `n < len(items)`. When `n == len(items)`, `start_index` becomes `-1`, causing Python's `range(-1, len(items))` to access `items[-1]` first and produce incorrect output.

**Suggested Fix**: Change `start_index = len(items) - n - 1` to `start_index = max(0, len(items) - n)`.

**Alternative Fixes Tested**: Using Python slicing `return items[-n:]` directly.

**Result**: Both fixes work as expected.

---

## Bug 2 – bug2.py
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: Empty lists cause `ZeroDivisionError`, and non-numeric items such as `"90"` cause `TypeError`.

**Suggested Fix**: Guard against empty lists and validate element types before summing.

**Alternative Fixes Tested**: Converting numeric strings with `float()` inside a `try/except ValueError` block.

**Result**: Validation prevents runtime crashes safely.

---

## Bug 3 – bug3.js
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: The `if` condition uses assignment (`=`) instead of strict equality (`===`), mutating `user.role` to `"admin"`.

**Suggested Fix**: Change `user.role = "admin"` to `user.role === "admin"`.

**Alternative Fixes Tested**: None needed.

**Result**: Fix works as expected.

---

## Bug 4 – bug4.js
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: Missing closing parenthesis `)` in the `for` loop header causes a `SyntaxError`.

**Suggested Fix**: Add `)` after `i++`.

**Alternative Fixes Tested**: Using `.filter()` and `.map()`.

**Result**: Both fixes work as expected.

---

## Bug 5 – bug5.c
**Prompt Used**: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis**: `dest[9]` has no space for the null terminator `'\0'`, causing undefined behavior in `printf("%s", dest)`.

**Suggested Fix**: Use `char dest[10]` and set `dest[i] = '\0'` after the loop.

**Alternative Fixes Tested**: Using `strcpy(dest, source)` with a 10-byte buffer.

**Result**: Both fixes work as expected.
