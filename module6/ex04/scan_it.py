#!/usr/bin/env python3

import sys
import re

if len(sys.argv)==3 and sys.argv[1]  in sys.argv[2] :
    print(len(re.findall(sys.argv[1],sys.argv[2])))
else:
    print("none")
