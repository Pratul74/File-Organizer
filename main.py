import os
import shutil as st
from pathlib import Path

source=Path(r"C:\Users\pratu\Downloads")

file_types={
    "Images":[".jpg",".png",".gif",".bmp"],
    "Videos":[".mp4",".mov",".avi",".mkv"],
    "Documents":[".pdf",".docx",".txt",".pptx",".xlsx"],
    "Music":[".mp3",".wav"],
    "Archives":[".zip",".rar",".7z"],
    "Programs":[".exe",".msi"]}


def organize_file(file_path):

    #Iterate over files of the given file directory
    for file in file_path.iterdir():

        #Check if the file is valid
        if file.is_file():

            #get the file extension in lowercase
            file_ext=file.suffix.lower()

            #Initializing moved as False since the file is not moved yet
            moved=False

            #Iterate the file_types dictionary to get the category and respective extension
            for category, extension in file_types.items():
                #Check if the file extension is valid or in the category extension or not
                if file_ext in extension:

                    #Initializing a category folder string(note: directory is not created yet)
                    category_folder=file_path/category

                    #Now creating a directory of category_folder name
                    category_folder.mkdir(exist_ok=True)

                    #Move the file to their category folder
                    st.move(str(file),str(category_folder/file.name))

                    #Change the moved variable to True indicating file is successfully moved
                    moved=True

                    #Break from the loop and go to next file in the directory
                    break
            
            #If moved is still false that means file's extension doesnot come in category extension
            if not moved:

                #Initializing a other_folder name
                other_folder=file_path/"others"

                #Creating the directory in the folder_path
                other_folder.mkdir(exist_ok=True)

                #Move the other file to this other directory
                st.move(str(file),str(other_folder/file.name))

        


if __name__=="__main__":
    #Calling the function
    organize_file(source)
