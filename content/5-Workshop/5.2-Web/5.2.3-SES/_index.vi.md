---
title: "Amazon SES"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.2.3. </b> "
---

API gửi email xác minh tài khoản, quên mật khẩu và lời mời qua SES. Tài khoản mới ở **SES sandbox**: chỉ gửi được tới địa chỉ đã xác minh, nên xác minh cả địa chỉ gửi lẫn từng địa chỉ người dùng thử.

#### Xác minh địa chỉ gửi và nhận

1. **Amazon SES → Configuration → Identities → Create identity** → *Email address* → nhập email gửi (đúng `EmailSender` ở 5.2.1.2) → **Create identity**. Làm lại cho email người dùng thử.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SES → **Create identity**: chọn *Email address*, ô email đã điền.
{{% /notice %}}

![Tạo identity SES](/images/5-Workshop/web/ses-create-identity.png)

2. Mở hộp thư từng địa chỉ, bấm link *Email Address Verification Request*. Quay lại **Identities**: cả hai có *Identity status* = **Verified**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Amazon SES console → **Identities**: hai địa chỉ email có *Identity status* = **Verified**.
{{% /notice %}}

![SES identities đã xác minh](/images/5-Workshop/web/ses-identities.png)

#### Kết nối API với SES

API không cần SMTP hay access key. Stack CDK nối API với SES như sau (không phải làm thêm gì):

| Cấu hình trong stack | Tác dụng |
| --- | --- |
| `Email__Provider = ses`, `Email__FromAddress = EmailSender` | API gửi qua SES API bằng task role |
| Task role được `ses:SendEmail` với điều kiện `ses:FromAddress = EmailSender` | Chỉ gửi được từ đúng địa chỉ đã xác minh |
| `Email__FrontendBaseUrl = URL CloudFront` | Link trong email trỏ về web |

Kiểm tra ở 5.4.2: đăng ký tài khoản phải nhận được email xác minh.
