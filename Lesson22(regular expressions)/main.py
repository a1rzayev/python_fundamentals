import re # library for regular expressions

# civilian_template = "00-XX-000"
# military_template = "0H000-0"
# diplomacy_template = "00D00000"

# phone_number = "+994-(050)-000-00-00"

text = "My email is asifrzayev2006@gmail.com"
text2 = "My ig username is @a._.rzayev"

# if "@" in text2:
#     print("Email contains \"@\"")

result = re.search("email", text)
print(result)
