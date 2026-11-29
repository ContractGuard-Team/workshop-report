---
title: "Langfuse"
date: 2026-01-01
weight: 12
chapter: false
pre: " <b> 5.3.12. </b> "
---

Container `monitoring` gom event của mọi service (đã lọc nội dung hợp đồng và secret) rồi xuất trace OTLP sang Langfuse Cloud. Langfuse chỉ là kênh quan sát: worker không chờ nó để hoàn tất job.

#### Tạo project và API key

1. Đăng nhập [cloud.langfuse.com](https://cloud.langfuse.com) (hoặc `us.`/`jp.` tùy region) → **New project** → **Settings → API Keys → Create new API keys**, copy *Public key* và *Secret key*.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Langfuse → project → **Settings → API Keys**: cặp key vừa tạo (che secret key).
{{% /notice %}}

![Project Langfuse](/images/5-Workshop/model/langfuse-project.png)

#### Kết nối monitoring với Langfuse

1. Lưu key vào secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** cho `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` (cặp key của project) → **Save**. Service `config` sẽ cấp các khóa này cho đúng service cần dùng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Edit** secret: các dòng mới `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` (che giá trị).
{{% /notice %}}

![Thêm khóa vào secret](/images/5-Workshop/model/secret-add-langfuse.png)

2. **Trên EC2**, bật export và kiểm tra cặp key với API của Langfuse (URL phải đúng region của project):

```bash
source ~/cr.env
LF_URL=https://cloud.langfuse.com          # EU; US: https://us.cloud.langfuse.com, JP: https://jp.cloud.langfuse.com
set_env LANGFUSE_ENABLED true
set_env LANGFUSE_BASE_URL "$LF_URL"
read -rp "Langfuse public key: " LPK; read -rsp "Langfuse secret key: " LSK && echo
curl -s -u "$LPK:$LSK" "$LF_URL/api/public/projects" | python3 -c "import json,sys; print([p['name'] for p in json.load(sys.stdin)['data']])"
unset LSK
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: tên project Langfuse in ra từ API.
{{% /notice %}}

![Kết nối Langfuse](/images/5-Workshop/model/langfuse-connect-test.png)

