---
title: "Dọn phần Web"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.5.2. </b> "
---

{{% notice warning %}}
Làm phần này **sau khi** đã xong phần B và đã dọn phần B theo [5.5.1](../5.5.1-model/): model đang dùng
bucket và queue của web. Thao tác xóa trên Console và lệnh `cdk destroy --force` không khôi phục được; kiểm tra đúng tên trước khi xóa.
{{% /notice %}}

1. **CloudWatch → Alarms**: xóa 4 alarm `contractguard-web-*`; **SNS → Topics** → `contractguard-alerts` → **Delete**.

![Xóa alarm và topic](/images/5-Workshop/web/web-alarms-delete.png)

2. Xóa stack CDK từ máy cá nhân (xóa CloudFront, bucket site, ALB, ECS, task role, log group API, VPC; CloudFront mất 5–15 phút):

```bash
cd ContractGuard/infra/cdk
npx --yes aws-cdk@2.1149.0 destroy ContractGuard-StagingAws --force
```

![cdk destroy](/images/5-Workshop/web/cdk-destroy.png)

3. **S3** → `contractguard-dev-documents-...` (bucket import, `cdk destroy` không xóa) → **Empty** → **Delete**.

![Xóa bucket tài liệu](/images/5-Workshop/web/s3-empty-delete.png)

4. **SQS**: xóa 8 queue `contractguard-dev-*`.

![Xóa queue](/images/5-Workshop/web/sqs-delete.png)

5. **Secrets Manager**: xóa `contractguard/staging-aws/database` và `.../google` (như 5.5.1). **SES → Identities**: chọn 2 địa chỉ → **Delete**.

![Xóa secret và SES](/images/5-Workshop/web/secrets-ses-delete.png)

6. Gỡ CDK bootstrap (bỏ qua nếu tài khoản còn dự án CDK khác): **ECR** → repository `cdk-hnb659fds-container-assets-...` → **Delete**; **S3** → `cdk-hnb659fds-assets-...` → **Empty** → **Delete**; **CloudFormation** → `CDKToolkit` → **Delete**.

![Đã gỡ CDK bootstrap](/images/5-Workshop/web/cdk-bootstrap-removed.png)

7. **EC2 → Elastic IPs**: danh sách trống (bài lab không cấp Elastic IP; nếu có địa chỉ bạn tạo thử thì **Release**, vì Elastic IP không gắn máy vẫn bị tính phí).

![Không còn Elastic IP](/images/5-Workshop/web/elastic-ip-empty.png)

8. Dịch vụ ngoài và máy cá nhân: xóa OAuth client (hoặc *Shut down* project Google Cloud), xóa project Supabase (**Project Settings → General → Delete project**), xóa budget nếu không cần, xóa thư mục `ContractGuard` và image Docker `contractguard-migrate`.

![Đã dọn sạch tài nguyên web](/images/5-Workshop/web/web-cleanup-verify.png)

#### 9. Kiểm tra chi phí

Một ngày sau khi dọn cả hai phần, mở Cost Explorer:

![Kiểm tra chi phí](/images/5-Workshop/5.10-Cleanup/cost-explorer.png)
