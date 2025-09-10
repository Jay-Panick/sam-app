import os
import json
import uuid
import boto3

ec2 = boto3.resource('ec2')
dynamodb = boto3.resource('dynamodb')
TABLE_NAME = os.environ.get("TABLE_NAME")
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    data = json.loads(event['body'])
    cidr_block = data.get('vpcCidr', '10.100.0.0/16')
    subnets = data.get('subnets', ['10.100.1.0/24', '10.100.2.0/24'])
    vpc = ec2.create_vpc(CidrBlock=cidr_block)
    vpc.create_tags(Tags=[{"Key": "Name", "Value": f"api-vpc-{vpc.id}"}])
    vpc.wait_until_available()
    subnet_ids = []
    for i, sub_cidr in enumerate(subnets):
        subnet = ec2.create_subnet(CidrBlock=sub_cidr, VpcId=vpc.id)
        subnet_ids.append(subnet.id)
    item = {
        'id': str(uuid.uuid4()),
        'vpc_id': vpc.id,
        'subnet_ids': subnet_ids
    }
    table.put_item(Item=item)
    return {
        'statusCode': 201,
        'body': json.dumps(item)
    }
