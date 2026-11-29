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

1. **CloudWatch → Alarms**: xóa 5 alarm `contractguard-web-*` và metric filter `contractguard-api-errors` ở log group API; **SNS → Topics** → `contractguard-alerts` → **Delete**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch không còn alarm nào; SNS không còn topic `contractguard-alerts`.
{{% /notice %}}

![Xóa alarm và topic](/images/5-Workshop/web/web-alarms-delete.png)

2. Xóa stack CDK từ máy cá nhân (xóa CloudFront, bucket site, ALB, ECS, task role, log group API, VPC; CloudFront mất 5–15 phút):

```bash
cd ContractGuard/infra/cdk
npx --yes aws-cdk@2.1149.0 destroy ContractGuard-StagingAws --force
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal sau `cdk destroy`: dòng `✅ ContractGuard-StagingAws: destroyed`.
{{% /notice %}}

![cdk destroy](/images/5-Workshop/web/cdk-destroy.png)

3. **S3** → `contractguard-dev-documents-...` (bucket import, `cdk destroy` không xóa) → **Empty** → **Delete**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 → hộp thoại **Empty bucket** / **Delete bucket** của `contractguard-dev-documents-...`.
{{% /notice %}}

![Xóa bucket tài liệu](/images/5-Workshop/web/s3-empty-delete.png)

4. **SQS**: xóa 8 queue `contractguard-dev-*`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS → hộp thoại **Delete queue** của một queue `contractguard-dev-*`.
{{% /notice %}}

![Xóa queue](/images/5-Workshop/web/sqs-delete.png)

5. **Secrets Manager**: xóa `contractguard/staging-aws/database` và `.../google` (như 5.5.1). **SES → Identities**: chọn mọi địa chỉ đã xác minh → **Delete**. Secret bị xóa còn chờ 7–30 ngày mới mất hẳn; trong thời gian đó `aws secretsmanager restore-secret` lấy lại được.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép: Secrets Manager không còn secret `contractguard/*` (hoặc đang *Scheduled for deletion*), SES không còn identity.
{{% /notice %}}

![Xóa secret và SES](/images/5-Workshop/web/secrets-ses-delete.png)

6. Gỡ CDK bootstrap (bỏ qua nếu tài khoản còn dự án CDK khác): **ECR** → repository `cdk-hnb659fds-container-assets-...` → **Delete**; **S3** → `cdk-hnb659fds-assets-...` → **Empty** → **Delete**; **CloudFormation** → `CDKToolkit` → **Delete**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudFormation console: stack `CDKToolkit` ở trạng thái **DELETE_COMPLETE** (bật bộ lọc *Deleted*).
{{% /notice %}}

![Đã gỡ CDK bootstrap](/images/5-Workshop/web/cdk-bootstrap-removed.png)

7. **EC2 → Elastic IPs**: danh sách trống (bài lab không cấp Elastic IP; nếu có địa chỉ bạn tạo thử thì **Release**, vì Elastic IP không gắn máy vẫn bị tính phí).

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 → **Elastic IPs**: không có địa chỉ nào.
{{% /notice %}}

![Không còn Elastic IP](/images/5-Workshop/web/elastic-ip-empty.png)

8. Dịch vụ ngoài và máy cá nhân: xóa OAuth client (hoặc *Shut down* project Google Cloud), xóa project Supabase (**Project Settings → General → Delete project**), xóa budget nếu không cần, xóa thư mục `ContractGuard` và image Docker `contractguard-migrate`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép: CloudFormation không còn `ContractGuard-StagingAws` và `CDKToolkit`, S3 không còn bucket `contractguard-dev-documents-...`, SQS không còn queue `contractguard-dev-*`.
{{% /notice %}}

![Đã dọn sạch tài nguyên web](/images/5-Workshop/web/web-cleanup-verify.png)

#### 9. Kiểm tra chi phí

Một ngày sau khi dọn cả hai phần, mở Cost Explorer:

{{% notice tip %}}
📸 **Ảnh cần chụp:** Billing → **Cost Explorer** (hoặc **Bills**) một ngày sau khi dọn: chi phí theo dịch vụ không còn tăng.
{{% /notice %}}

![Kiểm tra chi phí](/images/5-Workshop/5.10-Cleanup/cost-explorer.png)
