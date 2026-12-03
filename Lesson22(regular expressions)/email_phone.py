import re

phone = "+994501234567"
pattern = r"\+994\d{9}"

if re.fullmatch(pattern, phone):
    print("valid phone number")
else:
    print("invalid phone number")




email = "student@gmail.com"

# mail.ru

pattern_email = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
if re.fullmatch(pattern_email, email):
    print("Valid!")
else:
    print("Invalid!")
