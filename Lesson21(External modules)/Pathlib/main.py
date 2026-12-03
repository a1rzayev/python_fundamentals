from pathlib import Path # library to work on pathes based on templates

file_path = Path("menu.txt")
folder_path = Path("students")
print(file_path)



# check whether the path exists
print(file_path.exists())
print(file_path.is_file())
print(file_path.is_dir()) # dir(directory) - folder



# create a folder if there is no folder
# mkdir - make directory
folder_path.mkdir(exist_ok=True) # exist_ok(if folder exists, we wont create new and run into a issue)

print(folder_path.exists())
print(folder_path.is_file())
print(folder_path.is_dir())


