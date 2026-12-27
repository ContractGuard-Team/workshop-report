---
title: "Tạo IAM role cho EC2"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.1.2. </b> "
---

EC2 không dùng access key: container lấy credential tạm của **instance role** qua IMDSv2. Role được tạo trước ở đây và gắn vào máy ở 5.3.3.1. Hai inline policy chỉ cấp đúng thao tác code gọi, cho tài nguyên của model và của web.

1. **IAM → Roles → Create role** → *Trusted entity type* = **AWS service**, *Use case* = **EC2** → **Next**.

![Tạo role cho EC2](/images/5-Workshop/model/iam-create-role.png)

2. Ô tìm kiếm policy gõ `AmazonSSMManagedInstanceCore`, tích chọn (cho Session Manager) → **Next** → *Role name* = `ContractRisk-EC2-Role` → **Create role**. Console tự tạo instance profile cùng tên.

![Đặt tên role](/images/5-Workshop/model/iam-role-name.png)

3. Mở role → **Add permissions → Create inline policy** → tab **JSON**, dán policy dưới (thay `<ACCOUNT_ID>`) → **Next** → *Policy name* = `contract-risk-runtime` → **Create policy**. Worker chỉ đọc `quarantine/`, `clean/`, `request.json`; chỉ ghi `clean/`, `extraction.json`; chỉ xóa trong `quarantine/`; DynamoDB 4 thao tác trên 2 bảng; đọc đúng 1 secret.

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

![Nội dung inline policy](/images/5-Workshop/5.3-Network-security/iam-policy-json.png)

4. Tạo inline policy thứ hai `contract-risk-web-access` cho bucket và 4 queue của web (dùng ở 5.3.15):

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

![Policy truy cập tài nguyên web](/images/5-Workshop/model/connect-policy.png)

5. Kiểm tra tab **Permissions** của role: 1 managed policy và 2 inline policy.

![IAM role của EC2](/images/5-Workshop/5.3-Network-security/iam-role.png)

{{% notice note %}}
**Nếu web và model ở hai tài khoản** (như môi trường thật), policy `contract-risk-web-access` ở tài khoản AI là chưa đủ: tài khoản
web phải thêm statement tương ứng vào **bucket policy** của `contractguard-dev-documents-*` và **queue policy** của 4 queue, với
`"Principal": {"AWS": "arn:aws:iam::<AI_ACCOUNT_ID>:role/ContractRisk-EC2-Role"}`. Truy cập chéo tài khoản chỉ thông khi cả hai phía
cùng cho phép.
{{% /notice %}}
