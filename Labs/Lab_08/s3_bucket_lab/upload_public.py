import boto3

s3 = boto3.client('s3', region_name="us-east-1")

bucket = 'ds2002-f25-umk5st'
local_file_path = 'project/vuelta.jpg'
s3_key = 'vuelta/public_vuelta.jpg'

s3.upload_file(
    Filename=local_file_path,
    Bucket=bucket,
    Key=s3_key,
    ExtraArgs={'ACL': 'public-read'}
)

