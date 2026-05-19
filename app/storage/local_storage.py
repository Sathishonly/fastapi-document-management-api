import os,uuid,shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_DIR = os.path.join(BASE_DIR, "Uploads")

def savefilelocal(userid:int,file):
    
    folderpath = os.path.join(

        UPLOAD_DIR,

        str(userid)
    )
    
    if not os.path.exists(folderpath):
        os.makedirs(folderpath)
        
    filename = f"{uuid.uuid4()}_{file.filename}"
    
    filepath = os.path.join(f"{folderpath}/{filename}")
    
    with open(filepath,'wb') as chunck:
        
        shutil.copyfileobj(file.file,chunck)
        
    return {
        "filename" : filename
    }
    