import sys
import boto3

BUCKET = "lab2-nedaikhlib-in31"
name = sys.argv[1]
boto3.client("s3").upload_file(name, BUCKET, name)
print("uploaded:", f"s3://{BUCKET}/{name}")
