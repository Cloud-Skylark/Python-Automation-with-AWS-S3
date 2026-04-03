import boto3
from tqdm import tqdm
import os

s3 = boto3.client("s3")


def list_buckets():
    response = s3.list_buckets()
    return [bucket["Name"] for bucket in response["Buckets"]]


def create_bucket(bucket_name):

    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={
            'LocationConstraint': 'ap-south-1'
        }
    )

    print(f"Bucket created: {bucket_name}")


def upload_to_s3(file, bucket):

    file_size = os.path.getsize(file)

    with tqdm(total=file_size, unit='B', unit_scale=True, desc="Uploading") as pbar:

        def upload_progress(chunk):
            pbar.update(chunk)

        s3.upload_file(
            file,
            bucket,
            os.path.basename(file),
            Callback=upload_progress
        )

    print("Upload complete!")