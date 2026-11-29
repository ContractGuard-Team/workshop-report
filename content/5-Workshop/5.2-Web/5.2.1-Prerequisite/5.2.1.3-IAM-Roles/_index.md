---
title: "IAM permissions and the deploy roles (CDK bootstrap)"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.2.1.3. </b> "
---

| Services used by Part A | Operations needing permissions |
| --- | --- |
| CloudFormation, IAM, S3, ECR, SSM Parameter Store | `cdk bootstrap`, `cdk deploy`, `cdk destroy` |
| EC2 (VPC, subnet, Security Group), Elastic Load Balancing, ECS, CloudFront | Resources in the stack |
| S3, SQS, Secrets Manager, SES | Created with the CLI in 5.2.2–5.2.6 |
| CloudWatch, CloudWatch Logs, SNS | Logs, metrics and alarms in the testing section |

CDK deploys through dedicated IAM roles instead of your own rights. `cdk bootstrap` creates those roles **before the
deploy**; the web stack in 5.2.7 uses them and creates the API task role itself.

| Role | Created by | Used for |
| --- | --- | --- |
| `cdk-hnb659fds-deploy-role-*` | `cdk bootstrap` | Assumed by the CDK CLI to call CloudFormation |
| `cdk-hnb659fds-cfn-exec-role-*` | `cdk bootstrap` | CloudFormation creates the VPC, ALB, ECS, CloudFront… |
| `cdk-hnb659fds-file-publishing-role-*`, `...-image-publishing-role-*` | `cdk bootstrap` | Upload the front end to the asset bucket, the API image to ECR |
| `cdk-hnb659fds-lookup-role-*` | `cdk bootstrap` | Look up the CloudFront prefix list at synth time |
| `contractguard-staging-aws-api-task` | Web stack (5.2.7) | The API task role: read/write the documents bucket, send to 3 queues, consume the results queue, `ses:SendEmail` |

1. In `ContractGuard/infra/cdk`, run bootstrap once per account/region (there is no console equivalent):

```bash
npx --yes aws-cdk@2.1149.0 bootstrap
```

{{% notice tip %}}
📸 **Screenshot to take:** The terminal after `cdk bootstrap`: the `✅ Environment aws://<ACCOUNT_ID>/ap-southeast-1 bootstrapped` line.
{{% /notice %}}

![CDK bootstrap](/images/5-Workshop/web/cdk-bootstrap.png)

2. Open **CloudFormation → Stacks**: the `CDKToolkit` stack is *CREATE_COMPLETE*. Open **IAM → Roles** filtered by `cdk-hnb659fds`: the 5 deploy, cfn-exec, file-publishing, image-publishing and lookup roles.

{{% notice tip %}}
📸 **Screenshot to take:** IAM → **Roles** filtered by `cdk-hnb659fds`: the 5 roles created by bootstrap.
{{% /notice %}}

![CDK roles](/images/5-Workshop/web/cdk-roles.png)
