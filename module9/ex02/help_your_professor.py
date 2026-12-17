#!/usr/bin/env python3

def average(class_n):
    scores_list=list(class_n.values())
    sum_scores=0
    for i in range(len(scores_list)):
        sum_scores+=int(scores_list[i])
    return(sum_scores/len(scores_list))


class_3B = {
"marine": 18,
"jean": 15,
"coline": 8,
"luc": 9
}
class_3C = {
"quentin": 17,
"julie": 15,
"marc": 8,
"stephanie": 13
}
print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")
