#!/usr/bin/env python3

def famous_births(women):
    def find_year(e):
        return e["date_of_birth"]
    
    women_list = list(women.values())
    women_list.sort(key = find_year)
    for w in women_list:
        print(f"{w.get("name")} is a great scientist born in {w.get("date_of_birth")}.")


women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}

famous_births(women_scientists)
