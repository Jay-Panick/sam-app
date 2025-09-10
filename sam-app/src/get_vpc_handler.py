import os
import json
import boto3

dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get("TABLE_NAME")
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    vpc_id = event['pathParameters']['id']
    item = table.get_item(Key={'id': vpc_id}).get('Item')
    if not item:
        return {'statusCode': 404, 'body': 'VPC not found'}
    return {'statusCode': 200, 'body': json.dumps(item)}
