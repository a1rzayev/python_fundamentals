import re

text = """
Ali: +994501111111
Murad: +994502222222
Fuad: +994503333333
Nihad: +994504444444
"""

pattern = r"\+994\d{9}"
phones = re.findall(pattern, text)
print("Found phone numbers:")
for phone in phones:
    print(phone)