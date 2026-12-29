# Bug Descriptions

## Bug 1 – bug1.py

**Intended Behavior:** Calculate and display the average of a list of numbers.

**Issue Type:** Syntax Error.

**Notes:** The print statement is missing a closing parenthesis, causing a SyntaxError and preventing the program from running.

## Bug 2 – bug2.py

**Intended Behavior:** Calculate the final price of a product after applying a discount.

**Issue Type:** Logical Error.

**Notes:** The program adds the discount amount to the original price instead of subtracting it. This produces an incorrect final price.

## Bug 3 – bug3.py

**Intended Behavior:** Find a user's age and display their age next year.

**Issue Type:** Runtime Exception.

**Notes:** If the requested username does not exist, the function returns None. Adding 1 to None causes a TypeError.

## Bug 4 – bug4.js

**Intended Behavior:** Print every element of an array in ascending index order.

**Issue Type:** Off-by-One Error.

**Notes:** The loop condition uses numbers.length - 1, which causes the last element of the array to be skipped.

## Bug 5 – bug5.c

**Intended Behavior:** Print all elements of an integer array.

**Issue Type:** Misuse of Data Types and sizeof.

**Notes:** The array parameter becomes a pointer when passed to the function. Using sizeof on this pointer does not calculate the original array length, resulting in an incorrect loop limit.
