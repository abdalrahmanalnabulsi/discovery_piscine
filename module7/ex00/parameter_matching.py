#!/usr/bin/env python3

import sys

text=input("What was the parameter?")

if len(sys.argv)==2:
    if sys.argv[1]==text:
        print("Good job!")
    else:
        print("Nope, sorry...")
else:
    print("none")
