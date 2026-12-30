# Fix Validation Report

## Bug 1 – bug1_fixed.py
- **Input**: `[10, 20, 30, 40, 50]`, `n=2`; `[10, 20, 30, 40, 50]`, `n=5`; `[10, 20, 30, 40, 50]`, `n=0`
- **Expected Output**: `[40, 50]`, `[10, 20, 30, 40, 50]`, `[]`
- **Actual Output**: `[40, 50]`, `[10, 20, 30, 40, 50]`, `[]` ✅

## Bug 2 – bug2_fixed.py
- **Input**: `[80, 90, 100]`, `[]`, `[80, "90", 100]`
- **Expected Output**: `90.0`, `0`, `TypeError`
- **Actual Output**: `90.0`, `0`, `TypeError` ✅

## Bug 3 – bug3_fixed.js
- **Input**: `{ name: "Ali", role: "guest" }`
- **Expected Output**: `"Access denied"`, role stays `"guest"`
- **Actual Output**: `"Access denied"`, role stays `"guest"` ✅

## Bug 4 – bug4_fixed.js
- **Input**: `[{ name: "Nihad", isActive: true }, { name: "Sara", isActive: false }, { name: "Murad", isActive: true }]`
- **Expected Output**: `["Nihad", "Murad"]`
- **Actual Output**: `["Nihad", "Murad"]` ✅

## Bug 5 – bug5_fixed.c
- **Input**: `"Holberton"`
- **Expected Output**: `Copied string: Holberton`
- **Actual Output**: `Copied string: Holberton` ✅
