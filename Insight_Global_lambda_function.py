import json
import base64
import boto3
import os

s3 = boto3.client('s3')
BUCKET = os.environ.get('BUCKET_NAME')

def lambda_handler(event, context):
    try:
        print("Event received:", event)

        # Compatible with HTTP API (v2.0 payload)
        method = event.get("requestContext", {}).get("http", {}).get("method")
        if not method:
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "Missing HTTP method in requestContext"})
            }

        if method == "POST":
            body = json.loads(event['body'])
            file_data = base64.b64decode(body['file'])
            file_name = body['filename']
            folder = body.get('folder', '')
            s3_path = f"{folder}/{file_name}" if folder else file_name

            s3.put_object(Bucket=BUCKET, Key=s3_path, Body=file_data)

            return {
                'statusCode': 200,
                'body': json.dumps({'message': 'File uploaded', 'path': s3_path})
            }

        elif method == "GET":
            prefix = event.get("queryStringParameters", {}).get("folder", "")
            response = s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix)
            files = [item['Key'] for item in response.get('Contents', [])]
            return {
                'statusCode': 200,
                'body': json.dumps({'files': files})
            }

        else:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': f'Unsupported method: {method}'})
            }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'message': 'Internal Server Error', 'error': str(e)})
        }
