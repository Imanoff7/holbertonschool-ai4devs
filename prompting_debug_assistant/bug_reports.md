# Structured Bug Reports

## Bug Report 1 – bug1.py

**File Name:** `bug1.py`

**Bug Summary:**

The program was designed to calculate and display the average of a list of numbers. However, it contained a syntax error that prevented Python from executing the code.

**Root Cause:**

The closing parenthesis was missing from the `print()` function. This caused Python to raise a `SyntaxError`.

**Resolution:**

- **AI Suggestion:** Add the missing closing parenthesis to the print statement.
- **Manual Fix:** Added an additional condition to handle an empty list and prevent division by zero.

**Lessons Learned:**

Syntax errors can prevent an entire program from running. Always check matching parentheses and test edge cases, such as empty lists.

---

## Bug Report 2 – bug2.py

**File Name:** `bug2.py`

**Bug Summary:**

The program calculated the final price after applying a discount. However, it increased the original price instead of reducing it.

**Root Cause:**

The program used the addition operator (`+`) instead of the subtraction operator (`-`) when calculating the final price.

**Resolution:**

- **AI Suggestion:** Replace the addition operation with subtraction.
- **Manual Fix:** Kept the calculation simple and tested it using a price of 100 and a discount of 20%.

**Lessons Learned:**

Logical errors do not always cause exceptions. A program can execute successfully and still produce incorrect results. Testing with known values helps identify these problems.

---

## Bug Report 3 – bug3.py

**File Name:** `bug3.py`

**Bug Summary:**

The program searched for a user's age and attempted to calculate their age next year. When the requested user did not exist, the program crashed.

**Root Cause:**

The function returned `None` when no matching username was found. The program then attempted to perform arithmetic using `None`, resulting in a `TypeError`.

**Resolution:**

- **AI Suggestion:** Check whether the returned age is `None` before performing arithmetic.
- **Manual Fix:** Added an `if/else` condition to display a clear message when the user is not found.

**Lessons Learned:**

Functions may return different types of values depending on their execution path. Always validate returned values before using them in calculations.

---

## Bug Report 4 – bug4.js

**File Name:** `bug4.js`

**Bug Summary:**

The JavaScript program was supposed to print every element of an array. However, it skipped the last element.

**Root Cause:**

The loop condition used `numbers.length - 1` instead of `numbers.length`. As a result, the final array element was never processed.

**Resolution:**

- **AI Suggestion:** Change the loop condition to `i < numbers.length`.
- **Manual Fix:** Tested the corrected loop with an array containing five elements and confirmed that all elements were printed.

**Lessons Learned:**

Off-by-one errors are common when working with loops and arrays. Remember that array indexes start at zero and the final valid index is `length - 1`.

---

## Bug Report 5 – bug5.c

**File Name:** `bug5.c`

**Bug Summary:**

The C program attempted to determine the number of elements in an array inside a function. However, it calculated an incorrect size.

**Root Cause:**

When an array is passed to a C function, the array parameter is treated as a pointer. Therefore, `sizeof(numbers)` inside the function returns the size of the pointer rather than the original array.

**Resolution:**

- **AI Suggestion:** Pass the array length as a separate function parameter.
- **Manual Fix:** Calculated the array length inside `main()` using `sizeof(numbers) / sizeof(numbers[0])` and passed the result to `print_numbers()`.

**Lessons Learned:**

Arrays and pointers behave differently in C. Understanding pointer behavior and the `sizeof` operator is essential when passing arrays to functions.

---

## Overall Conclusion

This project demonstrated how AI-assisted debugging can help identify, understand, and resolve common programming errors.

The five examples covered syntax errors, logical errors, runtime exceptions, off-by-one errors, and incorrect use of pointers and the `sizeof` operator.

AI provided useful explanations and suggested corrections. Manual changes and testing were also important to ensure that the solutions handled additional cases correctly.

The main lesson is that AI can accelerate debugging, but developers must understand, verify, and test every suggested solution before using it.
