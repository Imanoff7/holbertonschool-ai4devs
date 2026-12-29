#!/usr/bin/python3

def calculate_discount(price, discount):
    discount_amount = price * discount
    final_price = price + discount_amount
    return final_price


def main():
    price = 100
    discount = 0.20

    result = calculate_discount(price, discount)
    print("Original price:", price)
    print("Final price:", result)


main()
