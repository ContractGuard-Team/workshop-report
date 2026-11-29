---
title: "Dọn phần Model"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.5.1. </b> "
---

1. **Trên EC2** (Session Manager), dừng data pipeline và Docker stack:

```bash
cd /opt/contract-risk-management
sudo systemctl disable --now contract-data-collector contract-data-processor
docker compose down
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: `systemctl disable --now` hai service và `docker compose down` (các container *Removed*).
{{% /notice %}}

![Dừng service trên EC2](/images/5-Workshop/model/compose-down.png)

2. **CloudWatch → Alarms**: chọn 3 alarm `contract-risk-*` → **Actions → Delete**; **SNS → Topics** → `contractguard-alerts` → **Delete**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch → hộp thoại **Delete alarms** với 3 alarm `contract-risk-*`.
{{% /notice %}}

![Xóa alarm](/images/5-Workshop/model/alarms-delete.png)

3. **EC2 → Instances** → `contract-risk-ec2` → **Instance state → Terminate (delete) instance**.

4. **VPC → Your VPCs** → `contract-risk-vpc` → **Actions → Delete VPC** → gõ `delete`: console xóa luôn subnet, route table, Internet Gateway, endpoint và Security Group.

5. **S3**: với `contract-risk-docs-...` và `contract-risk-legal-...` → **Empty** → gõ `permanently delete` → rồi **Delete** → gõ tên bucket.

6. **SQS**: xóa 8 queue `contract-risk-*` (chọn queue → **Delete** → gõ `confirm`).

7. **DynamoDB → Tables**: chọn 2 bảng `contract-risk-*` → **Delete** → gõ `confirm`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép các hộp thoại xóa: EC2 *Terminate*, *Delete VPC*, *Delete bucket*, *Delete queue*, *Delete tables*.
{{% /notice %}}

![Đã dọn sạch tài nguyên](/images/5-Workshop/5.10-Cleanup/cleanup-verify.png)

8. **Secrets Manager** → `contract-risk/prod/api-keys` → **Actions → Delete secret** → *Waiting period* = 7 ngày (tối thiểu trên console) → **Schedule deletion**. Muốn xóa ngay, chạy lệnh dưới trong CloudShell:

```bash
aws secretsmanager delete-secret --secret-id contract-risk/prod/api-keys --force-delete-without-recovery
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → hộp thoại **Delete secret** với *Waiting period*.
{{% /notice %}}

![Xóa secret](/images/5-Workshop/model/secret-delete.png)

9. **IAM → Roles** → `ContractRisk-EC2-Role` → **Delete** → gõ tên role: inline policy và instance profile bị xóa theo.

{{% notice tip %}}
📸 **Ảnh cần chụp:** IAM → hộp thoại **Delete role** `ContractRisk-EC2-Role`.
{{% /notice %}}

![Xóa IAM role](/images/5-Workshop/model/iam-role-delete.png)

10. **Dịch vụ ngoài:** xóa cluster Qdrant, thu hồi key Gemini trong Google AI Studio, key Tavily và key Langfuse (xóa
   project Langfuse nếu không dùng tiếp). Project Supabase dùng chung với phần A, xóa ở bước cuối của
   [5.5.2](../5.5.2-web/).
