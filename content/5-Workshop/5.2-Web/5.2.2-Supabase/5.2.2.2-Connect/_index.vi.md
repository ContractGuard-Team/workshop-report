---
title: "Kết nối API với Supabase"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.2.2. </b> "
---

1. Chạy migration bằng image `migrator` (bundle EF Core, chỉ áp các migration còn thiếu rồi
   thoát). Chuỗi kết nối nhập bằng `read -s` nên không hiện trên màn hình và không vào lịch sử shell:

```bash
cd ContractGuard
docker build -f backend/Dockerfile --target migrator -t contractguard-migrate .
read -rsp "Supabase connection string: " DB && echo
export Database__ConnectionString="$DB"
docker run --rm -e Database__ConnectionString contractguard-migrate
unset Database__ConnectionString
```

{{% notice note %}}
Máy Mac chip Apple: thêm `--platform linux/amd64` vào cả `docker build` và `docker run` ở trên (bundle migration build
cho `linux-x64`).
{{% /notice %}}

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal sau lệnh `docker run ... contractguard-migrate`: các dòng *Applying migration* và *Done* (không lộ chuỗi kết nối).
{{% /notice %}}

![Chạy migration](/images/5-Workshop/web/supabase-migration-run.png)

2. Kiểm tra: Supabase → **Table Editor** → chọn schema **`app`**: có các bảng `user_account`, `organization`,
   `contract`, `contract_version`, `analysis_run`, `clause`, `finding`, `chat_message`...

{{% notice warning %}}
Không thêm schema `app` vào **Settings → Data API → Exposed schemas**. Bảng của web chỉ API .NET đọc qua kết nối
PostgreSQL; Data API của Supabase (phần B dùng) chỉ mở các bảng pháp luật trong `public`.
{{% /notice %}}

{{% notice tip %}}
📸 **Ảnh cần chụp:** Supabase **Table Editor** đang chọn schema `app`: danh sách bảng `user_account`, `contract`, `analysis_run`, `clause`, `finding`...
{{% /notice %}}

![Migration database của web](/images/5-Workshop/web/supabase-app-schema.png)

3. Lưu chuỗi kết nối cho API: **Secrets Manager → Store a new secret** → *Other type of secret* → tab **Plaintext**, dán chuỗi kết nối ở 5.2.2.1 → **Next** → *Secret name* = `contractguard/staging-aws/database` → **Next** → **Store**. ECS inject secret này vào biến `Database__ConnectionString` của API.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Store a new secret**: tab *Plaintext* (che chuỗi kết nối) và tên `contractguard/staging-aws/database`.
{{% /notice %}}

![Secret database](/images/5-Workshop/web/secret-database.png)
