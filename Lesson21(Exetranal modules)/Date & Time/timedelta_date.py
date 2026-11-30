from datetime import date, timedelta


# adding
today = date.today()

deadline = today + timedelta(days = 9)

print(f"Today: {today}")
print(f"Deadline: {deadline}")



# substracting

exam_date = date(2026, 12, 20)
today = date.today()

days_left = (exam_date - today).days

print(f"{days_left} days left until exam")