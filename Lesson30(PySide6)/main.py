import sys # standart module(library) to work with system
from PySide6.QtWidgets import (
    QApplication, # controller of GUI(Graphical User Interface) application
    QWidget, # base class to create windows and elements of interface
    QLabel, # displaying text
    QVBoxLayout # arranger widgets vertically
)

"""Defining application settings(everything outside application window itself)"""
app = QApplication(sys.argv) # main application object
window = QWidget() # creating an empty window
window.setWindowTitle("Introduction to PySide6!!!") # title of window
window.resize(500, 400) # resizing window to some size(width, height) in pixels

"""Defining the content of the window"""
layout = QVBoxLayout() # to put elements in vertical row
title = QLabel("Welcome to the first lesson!") # creating a lable(static text)
name = QLabel("My name is Muradkhan") # creating a lable(static text)
age = QLabel("I am 16 years old") # creating a lable(static text)
country = QLabel("I am from Azerbaijan") # creating a lable(static text)
profession = QLabel("I am a student!") # creating a lable(static text)
languages = QLabel("Russian, English, Azerbaijani") # creating a lable(static text)
hobbies = QLabel("Cycling, Football, Running") # creating a lable(static text)
quote = QLabel("I dont know, anything just") # creating a lable(static text)

layout.addWidget(title) # assigning widget into the contents of layout
layout.addWidget(name) # assigning widget into the contents of layout
layout.addWidget(age) # assigning widget into the contents of layout
layout.addWidget(profession) # assigning widget into the contents of layout
layout.addWidget(country) # assigning widget into the contents of layout
layout.addWidget(languages) # assigning widget into the contents of layout
layout.addWidget(hobbies) # assigning widget into the contents of layout
layout.addWidget(quote) # assigning widget into the contents of layout

window.setLayout(layout) # defining layout to the window(to show the content)

window.show() # show the window

sys.exit(app.exec()) # starting event loop, waiting for user actions and processes application

