#!/usr/bin/python3

def calculate_average(numbers):
    if not numbers:
        print("Cannot calculate average of an empty list.")
        return

    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)
    print("Average:", average)


numbers = [10, 20, 30, 40]
calculate_average(numbers)
