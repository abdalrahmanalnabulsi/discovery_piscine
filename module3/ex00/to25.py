#!/usr/bin/env python3

num = int(input("Enter a number less than 25\n"))

if num < 25:
    for n in range(num,26):
        print(f"Inside the loop, my variable is {n}\n")
else:
    print("Error")

