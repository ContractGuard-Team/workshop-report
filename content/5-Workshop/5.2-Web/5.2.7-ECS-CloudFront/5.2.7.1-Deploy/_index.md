---
title: "Deploy the web stack"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.7.1. </b> "
---

One `cdk deploy` creates the whole web infrastructure: the VPC, the internal ALB, ECS Fargate running the API, CloudFront serving the front end from S3 and routing `/api/*` to the ALB, and the task role that connects the API to S3, SQS, SES and Secrets Manager. CDK builds a Docker image, so this runs on your computer.

1. Build the front end (the stack uploads `frontend/build/client`), in the `ContractGuard` folder:

```bash
cd frontend && npm ci && npm run build && cd ..
```

{{% notice tip %}}
📸 **Screenshot to take:** The terminal after `npm run build`: build succeeded, `frontend/build/client` holds `index.html` and `assets/`.
{{% /notice %}}

![Front-end build](/images/5-Workshop/web/frontend-build.png)

2. Start Docker Desktop, then deploy. CDK lists the IAM/Security Group changes and asks `Do you wish to deploy these changes (y/n)?`: type `y`. The first deploy takes 15–25 minutes.

```bash
cd infra/cdk && npx --yes aws-cdk@2.1149.0 deploy ContractGuard-StagingAws
```

{{% notice tip %}}
📸 **Screenshot to take:** The end of `cdk deploy`: the `✅ ContractGuard-StagingAws` line and the **Outputs** with `AppUrl`, `ApiLogGroup`, `TaskRoleArn`.
{{% /notice %}}

![cdk deploy outputs](/images/5-Workshop/web/cdk-deploy-outputs.png)

3. Note the `AppUrl` (the web URL, like `https://<id>.cloudfront.net`). Open **CloudFormation → Stacks → ContractGuard-StagingAws**: *CREATE_COMPLETE*, the **Resources** tab lists CloudFront, the load balancer and the ECS service.

{{% notice tip %}}
📸 **Screenshot to take:** CloudFormation console → stack `ContractGuard-StagingAws`: *Status* = **CREATE_COMPLETE**, **Resources** tab showing `AWS::CloudFront::Distribution`, `AWS::ElasticLoadBalancingV2::LoadBalancer`, `AWS::ECS::Service`.
{{% /notice %}}

![Web CloudFormation stack](/images/5-Workshop/web/cloudformation-stack.png)

4. Open **ECS → Clusters** → the stack's cluster → **Services** tab: the API service *Active*, *Tasks* 1/1 running; the task shows *Platform* Linux/ARM64.

{{% notice tip %}}
📸 **Screenshot to take:** ECS console → **Clusters** → the stack's cluster → **Services** tab: the API service *Status* = Active, *Tasks* = 1/1 running; the task shows *Platform* = Linux/ARM64.
{{% /notice %}}

![API ECS service](/images/5-Workshop/web/ecs-service.png)
