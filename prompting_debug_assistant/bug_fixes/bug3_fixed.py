#!/usr/bin/python3

def get_user_age(users, username):
    for user in users:
        if user["name"] == username:
            return user["age"]

    return None


users = [
    {"name": "Ali", "age": 20},
    {"name": "John", "age": 25},
    {"name": "David", "age": 30}
]

username = "Michael"
age = get_user_age(users, username)

if age is None:
    print("User not found.")
else:
    print("User age:", age)
    print("Next year:", age + 1)
