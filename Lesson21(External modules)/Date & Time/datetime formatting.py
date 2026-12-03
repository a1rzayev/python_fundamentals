from datetime import datetime
 
now = datetime.now()

# %d - day
# %m - month
# %Y - year
# %H - hour
# %M - minute
# %S - seconds
formatted_date = now.strftime("%d/%m/%Y") # datetime to str

print(now)
print(formatted_date)


birthday = "12.05.2006"

birthday_date = datetime.strptime(birthday, "%d.%m.%Y")

print(birthday_date)