#!/usr/bin/env python3


import sys 

array=[]

if len(sys.argv)==3:
    for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
        array.append(i)
    print(array)
else:
    print("none")
