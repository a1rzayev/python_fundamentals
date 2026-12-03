import re


"""search() - searching part of text by template of regex"""

# id_card_template = "Name(4)Numbers(4)Surname(4)"
text = "Muradkhan has student ID which is MURA1234KHAN"
result = re.search(r"\w{4}\d{4}\w{4}", text)
if(result):
    print(result)
    print(result.group())



"""findall() - finding all occurencies in the text itself by a template"""

text2 = "Ali has 2 books, while Leyla has 5 books"
numbers = re.findall(r"\d+", text2)
print(numbers)



"""match() - checking the occurency at the start of the text"""

text3 = "Python is interesting"
result = re.match(r"Python", text)
print(result.group() if result else "Not found")



"""fullmatch() - checking the occurency to the whole text"""

student_id = "ID12345"
result = re.fullmatch(r"ID\d{5}", student_id)
print("Valid ID" if result else "Invalid ID")



"""sub() - replacing finding occurencies"""

text4 = "My phone number is 0701234567"
result = re.sub(r"\d", "*", text4)
print(result)