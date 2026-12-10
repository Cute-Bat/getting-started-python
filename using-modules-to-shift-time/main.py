import datetime

current_time = datetime.datetime.now()
print(current_time.strftime("%m/%d/%y")) # gets month, day, and year in 00/00/00 format
print(current_time.strftime("%B %d, %Y")) # gets month, day, and year in January, 1, 2019 format
print(current_time.strftime("%B %d, %Y %I:%M %p")) # adds the current time onto the date