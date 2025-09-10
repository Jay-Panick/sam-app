#!/bin/bash
POOL_ID=$(aws cognito-idp list-user-pools --max-results 10 | jq -r '.UserPools[] | select(.Name=="vpc-api-users").Id')
aws cognito-idp sign-up --client-id <CLIENT_ID_FROM_COGNITO> --username testuser --password "DemoPassword123!"
