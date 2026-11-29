---
title: "AWS Secrets Manager"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.3.7. </b> "
---

#### Tạo secret

Service `config` đọc secret JSON này lúc khởi động và cấp cho từng service **đúng những khóa nó được phép**
(`config/policy.json`): ví dụ chỉ `mcp` nhận key Qdrant/Supabase/Tavily, chỉ `monitoring` nhận key Langfuse. Bước này tạo
secret với hai token nội bộ ngẫu nhiên; key của Supabase, Qdrant, Tavily, Langfuse được thêm ở mục của từng dịch vụ.

1. Trong CloudShell, sinh hai token nội bộ ngẫu nhiên (copy kết quả cho bước sau):

```bash
openssl rand -hex 32   # INTERNAL_API_TOKEN
openssl rand -hex 32   # MCP_API_TOKEN
```

2. **Secrets Manager → Store a new secret** → *Other type of secret* → tab **Key/value**: dòng `INTERNAL_API_TOKEN` và `MCP_API_TOKEN` với hai token vừa sinh → **Next** → *Secret name* = `contract-risk/prod/api-keys` → **Next** → **Store**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Store a new secret**: tab *Key/value* với 2 dòng `INTERNAL_API_TOKEN`, `MCP_API_TOKEN` (che giá trị), tên `contract-risk/prod/api-keys`.
{{% /notice %}}

![Tạo secret api-keys](/images/5-Workshop/model/secret-api-keys-create.png)

#### Kết nối service config với Secrets Manager

Role của EC2 chỉ được `GetSecretValue` trên đúng secret này (statement `ReadProjectApiKeys`). Container `config` dùng
role đó; các service khác chỉ nói chuyện với `config` bằng `CONFIG_TOKEN_*` riêng.

1. **Trên EC2**, trỏ `.env` vào secret và kiểm tra role đọc được (chỉ in **tên khóa**, không in giá trị):

```bash
source ~/cr.env
set_env API_KEYS_SECRET_ID contract-risk/prod/api-keys
python3 -c "import json,sys; print(sorted(json.load(sys.stdin)))" <<< \
  "$(aws secretsmanager get-secret-value --secret-id contract-risk/prod/api-keys --query SecretString --output text)"
```

Lúc này thấy `INTERNAL_API_TOKEN`, `MCP_API_TOKEN`; sau các mục Supabase, Qdrant, Tavily, Langfuse sẽ đủ 10 khóa.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: danh sách tên khóa `['INTERNAL_API_TOKEN', 'MCP_API_TOKEN']` (không có giá trị).
{{% /notice %}}

![Đọc secret từ EC2](/images/5-Workshop/model/secrets-connect-test.png)
