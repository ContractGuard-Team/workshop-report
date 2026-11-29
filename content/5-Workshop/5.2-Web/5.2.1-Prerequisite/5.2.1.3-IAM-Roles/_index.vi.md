---
title: "Quyền IAM và tạo role triển khai (CDK bootstrap)"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.2.1.3. </b> "
---

| Dịch vụ phần A dùng | Thao tác cần quyền |
| --- | --- |
| CloudFormation, IAM, S3, ECR, SSM Parameter Store | `cdk bootstrap`, `cdk deploy`, `cdk destroy` |
| EC2 (VPC, subnet, Security Group), Elastic Load Balancing, ECS, CloudFront | Tài nguyên trong stack |
| S3, SQS, Secrets Manager, SES | Tạo bằng CLI ở 5.2.2–5.2.6 |
| CloudWatch, CloudWatch Logs, SNS | Log, metric, alarm ở phần kiểm thử |

CDK triển khai bằng các IAM role riêng thay vì dùng thẳng quyền của bạn. Lệnh `cdk bootstrap` tạo sẵn các role này
**trước khi deploy**; stack web ở mục 5.2.7 dùng chúng và tự tạo thêm task role cho API.

| Role | Ai tạo | Dùng để |
| --- | --- | --- |
| `cdk-hnb659fds-deploy-role-*` | `cdk bootstrap` | CDK CLI assume để gọi CloudFormation |
| `cdk-hnb659fds-cfn-exec-role-*` | `cdk bootstrap` | CloudFormation tạo VPC, ALB, ECS, CloudFront... |
| `cdk-hnb659fds-file-publishing-role-*`, `...-image-publishing-role-*` | `cdk bootstrap` | Đẩy file giao diện lên bucket asset, image API lên ECR |
| `cdk-hnb659fds-lookup-role-*` | `cdk bootstrap` | Tra prefix list CloudFront lúc synth |
| `contractguard-staging-aws-api-task` | Stack web (5.2.7) | Task role của API: đọc/ghi bucket tài liệu, gửi 3 queue, đọc queue kết quả, `ses:SendEmail` |

1. Trong thư mục `ContractGuard/infra/cdk`, chạy bootstrap một lần cho tài khoản/region (không làm được trên Console):

```bash
npx --yes aws-cdk@2.1149.0 bootstrap
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal sau `cdk bootstrap`: dòng `✅ Environment aws://<ACCOUNT_ID>/ap-southeast-1 bootstrapped`.
{{% /notice %}}

![CDK bootstrap](/images/5-Workshop/web/cdk-bootstrap.png)

2. Mở **CloudFormation → Stacks**: có stack `CDKToolkit` *CREATE_COMPLETE*. Mở **IAM → Roles**, lọc `cdk-hnb659fds`: thấy 5 role deploy, cfn-exec, file-publishing, image-publishing, lookup.

{{% notice tip %}}
📸 **Ảnh cần chụp:** IAM → **Roles**, lọc `cdk-hnb659fds`: 5 role do bootstrap tạo.
{{% /notice %}}

![Role của CDK](/images/5-Workshop/web/cdk-roles.png)
