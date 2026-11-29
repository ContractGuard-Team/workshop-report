---
title: "AWS account, region and budget"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.1.1. </b> "
---

+ An AWS account dedicated to the lab. **Do not use the root user**: create a user in IAM Identity Center (or an IAM
  user) with the **AdministratorAccess** policy for the duration of the lab. CDK needs broad rights because bootstrap
  creates IAM roles, an S3 bucket, an ECR repository and a CloudFormation stack; the web stack creates a VPC, ALB, ECS
  and CloudFront.
+ Recommended region: **ap-southeast-1 (Singapore)**. Every command and stack in this workshop uses it.

{{% notice tip %}}
📸 **Screenshot to take:** The top-right corner of the AWS Console with the region menu set to **Asia Pacific (Singapore) ap-southeast-1**.
{{% /notice %}}

![Singapore region selected](/images/5-Workshop/5.2-Prerequisite/region.png)

#### Cost alert

Go to **Billing and Cost Management → Budgets → Create budget**, pick the *Monthly cost budget* template, set an amount
that fits your budget and an email alert at 50% and 80%. The budget covers both parts.

{{% notice tip %}}
📸 **Screenshot to take:** Billing and Cost Management → **Budgets**: the new budget with alerts at 50% and 80%.
{{% /notice %}}

![AWS Budgets](/images/5-Workshop/5.2-Prerequisite/budget.png)
