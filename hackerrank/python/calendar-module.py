"""Calendar Module
HackerRank - Date and Time

Given a date as month, day and year, print the day of the week it fell on, in
capitals.

Approach: calendar.weekday gives the weekday number for the date and calendar.day_name
turns that number into the name, which is then upper-cased.
"""

import calendar

m, d, y = map(int, input().split())
print(calendar.day_name[calendar.weekday(y, m, d)].upper())
