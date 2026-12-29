# AI Debug Log

## Bug 1 – bug1.py

**Prompt Used:**

"This code throws a syntax error. Can you identify and explain the issue and how to fix it?"

**AI Diagnosis:**

The code contains a syntax error because the `print()` function is missing a closing parenthesis. Python expects every opening parenthesis to have a matching closing parenthesis.

**Suggested Fix:**

Change:

```python
print("Average:", average
```

To:

```python
print("Average:", average)
```

**Alternative Fixes Tested:** None.

**Result:** The suggested fix should resolve the SyntaxError. Execution still needs to be tested.

---

## Bug 2 – bug2.py

**Prompt Used:**

"This code calculates a discount incorrectly. Can you identify the logical error and explain how to fix it?"

**AI Diagnosis:**

The program adds the discount amount to the original price instead of subtracting it. This causes the final price to increase instead of decrease.

**Suggested Fix:**

Change:

```python
final_price = price + discount_amount
```

To:

```python
final_price = price - discount_amount
```

**Alternative Fixes Tested:** None.

**Result:** The correction should calculate the discounted price correctly. Execution still needs to be tested.

---

## Bug 3 – bug3.py

**Prompt Used:**

"This Python code causes a runtime exception when a username does not exist. Can you explain the cause and suggest a fix?"

**AI Diagnosis:**

The function `get_user_age()` returns `None` when the requested user cannot be found. The program then tries to add `1` to `None`, which causes a `TypeError`.

**Suggested Fix:**

Check whether the returned age is `None` before performing arithmetic.

```python
if age is None:
    print("User not found.")
else:
    print("User age:", age)
    print("Next year:", age + 1)
```

**Alternative Fixes Tested:** None.

**Result:** The suggested fix should prevent the TypeError and display a message when the user does not exist. Execution still needs to be tested.

---

## Bug 4 – bug4.js

**Prompt Used:**

"This JavaScript code does not print all elements of an array. Can you identify the problem and explain how to fix it?"

**AI Diagnosis:**

The loop condition uses `numbers.length - 1`. This causes the loop to stop before reaching the last array element.

This is an off-by-one error.

**Suggested Fix:**

Change:

```javascript
for (let i = 0; i < numbers.length - 1; i++) {
```

To:

```javascript
for (let i = 0; i < numbers.length; i++) {
```

**Alternative Fixes Tested:** None.

**Result:** The correction should allow the loop to print every element, including the last one. Execution still needs to be tested.

---

## Bug 5 – bug5.c

**Prompt Used:**

"This C program does not correctly determine the number of elements in an array. Can you explain the issue with sizeof and suggest a solution?"

**AI Diagnosis:**

When an array is passed to a function in C, the array parameter behaves like a pointer. Therefore, `sizeof(numbers)` inside the function returns the size of the pointer, not the size of the original array.

This causes the program to calculate an incorrect number of elements.

**Suggested Fix:**

Pass the array length as a separate function parameter.

```c
#include <stdio.h>

void print_numbers(int numbers[], int size)
{
    printf("Numbers in array:\n");

    for (int i = 0; i < size; i++)
    {
        printf("%d\n", numbers[i]);
    }
}

int main(void)
{
    int numbers[] = {10, 20, 30, 40, 50};
    int size = sizeof(numbers) / sizeof(numbers[0]);

    print_numbers(numbers, size);

    return 0;
}
```

**Alternative Fixes Tested:** None.

**Result:** This approach correctly calculates the array length in `main()` and passes it to the function. Execution still needs to be tested.

---

## Conclusion

AI assistance helped identify five different categories of programming errors:

1. Syntax Error
2. Logical Error
3. Runtime Exception
4. Off-by-One Error
5. Misuse of Data Types and `sizeof`

The suggested solutions explain the root causes and provide ways to correct the problems. Each correction must be executed and tested to confirm that it works as expected.
