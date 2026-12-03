from pathlib import Path
import shutil

base_dr=Path.home()/"Downloads"
target_dr=base_dr/"sorted"
File_Catagories={
    "image":[".jpg",".jpeg",".png",".gif",".bmp",".tiff",".svg",".webp"],
    "documents":[".pdf",".doc",".docx",".txt",".xls",".xlsx",".ppt",".pptx"],
    "videos":[".mp4",".mkv",".avi",".mov",".wmw"],
    "audio":[".mp3",".wav",".aac",".flac",".ogg"],
    "archive":[".zip",".rar",".tar",".gz",".7z"]
}
def create_catagory_directions():
    for catagories,_ in File_Catagories.items():
        (target_dr/catagories).mkdir(parents=True,exist_ok=True)

def search_and_catagories():
    for file in base_dr.rglob("*"):
        for catagries,extensions in File_Catagories.items():
            if file.suffix in extensions:
                try:
                    shutil.copy(file,target_dr/catagries)
                except shutil.SameFileError:
                
                    pass

create_catagory_directions()
search_and_catagories()