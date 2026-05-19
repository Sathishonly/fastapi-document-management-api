import boto3,uuid

from app.core.config import (

    AWS_ACCESS_KEY_ID,

    AWS_SECRET_ACCESS_KEY,

    AWS_BUCKET_NAME,

    AWS_REGION
)

s3 = boto3.client(

    "s3",

    aws_access_key_id=AWS_ACCESS_KEY_ID,

    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,

    region_name=AWS_REGION
)

def uploadfiles3(file,userid):
    
    filename = f"{uuid.uuid4()}_{file.filename}"
    
    filepath = f"{userid}/{filename}"
    
    s3.upload_fileobj(
        Fileobj = file.file,
        Bucket = AWS_BUCKET_NAME,
        Key = filepath,
        ExtraArgs = {
            "ContentType": file.content_type
        }
    )
    
    return {
        "filename": filename 
    }
    

def generate_presigned_url(userid,filename):
    
    try:
    
            file_path = f"{userid}/{filename}"
            
            s3.head_object(

                    Bucket=AWS_BUCKET_NAME,

                    Key=file_path
            )

            
            s3url = s3.generate_presigned_url(
            ClientMethod="get_object",
            Params={

                    "Bucket": AWS_BUCKET_NAME,

                    "Key": file_path
                },
                ExpiresIn=300
            )
            
            return s3url
        
    except Exception:
        
        return None
    
    

def deletes3file(userid,filename):
    try:
    
        key = f"{userid}/{filename}"
        
        s3.head_object(
            Bucket = AWS_BUCKET_NAME,
            Key = key
        )
        
        s3.delete_object(
             Bucket = AWS_BUCKET_NAME,
            Key = key
        )
        
        return True
        
    except Exception:
        
        return False


