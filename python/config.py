import boto3
import json

# const
PARAM_NAME = "/devops/teams/chatbot"

# create s3 client
s3_client = boto3.client("s3", region_name="ap-northeast-1")

# create ssm parameter client
ssm_client = boto3.client("ssm", region_name="ap-northeast-1")

# read s3 file stream to memory return json
def read_s3_file_to_memory(bucket_name, object_key):
    response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
    return json.loads(response["Body"].read())

def get_ssm_parameter(parameter_name = PARAM_NAME):
    response = ssm_client.get_parameter(Name=parameter_name, WithDecryption=True)
    return json.loads(response["Parameter"]["Value"])