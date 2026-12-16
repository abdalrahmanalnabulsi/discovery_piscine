#!/usr/bin/env python3

import sys

def downcase_it(text):
    if len(text)>1:
        for i in range(1,len(text)):
            print(text[i].lower())
    else:
        print("none")


downcase_it(sys.argv)

