import boto3
import urllib.request
import os
import sys
BUCKET_NAME = "ds2002-f25-umk5st" 
FILE_URL = "https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExM2pqZ2prYmd2emI1NnJkNTNhZGE1bDZreTJ3ZDZlNTBlMDhtMzdvOCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ZFhhpKngh5QfcmhIDF/giphy.gif"
LOCAL_FILE_NAME = "temp.gif"
S3_KEY = "lab_08/funny.gif"
EXPIRES_IN = 3600
s3_client = boto3.client('s3', region_name='us-east-1')
try:
    urllib.request.urlretrieve(FILE_URL, LOCAL_FILE_NAME)
    s3_client.upload_file(LOCAL_FILE_NAME, BUCKET_NAME, S3_KEY)
    bucket_name = BUCKET_NAME
    object_name = S3_KEY
    expires_in = EXPIRES_IN
    
    response = s3_client.generate_presigned_url(
        'get_object',
        Params={'Bucket': bucket_name, 'Key': object_name},
        ExpiresIn=expires_in
    )
    print(response)

except Exception as e:
    print(f"An error occurred: {e}", file=sys.stderr)

finally:
    if os.path.exists(LOCAL_FILE_NAME):
        os.remove(LOCAL_FILE_NAME)
