from datetime import datetime, date
import time
# 1. Get the current day, month, year, hour, minute and timestamp from datetime module
print("="*61)
print(f"{'Time App':^61}")
print("="*61)

now = datetime.now()
print("1. Show current time")
print("-"*61)
print(f"Raw time: {now}")
print("-"*61)

# 2. Format the current date using this format: "%m/%d/%Y, %H:%M:%S")
print("2. Format current time")
print("-"*61)
now_format = now.strftime("%m/%d/%Y, %H:%M:%S")
print("Format: %m/%d/%Y, %H:%M:%S")
print(f"Formated: {now_format}")
print("-"*61)

# 3. Change today's time string to datetime.
print("3. Change time string to time")
print("-"*61)
time_str = now.strftime("%d %B, %Y")
print(f"Time string: {time_str} {type(time_str)}")
time_obj = datetime.strptime(time_str, "%d %B, %Y")
print(f"Datetime: {time_obj} {type(time_obj)}")
print("-"*61)

# 4. Calculate the time difference between now and new year.
print("4. Countdown to new year")
print("-"*61)
nextY = now.year + 1

today = datetime(year=now.year, month=now.month, day=now.day, hour=now.hour, minute=now.minute)
newYear = datetime(year=nextY, month=1, day=1, hour=0, minute=0)

diff = newYear - today
print(f"{diff.days} days, {diff.seconds//3600} hours and {(diff.seconds % 3600) // 60} minutes remaining until {nextY}")
print("-"*61)

# 5. Calculate the time difference between 1 July 1997 and now.
print("5. Subtract 1 July 1997 from today")
print("-"*61)

today_date =  date(year=now.year, month=now.month, day=now.day)
handover = date(year=1997, month=7, day=1)

diff1 = (today_date - handover).days

print(f"{diff1} days")
print("-"*61)

# 6. sample message app
print("6. Prototype a messenger")
print("-"*61)

msg = input("Type a message: ")
if len(msg) > 14:
    msg = msg[:14] + "..."

now_format = datetime.now().strftime("%b %d, %Y")
print(f"{('-'*14):^61}")
print(f"{now_format:^61}")
print(f"{('-'*14):^61}")

print(f"{('-'*22 + ' '):>61}")
msgBox = '|' + f'{("You: " + msg):>22}' + '|'

print(f"{(msgBox):>61}")
now = datetime.now().strftime("%I:%M:%S %p")

timeBox = '|' + f'{(now):>22}' + '|'

print(f"{(timeBox):>61}")

print(f"{('-'*22 + ' '):>61}")

print()
time.sleep(2)

print(" "+"-"*22)
print("|Easton: Hi! Great job!|")

now = datetime.now().strftime("%I:%M:%S %p")

print(f"|{(now):<22}|")
print(" "+"-"*22)

print()
print("-"*61)
print()
