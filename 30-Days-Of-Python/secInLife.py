#This calculates how many second a person has lived

from datetime import datetime

print("")
print('='*50)
print(f"{'How many seconds have you been alive?':^50}")
print('='*50)
print("")

print('-'*50)
year_bd = int(input("Birth year: "))
month_bd = int(input("Birth month (1-12): "))

mon_dic = {
    1 : "January",
    2 : "February",
    3 : "March",
    4 : "April",
    5 : "May",
    6 : "June",
    7 : "July",
    8 : "August",
    9 : "September",
    10 : "October",
    11 : "November",
    12 : "December"
}

mon_txt = mon_dic[month_bd]

day_bd = int(input("Birth day: "))
day_suffix = "st" if day_bd in (1, 21, 31) else "nd" if day_bd in (2, 22) else "rd" if day_bd in (3, 23) else "th"

hour_bd = int(input("Birth hour (0-23): "))
hour_suffix = "pm" if hour_bd >= 12 else "am"
hour_12 = hour_bd - 12 if hour_bd > 12 else hour_bd

minute_bd = int(input("Birth minute: "))

def clear_lines(n):
  for _ in range(n):
    print("\033[1A\033[2K", end="")

clear_lines(5)
print(f"You were born on {day_bd}{day_suffix} {mon_txt} {year_bd} at {hour_12:02d}:{minute_bd:02d} {hour_suffix}.")

now = datetime.now()
year = now.year
month = now.month
day = now.day
hour = now.hour
minute = now.minute
second = now.second

#It is a leap year in these conditions:
#1. It is divisible by 4 (year % 4 == 0).
#2. Exception: If it is also divisible by 100 (year % 100 == 0), it is not a leap year.
#3. Exception to the exception: If it is also divisible by 400 (year % 400 == 0), it is a leap year.

def secInMonth(m, y):
    day_month = 0
    for i in range(1, m):
        day_month += 31 if i in (1, 3, 5, 7, 8, 10, 12) else 29 if i == 2 and ((y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)) else 28 if i == 2 else 30
    sec_month = day_month * 24 * 60 * 60
    return sec_month

def secInYear(y):
    sec_year = 0
    for i in range(1, y):
        sec_year += 366*24*60*60 if (i % 4 == 0 and i % 100 != 0) or (i % 400 == 0) else 365*24*60*60
    return sec_year

sec_year = secInYear(year)
sec_month = secInMonth(month, year)
sec_day = (day - 1) * 24 * 60 * 60
sec_hour = (hour) * 60 * 60
sec_minute = (minute) * 60

sec_year_bd = secInYear(year_bd)
sec_month_bd = secInMonth(month_bd, year_bd)
sec_day_bd = (day_bd - 1) * 24 * 60 * 60
sec_hour_bd = (hour_bd) * 60 * 60
sec_minute_bd = (minute_bd) * 60

sec_total = sec_year + sec_month + sec_day + sec_hour + sec_minute + second
sec_total_bd = sum([sec_year_bd, sec_month_bd, sec_day_bd, sec_hour_bd, sec_minute_bd])

sec_alive = sec_total - sec_total_bd

RED = "\033[91m"
RESET = "\033[0m"

print(f"You have been alive for {RED}{sec_alive}{RESET} seconds.")
print('-'*50)
print("")