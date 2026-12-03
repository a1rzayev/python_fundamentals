from datetime import datetime, timedelta
from random import randint

today = datetime.now()
day = datetime(today.year, 12, randint(1, 31))

difference = day - today

print(difference.seconds / 3600 + difference.days * 24)