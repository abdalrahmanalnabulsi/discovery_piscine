#!/usr/bin/env python3


import sys


def shrink(text):
    for i in range(8):
        print(text[i],end="")
    print()

def enlarge(text):
    num_z=8-len(text)
    print(text + num_z*"Z")

if len(sys.argv)>1:
    for i in range(1,len(sys.argv)):
        if len(sys.argv[i])>8:
            shrink(sys.argv[i])
        elif len(sys.argv[i])<8:
            enlarge(sys.argv[i])
        else:
            print(sys.argv[i])
else:
    print("none")


