import re

phone = "+994501234567"

if( phone.startswith("+994") and len(phone) == 13):
    print("Valid phone number")


if(re.fullmatch(r"\+994\d{9}", phone)):
    print("Great phone number")