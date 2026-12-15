#!/usr/bin/env python3

import sys

if len(sys.argv)>1:
    for i in range(1,len(sys.argv)):
        if sys.argv[i].find("ism")==-1:
            print(sys.argv[i]+"ism")
        else:
            continue
else:
    print("none")
