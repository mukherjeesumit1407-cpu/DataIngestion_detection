import boto3

s3 = boto3.client("s3")

def list_files(dataset):

    bucket = "raw-zone"
    prefix = dataset

    res = s3.list_objects_v2(
        Bucket=bucket,
        Prefix=prefix
    )

    return res.get("Contents",[])