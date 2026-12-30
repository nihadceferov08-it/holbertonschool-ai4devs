# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: Return the last `n` items of a list in their original order.  
**Issue Type**: Off-by-one error (loop logic).  
**Notes**: `start_index` is calculated as `len(items) - n - 1` instead of `len(items) - n`. When `n == len(items)`, it produces `-1` and returns incorrect results using negative indexing.

## Bug 2 – bug2.py
**Intended Behavior**: Safely calculate and return the arithmetic mean of a list of numeric scores.  
**Issue Type**: Runtime exception (`ZeroDivisionError` and `TypeError`).  
**Notes**: The function crashes with `ZeroDivisionError` when given an empty list and `TypeError` when the list contains non-numeric values such as strings.

## Bug 3 – bug3.js
**Intended Behavior**: Grant admin, editor, or denied access depending on the user's `role` property without mutating the user object.  
**Issue Type**: Logical error.  
**Notes**: The `if` condition uses the assignment operator (`=`) instead of strict equality (`===`), which overwrites `user.role` to `"admin"` and always grants admin access.

## Bug 4 – bug4.js
**Intended Behavior**: Filter an array of user objects and return an array containing only the names of active users.  
**Issue Type**: Syntax error.  
**Notes**: The `for` loop header is missing its closing parenthesis `)` before the opening curly brace `{`, preventing the script from parsing and running.

## Bug 5 – bug5.c
**Intended Behavior**: Copy the string `"Holberton"` into a destination character array and print it safely.  
**Issue Type**: Misuse of data types / C string handling.  
**Notes**: The destination buffer `dest[9]` lacks space for the null terminator (`'\0'`), and the loop does not append `'\0'`, leading to buffer issues and undefined behavior when printed with `%s`.
