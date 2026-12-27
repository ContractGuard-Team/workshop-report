---
title: "Tạo project Supabase"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.2.1. </b> "
---

1. Đăng nhập [supabase.com](https://supabase.com) → **New project**: đặt tên (ví dụ `contractguard-lab`), đặt mật
   khẩu database mạnh và lưu vào trình quản lý mật khẩu, chọn region **Southeast Asia (Singapore)**.

![Tạo project Supabase](/images/5-Workshop/web/supabase-new-project.png)

2. Khi project sẵn sàng, bấm **Connect** → tab **Connection string** → chọn **Session pooler** (cổng `5432`). Chuyển
   chuỗi đó sang dạng mà API .NET đọc (giữ đúng `Host` và `Username` Supabase hiển thị):

```text
Host=aws-0-<region>.pooler.supabase.com;Port=5432;Database=postgres;Username=postgres.<project-ref>;Password=<database-password>;SSL Mode=Require
```

![Chuỗi kết nối Supabase](/images/5-Workshop/web/supabase-connect.png)
