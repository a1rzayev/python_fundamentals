import re

text = "Student: Ali, Age: 17"
pattern = r"Student: (\w+), Age: (\d+)"
result = re.search(pattern, text)

if result:
    print(f"Name: {result.group(1)}")
    print(f"Age: {result.group(2)}")

phonebook = "Murad: +994..., Ali: +99450...."