from pathlib import Path

file_path = Path("menu.txt")

file_path.write_text(
    "Xengel\nPizza\nBurger\nSoup",
    encoding="utf-8"
)