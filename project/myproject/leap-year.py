# in the gregorian calendar three conditions are used to identify leap years:
# the year can be evenly divided by 4, is a leap year, unless:
#the year can be evenly divided by 100, it is not a leap year, unless:
#the year is also evenly divisble by 400, then it is a leap year
#this means that in the gregorian calendar, the years 2000 and 2400 are leap years
#1900 21000 2200 2300 2500 are not leap years

def is_leap(year):
    leap = False

    if year % 400 == 0:
        leap = True
    elif year % 100 == 0:
        leap = False
    elif year % 4 == 0:
        leap = True

    return leap

year = int(input())
print(is_leap(year))

