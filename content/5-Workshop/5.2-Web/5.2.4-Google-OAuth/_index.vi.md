---
title: "Google OAuth"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.2.4. </b> "
---

Nút **Đăng nhập bằng Google** dùng OAuth 2.0: Google chuyển người dùng về `<APP_URL>/api/v1/auth/google/callback` của API. Phần này tạo OAuth client; redirect URI được thêm sau khi có URL CloudFront.

#### Tạo OAuth client

1. [Google Cloud Console](https://console.cloud.google.com) → tạo project `contractguard-lab`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Google Cloud Console: hộp chọn project đang ở `contractguard-lab`.
{{% /notice %}}

![Project Google Cloud](/images/5-Workshop/web/google-project.png)

2. **APIs & Services → OAuth consent screen**: *User type* = External, điền tên app và email hỗ trợ; ở **Audience**
   giữ chế độ *Testing* và thêm địa chỉ `TEST_EMAIL` vào **Test users**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** **OAuth consent screen → Audience**: *Publishing status* = Testing, danh sách **Test users** có địa chỉ `TEST_EMAIL`.
{{% /notice %}}

![Màn hình đồng ý OAuth](/images/5-Workshop/web/google-consent-screen.png)

3. **APIs & Services → Credentials → Create credentials → OAuth client ID**: *Application type* = **Web application**,
   tên `contractguard-lab-web`. Chưa có URL CloudFront nên để trống *Authorized redirect URIs* (thêm ở mục 5.2.7.2).

{{% notice tip %}}
📸 **Ảnh cần chụp:** Form **Create OAuth client ID**: *Application type* = Web application, *Name* = `contractguard-lab-web`, mục redirect URI còn trống.
{{% /notice %}}

![Tạo OAuth client ID](/images/5-Workshop/web/google-create-client.png)

4. Copy **Client ID** và **Client secret** (dùng ngay ở phần dưới, không lưu vào file).

{{% notice tip %}}
📸 **Ảnh cần chụp:** Google Cloud Console → **APIs & Services → Credentials**: OAuth 2.0 Client `contractguard-lab-web` loại *Web application* (che Client secret).
{{% /notice %}}

![OAuth client Google](/images/5-Workshop/web/google-oauth-client.png)

#### Kết nối API với Google

1. **Secrets Manager → Store a new secret** → *Other type of secret* → tab **Key/value**: thêm 2 dòng `ClientId` và `ClientSecret` với giá trị vừa copy → **Next** → *Secret name* = `contractguard/staging-aws/google` → **Store**. ECS inject vào `Authentication__Google__ClientId/ClientSecret`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager: tab *Key/value* với 2 khóa `ClientId`, `ClientSecret` (che giá trị) và tên `contractguard/staging-aws/google`.
{{% /notice %}}

![Secret Google](/images/5-Workshop/web/secret-google.png)

Redirect URI `<APP_URL>/api/v1/auth/google/callback` chỉ thêm được khi đã có URL CloudFront, ở 5.2.7.2.
