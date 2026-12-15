#!/usr/bin/env python3


import sys

count=0

for i in range(1,len(sys.argv)):
    for t in range(len(sys.argv[i])):
        if sys.argv[i][t]=='z':
            count+=1

if len(sys.argv)==2 and count>0:
    for i in range(count):
        print('z',end="")
    print()
else:
    print("none")
