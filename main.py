from tkinter import *
from functions import *

mainwindow = Tk()
mainwindow.geometry("400x100")
mainwindow.title("AnotherSimpleOrganizer by LOR3XITA")

icon = PhotoImage(file="AnotherSimpleOrganizer\ICON.png")
LightModeIcon = PhotoImage(file="AnotherSimpleOrganizer\LIGHTMODE.PNG")
DarkModeIcon = PhotoImage(file="AnotherSimpleOrganizer\DARKMODE.png")
mainwindow.iconphoto(True, icon)

DarkMode = False
directory = None

def set_directory():
    global directory
    directory = choosedirectory()


top_frame = Frame(mainwindow)
top_frame.pack(side="top", fill="x", padx=10, pady=10)

directoryfinder = Button(top_frame, text="Choose a directory", command=set_directory)
directoryfinder.pack(side="left", padx=5)

FolderCreatorButton = Button(top_frame, text="Create the folders", command=lambda: CreateFolders(directory))
FolderCreatorButton.pack(side="left", padx=5)

OrganizeButton = Button(top_frame, text="Organize the directory", command=lambda: organize(directory))
OrganizeButton.pack(side="left", padx=5)

def SwitchAppearance():
    global DarkMode
    DarkMode = not DarkMode
    FGcolor = "black" if DarkMode == False else "white"
    BGcolor = "black" if DarkMode == True else "white"
    AppearanceIcon = DarkModeIcon if DarkMode == False else LightModeIcon
    mainwindow.config(background=BGcolor)
    top_frame.config(background=BGcolor)
    directoryfinder.config(bg=BGcolor, fg=FGcolor)
    FolderCreatorButton.config(bg=BGcolor, fg=FGcolor)
    OrganizeButton.config(bg=BGcolor, fg=FGcolor)
    AppearanceButton.config(image=AppearanceIcon, bg=BGcolor)
    bottom_frame.config(background=BGcolor)

bottom_frame = Frame(mainwindow)
bottom_frame.pack(side="bottom", fill="x")

AppearanceButton = Button(bottom_frame, command=SwitchAppearance, image=DarkModeIcon, width=20, height=20)
AppearanceButton.pack(side="left", padx=5, pady=5)

mainwindow.mainloop()