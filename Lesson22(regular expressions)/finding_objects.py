import re

# find digit
text = "Order number: 12345"
result = re.findall(r"\d", text) # will find every occurencies of template in text
print(result)

# find numbers
text2 = "Order number: 12345, 67890"
result2 = re.findall(r"\d+", text2)
print(result2)

# find words
text3 = "Today was so cold"
result3 = re.findall(r"\w+", text3)
print(result3)

# check length of code
student_code = "ABC123"
if re.search(r"\d{3}", student_code):
    print("Three digits found")

