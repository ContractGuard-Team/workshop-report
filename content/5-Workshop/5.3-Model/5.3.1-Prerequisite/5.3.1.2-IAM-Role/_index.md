---
title: "Create the EC2 IAM role"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.1.2. </b> "
---

EC2 uses no access key: containers get the **instance role**'s temporary credentials through IMDSv2. The role is created here first and attached to the instance in 5.3.3.1. Two inline policies grant exactly the calls the code makes, on the model's and the web's resources.

1. **IAM → Roles → Create role** → *Trusted entity type* = **AWS service**, *Use case* = **EC2** → **Next**.

{{% notice tip %}}
📸 **Screenshot to take:** IAM → **Create role**: *AWS service* and *EC2* selected.
{{% /notice %}}

![Creating the EC2 role](/images/5-Workshop/model/iam-create-role.png)

2. Search the policies for `AmazonSSMManagedInstanceCore` and tick it (for Session Manager) → **Next** → *Role name* = `ContractRisk-EC2-Role` → **Create role**. The console creates the instance profile with the same name.

{{% notice tip %}}
📸 **Screenshot to take:** IAM → *Name, review, and create*: the `ContractRisk-EC2-Role` name, the `ec2.amazonaws.com` trust policy, the `AmazonSSMManagedInstanceCore` policy.
{{% /notice %}}

![Naming the role](/images/5-Workshop/model/iam-role-name.png)

3. Open the role → **Add permissions → Create inline policy** → **JSON** tab, paste the policy below (replace `<ACCOUNT_ID>`) → **Next** → *Policy name* = `contract-risk-runtime` → **Create policy**. The worker only reads `quarantine/`, `clean/`, `request.json`; only writes `clean/`, `extraction.json`; only deletes in `quarantine/`; 4 DynamoDB actions on 2 tables; reads exactly one secret.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {"Sid": "ConsumeJobQueues", "Effect": "Allow",
     "Action": ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:ChangeMessageVisibility", "sqs:GetQueueAttributes"],
     "Resource": ["arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-analysis-requests",
                  "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-chat-requests",
                  "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-data-update"]},
    {"Sid": "PublishResults", "Effect": "Allow", "Action": "sqs:SendMessage",
     "Resource": "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-analysis-results"},
    {"Sid": "ReadJobInputs", "Effect": "Allow", "Action": "s3:GetObject",
     "Resource": ["arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/quarantine/*",
                  "arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/clean/*",
                  "arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/results/*/request.json"]},
    {"Sid": "WriteJobOutputs", "Effect": "Allow", "Action": "s3:PutObject",
     "Resource": ["arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/clean/*",
                  "arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/results/*/extraction.json"]},
    {"Sid": "RemoveQuarantined", "Effect": "Allow", "Action": "s3:DeleteObject",
     "Resource": "arn:aws:s3:::contract-risk-docs-<ACCOUNT_ID>/quarantine/*"},
    {"Sid": "LegalBucketList", "Effect": "Allow", "Action": "s3:ListBucket",
     "Resource": "arn:aws:s3:::contract-risk-legal-<ACCOUNT_ID>"},
    {"Sid": "LegalBucketRead", "Effect": "Allow", "Action": "s3:GetObject",
     "Resource": "arn:aws:s3:::contract-risk-legal-<ACCOUNT_ID>/*"},
    {"Sid": "LegalBucketWrite", "Effect": "Allow", "Action": "s3:PutObject",
     "Resource": "arn:aws:s3:::contract-risk-legal-<ACCOUNT_ID>/legal/*"},
    {"Sid": "JobStateTables", "Effect": "Allow",
     "Action": ["dynamodb:GetItem", "dynamodb:PutItem", "dynamodb:UpdateItem", "dynamodb:DescribeTable"],
     "Resource": ["arn:aws:dynamodb:ap-southeast-1:<ACCOUNT_ID>:table/contract-risk-jobs",
                  "arn:aws:dynamodb:ap-southeast-1:<ACCOUNT_ID>:table/contract-risk-job-events"]},
    {"Sid": "ReadProjectApiKeys", "Effect": "Allow", "Action": "secretsmanager:GetSecretValue",
     "Resource": "arn:aws:secretsmanager:ap-southeast-1:<ACCOUNT_ID>:secret:contract-risk/prod/api-keys-*"}
  ]
}
```

{{% notice tip %}}
📸 **Screenshot to take:** The `contract-risk-runtime` inline policy in **JSON** view (scroll to the `ConsumeJobQueues`, `WriteJobOutputs`, `JobStateTables` Sids).
{{% /notice %}}

![Inline policy content](/images/5-Workshop/5.3-Network-security/iam-policy-json.png)

4. Create a second inline policy, `contract-risk-web-access`, for the web's bucket and 4 queues (used in 5.3.15):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {"Sid": "DocumentsList", "Effect": "Allow", "Action": "s3:ListBucket",
     "Resource": "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>"},
    {"Sid": "DocumentsReadInputs", "Effect": "Allow", "Action": "s3:GetObject",
     "Resource": ["arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/quarantine/*",
                  "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/results/*/request.json"]},
    {"Sid": "DocumentsWriteOutputs", "Effect": "Allow", "Action": "s3:PutObject",
     "Resource": ["arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/clean/*",
                  "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/results/*/extraction.json"]},
    {"Sid": "DocumentsRemoveQuarantined", "Effect": "Allow", "Action": "s3:DeleteObject",
     "Resource": "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/quarantine/*"},
    {"Sid": "ConsumeAnalysisAndChatRequests", "Effect": "Allow",
     "Action": ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:ChangeMessageVisibility", "sqs:GetQueueAttributes", "sqs:GetQueueUrl"],
     "Resource": ["arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contractguard-dev-analysis-requests",
                  "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contractguard-dev-chat-requests"]},
    {"Sid": "ConsumeCancels", "Effect": "Allow", "Action": ["sqs:ReceiveMessage", "sqs:DeleteMessage"],
     "Resource": "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contractguard-dev-analysis-cancels"},
    {"Sid": "PublishResults", "Effect": "Allow", "Action": ["sqs:SendMessage", "sqs:GetQueueAttributes", "sqs:GetQueueUrl"],
     "Resource": "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contractguard-dev-analysis-results"}
  ]
}
```

{{% notice tip %}}
📸 **Screenshot to take:** IAM console → **Roles** → `ContractRisk-EC2-Role` → **Permissions** tab: the extra `contract-risk-web-access` inline policy; in JSON view it lists the bucket and the 4 `contractguard-dev-*` queues.
{{% /notice %}}

![Web resource access policy](/images/5-Workshop/model/connect-policy.png)

5. Check the role's **Permissions** tab: 1 managed policy and 2 inline policies.

{{% notice tip %}}
📸 **Screenshot to take:** IAM console → **Roles** → `ContractRisk-EC2-Role` → **Permissions** tab: `AmazonSSMManagedInstanceCore`, `contract-risk-runtime`, `contract-risk-web-access`.
{{% /notice %}}

![EC2 IAM role](/images/5-Workshop/5.3-Network-security/iam-role.png)

{{% notice note %}}
**If the web and the model live in two accounts** (as in the real environment), the `contract-risk-web-access` policy in the
AI account is not enough: the web account must add matching statements to the **bucket policy** of
`contractguard-dev-documents-*` and the **queue policy** of the 4 queues, with
`"Principal": {"AWS": "arn:aws:iam::<AI_ACCOUNT_ID>:role/ContractRisk-EC2-Role"}`. Cross-account access only works when both
sides allow it.
{{% /notice %}}
