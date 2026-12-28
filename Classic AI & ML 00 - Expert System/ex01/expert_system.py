import sys


indoor = None
if len(sys.argv) == 3:
    try :
         min_threshold = float(sys.argv[1])
         max_threshold = float(sys.argv[2])
    except ValueError :
        print("Error: Thresholds must be numbers")
        sys.exit(1)

    if min_threshold > max_threshold:
       print("Error: Invalid temperature thresholds")
       sys.exit(1)
    for line in sys.stdin:
        outside_temp = float(line)

        if indoor is None:
            indoor = outside_temp

        if indoor < min_threshold:
            mood = "heating"
            indoor += .5
        elif indoor > max_threshold:
            mood = "cooling"
            indoor -= .5
        else:
            mood = "nothing"
            differen_temp = indoor - outside_temp
            if differen_temp > 0 and abs(differen_temp) > .25:
                indoor -= .25
            elif differen_temp < 0 and abs(differen_temp) > .25:
                indoor += .25
            elif abs(differen_temp) <= 0.25:
                indoor = outside_temp

        print(f"{outside_temp} - {mood} - {indoor}")
else :
    print("Error: Expected two arguments")
    sys.exit(1)
