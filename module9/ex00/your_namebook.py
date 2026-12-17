#!/usr/bin/env python3

def array_of_names(full_name):
    name_list=[]
    for key, value in full_name.items():
        name_list.append(key.capitalize()+" "+value.capitalize())
    return name_list

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))
