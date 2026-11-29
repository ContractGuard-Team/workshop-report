---
title: "Amazon S3"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.2.6. </b> "
---

Bucket tài liệu giữ file hợp đồng và kết quả. API quyết định mọi key; worker đọc key từ `request.json`, không tự ghép:

| Prefix | Nội dung | Ghi | Đọc |
| --- | --- | --- | --- |
| `quarantine/<user>/<upload>.<ext>` | File vừa upload, chưa kiểm tra | Trình duyệt (presigned POST) | Worker, xóa khi xong |
| `results/<job_id>/request.json` | Phiếu việc hoặc câu hỏi chat | API | Worker |
| `clean/<workspace>/<contract>/v<n>/source.<ext>` | Bản đã kiểm tra | Worker | API, trình xem file |
| `results/<job_id>/extraction.json` | Kết quả phân tích | Worker | API |

#### Tạo bucket tài liệu

1. **Amazon S3 → Create bucket** → *General purpose*, *Bucket name* = `contractguard-dev-documents-<ACCOUNT_ID>`, region Singapore; giữ **Block all public access** bật, *Default encryption* = SSE-S3 → **Create bucket**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 → **Create bucket**: tên bucket, *Block all public access* đang bật, *Default encryption* = SSE-S3.
{{% /notice %}}

![Tạo bucket tài liệu](/images/5-Workshop/web/s3-create-bucket.png)

2. Mở bucket → **Permissions → Bucket policy → Edit**, dán policy chặn mọi request không dùng HTTPS (thay `<ACCOUNT_ID>`) → **Save changes**:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyInsecureTransport", "Effect": "Deny", "Principal": "*", "Action": "s3:*",
    "Resource": ["arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>",
                 "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/*"],
    "Condition": {"Bool": {"aws:SecureTransport": "false"}}
  }]
}
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 console → bucket `contractguard-dev-documents-...` → tab **Permissions**: *Block all public access* = **On** và bucket policy `DenyInsecureTransport`.
{{% /notice %}}

![Bucket tài liệu của web](/images/5-Workshop/web/documents-bucket.png)

#### Kết nối S3 với API và trình duyệt

+ **API:** stack import bucket theo tên, truyền `Storage__BucketName` và cấp quyền đọc/ghi cho task role. API không nhận file:
  nó tạo **presigned POST** (chỉ đúng key, 1 byte–20 MB, hết hạn sau vài phút) và link đọc có thời hạn cho trình xem file.
+ **Trình duyệt:** POST file thẳng lên `quarantine/` từ origin CloudFront, nên bucket cần luật **CORS** cho URL đó. URL chỉ có
  sau khi deploy, nên CORS được đặt ở 5.2.7.2.
+ **Model:** đọc `quarantine/` và `request.json`, ghi `clean/` và `extraction.json` bằng role của EC2 (5.3.1.2, 5.3.15).
