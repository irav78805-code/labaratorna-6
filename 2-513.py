days = {
    "Sunday": 0,
    "Monday": 1,
    "Tuesday": 2,
    "Wednesday": 3,
    "Thursday": 4,
    "Friday": 5,
    "Saturday": 6
}

n = int(input("Enter day number (0-6): "))
for day, num in days.items():
    if num == n:
        print(day)
        break
