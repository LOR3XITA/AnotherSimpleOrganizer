import os
import shutil
from tkinter import filedialog
from tkinter import messagebox
from tkinter import PhotoImage

FileExtensions = {".pdf" : "Documents",
                  ".txt" : "Documents",
                  ".docx" : "Documents",
                  ".ppt" : "Documents",
                  ".pptx" : "Documents",
                  ".zip" : "Archives",
                  ".7z" : "Archives",
                  ".rar" : "Archives",
                  ".mp4" : "Videos",
                  ".mkv" : "Videos",
                  ".avi" : "Videos",
                  ".amv" : "Videos",
                  ".m4a" : "Sounds",
                  ".mp3" : "Sounds",
                  ".ogg" : "Sounds",
                  ".jpeg" : "Images",
                  ".jpg" : "Images",
                  ".png" : "Images",
                  ".exe" : "Executables"
                  }

def CreateFolders(BaseDirectory):
    
    if not BaseDirectory:
        messagebox.showerror("Error", "Select a directory first!")
        return
    
    FoldersToCreate = set(FileExtensions.values())
    
    for folder in FoldersToCreate:
        path = os.path.join(BaseDirectory, folder)

        if not os.path.exists(path):
            os.mkdir(path)
            print(path + " folder created successfully")
    
    messagebox.showinfo("Done", "Folders created successfully!")


def choosedirectory():
    return filedialog.askdirectory()


def organize(location):

    if not location:
        messagebox.showerror("Error", "Select a directory first!")
        return

    for FileName in os.listdir(location):
        FullPath = os.path.join(location, FileName)
        
        if os.path.isdir(FullPath):
            continue

        extension = os.path.splitext(FileName)[1]

        if extension in FileExtensions:
            DestinationFolder = os.path.join(location, FileExtensions[extension])
            DestinationPath = os.path.join(DestinationFolder, FileName)
            shutil.move(FullPath, DestinationPath)
            print(FullPath, " moved to ", DestinationFolder, " successfully")
        else:
            messagebox.showwarning("Warning", f"Unknown extension: {FullPath}\nAdd the extension to organize.py")

script_dir = os.path.dirname(os.path.abspath(__file__))

