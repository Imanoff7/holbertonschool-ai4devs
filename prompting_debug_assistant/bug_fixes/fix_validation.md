# Fix Validation Report

## Bug 1 – bug1_fixed.py

**Issue:** Missing closing parenthesis in the print statement.

**Fix Applied:** Added the missing parenthesis and included a check for an empty list.

**Test Case 1:**
- **Input:** `[10, 20, 30, 40]`
- **Expected Output:** `Average: 25.0`
- **Actual Output:** `Average: 25.0`
- **Result:** PASS

**Test Case 2:**
- **Input:** `[]`
- **Expected Output:** `Cannot calculate average of an empty list.`
- **Actual Output:** `Cannot calculate average of an empty list.`
- **Result:** PASS

---

## Bug 2 – bug2_fixed.py

**Issue:** The discount amount was added instead of subtracted.

**Fix Applied:** Changed the addition operator to subtraction.

**Test Case:**
- **Input:** Price = 100, Discount = 20%
- **Expected Output:** `Final price: 80.0`
- **Actual Output:** `Final price: 80.0`
- **Result:** PASS

---

## Bug 3 – bug3_fixed.py

**Issue:** Adding 1 to None caused a TypeError when the username was not found.

**Fix Applied:** Added a condition to check whether the returned age is None.

**Test Case 1:**
- **Input:** Username = Michael
- **Expected Output:** `User not found.`
- **Actual Output:** `User not found.`
- **Result:** PASS

**Test Case 2:**
- **Input:** Username = Ali
- **Expected Output:** `User age: 20` and `Next year: 21`
- **Actual Output:** `User age: 20` and `Next year: 21`
- **Result:** PASS

---

## Bug 4 – bug4_fixed.js

**Issue:** The loop skipped the last array element because of an incorrect loop condition.

**Fix Applied:** Changed the condition from `i < numbers.length - 1` to `i < numbers.length`.

**Test Case:**
- **Input:** `[10, 20, 30, 40, 50]`
- **Expected Output:** All five numbers printed in order.
- **Actual Output:** All five numbers printed in order, including 50.
- **Result:** PASS

---

## Bug 5 – bug5_fixed.c

**Issue:** The sizeof operator returned the size of the pointer instead of the original array.

**Fix Applied:** Calculated the array length in main() and passed it to the function as a separate parameter.

**Test Case:**
- **Input:** `{10, 20, 30, 40, 50}`
- **Expected Output:** All five numbers printed in order.
- **Actual Output:** All five numbers printed in order.
- **Result:** PASS

---

## Conclusion

All five code snippets were corrected by addressing their root causes.

The validation process covered syntax errors, logical errors, runtime exceptions, off-by-one errors, and incorrect use of sizeof in C.

The corrected implementations are designed to produce the expected results for the documented test cases.
