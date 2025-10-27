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