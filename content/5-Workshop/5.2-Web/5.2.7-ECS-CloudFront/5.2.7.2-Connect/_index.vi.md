---
title: "Kết nối CloudFront với S3 và Google, kiểm tra API"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.7.2. </b> "
---

URL CloudFront chỉ có sau khi deploy, nên hai kết nối sau làm bây giờ. Mỗi lần `cdk destroy` rồi deploy lại, URL đổi và phải làm lại trang này.

1. **S3** → bucket `contractguard-dev-documents-...` → **Permissions → Cross-origin resource sharing (CORS) → Edit**, dán luật dưới (thay `https://<id>.cloudfront.net` bằng `AppUrl`, không có `/` cuối) → **Save changes**:

```json
[
  {
    "AllowedOrigins": ["https://<id>.cloudfront.net"],
    "AllowedMethods": ["POST", "GET", "HEAD"],
    "AllowedHeaders": ["*"],
    "ExposeHeaders": ["Accept-Ranges", "Content-Length", "Content-Range"]
  }
]
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** S3 console → bucket `contractguard-dev-documents-...` → **Permissions** → *Cross-origin resource sharing (CORS)*: `AllowedOrigins` là URL CloudFront, phương thức POST/GET/HEAD.
{{% /notice %}}

![CORS của bucket tài liệu](/images/5-Workshop/web/s3-cors.png)

2. **Google Cloud Console → APIs & Services → Credentials** → client `contractguard-lab-web` → *Authorized redirect URIs* → **Add URI** = `<AppUrl>/api/v1/auth/google/callback` → **Save**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Google Cloud Console → client `contractguard-lab-web`: *Authorized redirect URIs* có `https://<id>.cloudfront.net/api/v1/auth/google/callback`.
{{% /notice %}}

![Redirect URI của Google](/images/5-Workshop/web/google-redirect-uri.png)

3. Kiểm tra API sau ALB: **EC2 → Target Groups** → target group của stack → tab **Targets**: 1 target *healthy*.

4. Mở `AppUrl` trên trình duyệt: trang chủ ContractGuard hiện ra qua HTTPS, bấm **Đăng ký** được.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trình duyệt mở `https://<id>.cloudfront.net`: trang chủ ContractGuard, thanh địa chỉ có biểu tượng khóa HTTPS.
{{% /notice %}}

![Trang chủ web trên CloudFront](/images/5-Workshop/web/app-landing.png)
