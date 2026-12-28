import sys 
import time


min_temp = None
max_temp = None

if len(sys.argv) == 2 :
    season= sys.argv[1]
    if season == "Spring" :
       min_temp = 8.0
       max_temp = 28.0
    elif season == "Summer" :
       min_temp = 18.0
       max_temp = 36.0
    elif season == "Autumn" or season == "Fall":
       min_temp = 10.0
       max_temp = 30.0
    elif season == "Winter" :
       min_temp = 2.0
       max_temp = 15.0
    else :
       print("Invalid season")
else :
   print("Expected exactly one argument")

start_temp = min_temp + 4
next_temp =start_temp


for i in range(9) :
   print(round(next_temp, 2))
   time.sleep(1)
   if i in range(3) :
      temp_change =(next_temp - min_temp) / 2
      next_temp -=temp_change
   elif i in range(3,6) :
      temp_change =(max_temp - next_temp) / 2
      next_temp +=temp_change
   elif i in range(6,9) :
      temp_change =(next_temp - start_temp) / 2
      next_temp -=temp_change
      
      
