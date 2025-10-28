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
    for file in file_path.iterdir():
        if file.is_file():
            file_ext=file.suffix.lower()
            # print(file_ext)
            moved=False

            for category, extension in file_types.items():
                if file_ext in extension:
                    category_folder=file_path/category
                    category_folder.mkdir(exist_ok=True)
                    st.move(str(file),str(category_folder/file.name))
                    moved=True
                    break
            
            if not moved:
                other_folder=file_path/"others"
                other_folder.mkdir(exist_ok=True)
                st.move(str(file),str(other_folder/file.name))

        


if __name__=="__main__":
    organize_file(source)
