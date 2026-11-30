from pathlib import Path

file_path = Path("menu.txt")

content = file_path.read_text(encoding="utf-8") # utf-8 - unicode

print(content)

# 256 sym - ascii, 65536 sym - unicode
# Ə = ?