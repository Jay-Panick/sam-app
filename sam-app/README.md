# VPC API Serverless

## Deployment
cd sam-app
sam build
sam deploy --guided

## API Usage
- `POST /create-vpc` (Cognito-authenticated): create a VPC with payload { "vpcCidr": "cidr", "subnets": ["cidr1", "cidr2", ...] }
- `GET /get-vpc/{id}` (Cognito-authenticated): retrieve VPC and subnet IDs by identifier

Get authenticated using your Cognito user credentials before calling endpoints.

Step-by-Step Execution Guide
Prerequisites
Make sure you have installed the following:

AWS CLI and configured it (aws configure)

AWS SAM CLI (for building and deploying the serverless app)

Python 3.8 or above

pip for Python package management

Deploy the Serverless API
Open a terminal and go to the sam-app folder:

text
cd sam-app
Build the serverless application:

text
sam build
Deploy the application with guided prompts (set stack name, AWS region, confirm or create IAM roles):

text
sam deploy --guided
After deployment finishes, note the API Gateway endpoint URL printed in the output (you will use it to make API calls).

Set up a Test User for Authentication
Run the user setup script in the scripts folder to create a test user in Cognito (make sure you update the client ID):

text
cd ../scripts
bash setup_user.sh
Use the AWS Cognito hosted UI or CLI to authenticate the test user and get an ID token.

Use the API Endpoints (With Authentication)
Create a new VPC with subnets:

Make a POST request to:

text
<API_URL>/create-vpc
Include a JSON body with:

json
{
  "vpcCidr": "10.0.0.0/16",
  "subnets": ["10.0.1.0/24", "10.0.2.0/24"]
}
Pass the Cognito JWT token in the Authorization header.

Retrieve VPC data by ID:

Make a GET request to:

text
<API_URL>/get-vpc/{id}
Replace {id} with the ID value received from the create call. Include the JWT token as before.

Clean Up
To avoid incurring charges, you can delete the CloudFormation stack that SAM created using the AWS Console or CLI:

text
aws cloudformation delete-stack --stack-name <your-stack-name>
