---
title: "Amazon S3"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.3.4. </b> "
---

#### Tạo bucket

`contract-risk-docs-*` chứa file hợp đồng và kết quả theo bố cục `quarantine/`, `clean/`, `results/<job_id>/`.
`contract-risk-legal-*` chứa văn bản luật gốc dưới prefix `legal/`. Cả hai chặn public, mã hóa SSE-S3 (mặc định) và
từ chối mọi request không dùng HTTPS.

1. **S3 → Create bucket**: `contract-risk-docs-<ACCOUNT_ID>`, region Singapore, giữ **Block all public access** bật, *Default encryption* = SSE-S3 → **Create bucket**. Làm lại cho `contract-risk-legal-<ACCOUNT_ID>`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 console → **Buckets**: hai bucket `contract-risk-docs-...` và `contract-risk-legal-...` ở region Asia Pacific (Singapore).
{{% /notice %}}

![Hai bucket S3](/images/5-Workshop/5.4-Data-services/s3-buckets.png)

2. Với từng bucket: **Permissions → Bucket policy → Edit**, dán policy chặn request không dùng HTTPS (thay `<BUCKET>` bằng tên bucket) → **Save changes**:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyInsecureTransport", "Effect": "Deny", "Principal": "*", "Action": "s3:*",
    "Resource": ["arn:aws:s3:::<BUCKET>", "arn:aws:s3:::<BUCKET>/*"],
    "Condition": {"Bool": {"aws:SecureTransport": "false"}}
  }]
}
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Mở bucket `contract-risk-docs-...` → tab **Permissions**: *Block all public access* = **On** và bucket policy `DenyInsecureTransport`.
{{% /notice %}}

![Chặn truy cập public](/images/5-Workshop/5.4-Data-services/s3-block-public.png)

3. (Tối ưu chi phí) bucket `contract-risk-docs-...` → **Management → Create lifecycle rule**: *Name* = `expire-quarantine`, *Prefix* = `quarantine/`, *Expire current versions of objects* sau **7** ngày → **Create rule**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 console → `contract-risk-docs-...` → **Management** → *Lifecycle rules*: rule `expire-quarantine`, prefix `quarantine/`, 7 ngày.
{{% /notice %}}

![Lifecycle rule](/images/5-Workshop/model/s3-lifecycle.png)

#### Kết nối S3 với EC2

Worker đọc file hợp đồng trong `contract-risk-docs-*` và ghi kết quả; MCP và data pipeline dùng `contract-risk-legal-*`.
Lưu lượng đi qua Gateway Endpoint S3 (mục 5.3.2.2), quyền lấy từ statement `ReadJobInputs`, `WriteJobOutputs`,
`RemoveQuarantined`, `LegalBucket*` của role (mục 5.3.1.2).

1. **Trên EC2**, ghi tên bucket vào `.env`:

```bash
source ~/cr.env
set_env WORKER_INPUT_BUCKET "contract-risk-docs-$ACCOUNT_ID"
set_env WORKER_OUTPUT_BUCKET "contract-risk-docs-$ACCOUNT_ID"
set_env WORKER_OUTPUT_PREFIX results
set_env MCP_S3_BUCKETS "contract-risk-legal-$ACCOUNT_ID"
set_env DATA_S3_BUCKET "contract-risk-legal-$ACCOUNT_ID"
set_env DATA_S3_PREFIX legal
```

2. Kiểm tra kết nối của **S3 web** với **worker** và **MCP**: worker đọc file trong `quarantine/` và phiếu `request.json`, ghi `clean/` và `extraction.json`; MCP (tool `partner_document`) đọc được tài liệu gốc của job. Chụp sau khi các service đã chạy (5.3.13) và worker đã trỏ sang bucket của web (5.3.15).

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả kiểm tra worker và MCP truy cập được bucket tài liệu (ví dụ `docker compose exec -T worker python -m workers --check-config` không lỗi và log `partner_document` của MCP đọc được file), kèm bucket trên S3 console.
{{% /notice %}}

![S3 web nối với worker và MCP](/images/5-Workshop/model/s3-web-worker-mcp.png)

3. Kiểm tra kết nối của **S3 model** (`contract-risk-legal-*`) với **MCP**: MCP liệt kê và đọc văn bản luật gốc qua tool `s3_list_objects`/`s3_get_object`, chỉ đọc.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Log của `deploy.sh` có dòng `MCP S3 read-only access OK` (preflight từ container `mcp`), kèm bucket `contract-risk-legal-...` trên S3 console.
{{% /notice %}}

![S3 model nối với MCP](/images/5-Workshop/model/s3-legal-mcp.png)
