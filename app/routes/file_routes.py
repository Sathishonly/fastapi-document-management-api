from fastapi import APIRouter,Depends,HTTPException,status,UploadFile,File,Request
from sqlalchemy.orm import Session
from app.core.database import getdb
from app.models.file_model import File as Filemodel
from app.dependencies.auth import getcurrentuser
from app.storage.local_storage import savefilelocal
from app.storage.s3_storage import uploadfiles3,deletes3file,generate_presigned_url
import os

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

UPLOAD_DIR = os.path.join(BASE_DIR, "Uploads")

@router.post('/uploadlocalfiles')
def uploadlocalfiles(file : UploadFile = File(...),db: Session = Depends(getdb),currentuser = Depends(getcurrentuser)):
    
    uploaded_file = savefilelocal(
        currentuser.id,
        file
    )

    new_file = Filemodel(
        user_id=currentuser.id,
        filename=uploaded_file.get("filename"),
    )

    db.add(new_file)

    db.commit()

    db.refresh(new_file)

    return {
        "status_code" : status.HTTP_200_OK,
        "message": "File Uploaded Successfully",
        "data": {
            "id": new_file.id,
            "filename": new_file.filename,
        }
    }



@router.get("/getlocalfile/{fileid}")
def get_local_file(
    fileid: int,
    request : Request,
    db: Session = Depends(getdb),
    currentuser = Depends(getcurrentuser)
):

    
    file = db.query(Filemodel).filter(

        Filemodel.id == fileid,

        Filemodel.user_id == currentuser.id,
    ).first()
    
    if not file:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File not found"
        )
        
    file_path = os.path.join(

        UPLOAD_DIR,

        str(currentuser.id),

        file.filename
    )

    print(file_path)
    if not os.path.exists(file_path):

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File does not exist in storage"
        )
        
    fileurl = (

        f"{request.base_url}"

        f"uploads/{currentuser.id}/{file.filename}"
    )

    return {
       "status_code" :  status.HTTP_200_OK,
       "data" : fileurl
    } 



@router.delete("/deletelocalfile/{fileid}")
def delete_local_file(

    fileid: int,

    db: Session = Depends(getdb),

    currentuser = Depends(getcurrentuser)

):

    file = db.query(Filemodel).filter(

        Filemodel.id == fileid,

        Filemodel.user_id == currentuser.id,
    ).first()

    if not file:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File not found"
        )
        
    filepath = os.path.join(

        UPLOAD_DIR,

        str(currentuser.id),

        file.filename
    )

    if os.path.exists(filepath):

        os.remove(filepath)

    db.delete(file)

    db.commit()

    return {
        "status-code" : status.HTTP_200_OK,
        "message": "File Deleted Successfully"
    }
    

@router.post("/uploads3")
def upload_s3_file(
    file: UploadFile = File(...),
    db: Session = Depends(getdb),
    currentuser = Depends(getcurrentuser)
):

    uploaded_file = uploadfiles3(file, currentuser.id)

    new_file = Filemodel(

        user_id=currentuser.id,

        filename=uploaded_file.get("filename"),
    )

    db.add(new_file)

    db.commit()

    db.refresh(new_file)

    return {
        "status_code": status.HTTP_200_OK,
        "message": "File uploaded to S3 successfully",
        "data": {
            "id": new_file.id,
            "filename": new_file.filename
        }
    }
    
    
@router.get("/gets3file/{fileid}")
def get_s3_file(

    fileid: int,

    db: Session = Depends(getdb),

    currentuser = Depends(getcurrentuser)

):

    file = db.query(Filemodel).filter(

        Filemodel.id == fileid,

        Filemodel.user_id == currentuser.id
    ).first()

    if not file:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File not found"
        )

    url = generate_presigned_url(currentuser.id, file.filename)

    if not url:

        raise HTTPException(

            status_code=404,

            detail="File not found in S3"
        )

    return {
        "status_code": status.HTTP_200_OK,
        "data": url
    }
    
    
@router.delete("/deletes3file/{fileid}")
def delete_s3_file(

    fileid: int,

    db: Session = Depends(getdb),

    currentuser = Depends(getcurrentuser)

):

    file = db.query(Filemodel).filter(

        Filemodel.id == fileid,

        Filemodel.user_id == currentuser.id

    ).first()

    if not file:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File not found"
        )

    deleted = deletes3file(

        currentuser.id,

        file.filename
    )

    if not deleted:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail="File not found in S3"
        )

    db.delete(file)

    db.commit()

    return {

        "status_code": status.HTTP_200_OK,

        "message": "File deleted successfully from S3"
    }