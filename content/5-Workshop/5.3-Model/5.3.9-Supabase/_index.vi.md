---
title: "Supabase (kho pháp luật)"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 5.3.9. </b> "
---

Kho pháp luật dùng **chung project Supabase với web** (tạo ở 5.2.2) nhưng nằm trong schema `public` (bảng `legal_*`). Processor ghi vào đây; Agent 2/3 đọc qua MCP bằng Data API (PostgREST).

#### Tạo schema pháp luật

1. **Tạo schema trong Supabase:** mở project → **SQL Editor**, chạy lần lượt nội dung
   `data_pipeline/migrations/001_legal_schema.sql` rồi `002_versions_without_s3_json.sql`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Supabase → **SQL Editor** sau khi chạy `001_legal_schema.sql` (thông báo *Success*), và **Table Editor** liệt kê `legal_documents`, `legal_document_versions`, `legal_articles`, `legal_relations`, `ingest_jobs`, `crawl_runs`.
{{% /notice %}}

![Migration Supabase](/images/5-Workshop/5.6-Data-pipeline/supabase-migration.png)

#### Kết nối MCP và data pipeline với Supabase

1. Lưu key vào secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** cho `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY` (lấy ở **Project Settings → API Keys** của Supabase) → **Save**. Service `config` sẽ cấp các khóa này cho đúng service cần dùng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Edit** secret: các dòng mới `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY` (che giá trị).
{{% /notice %}}

![Thêm khóa vào secret](/images/5-Workshop/model/secret-add-supabase.png)

2. **Trên EC2**, kiểm tra kết nối từ mcp tới supabase:

```bash
cd /opt/contract-risk-management

aws secretsmanager get-secret-value \
  --secret-id contract-risk/prod/api-keys \
  --region ap-southeast-1 \
  --query SecretString \
  --output text | docker compose exec -T mcp python -c '
import os, sys, json
import urllib.request
import urllib.error

s = {k.upper(): v for k, v in json.load(sys.stdin).items()}

url = s.get("SUPABASE_URL") or os.getenv("SUPABASE_URL")

key = (
    s.get("SUPABASE_SERVICE_ROLE_KEY")
    or s.get("SUPABASE_SECRET_KEY")
    or s.get("SUPABASE_KEY")
    or s.get("SUPABASE_API_KEY")
    or s.get("SUPABASE_ANON_KEY")
)

print("===== MCP -> SUPABASE =====")
print("URL:", url or "MISSING")
print("API KEY:", "SET" if key else "MISSING")

if not url or not key:
    sys.exit("FAILED: Missing configuration")

headers = {"apikey": key}

if key.startswith("eyJ"):
    headers["Authorization"] = f"Bearer {key}"

req = urllib.request.Request(
    url.rstrip("/") + "/rest/v1/",
    headers=headers
)

try:
    with urllib.request.urlopen(req, timeout=20) as res:
        print("HTTP status:", res.status)
        print("Supabase: CONNECTED")
except urllib.error.HTTPError as e:
    print("HTTP status:", e.code)
    print("Supabase: FAILED")
except Exception as e:
    print("Connection FAILED:", type(e).__name__)
'
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép: CloudShell in `SUPABASE_URL stored`... và terminal EC2 trả `[]` từ Data API.
{{% /notice %}}

![Kết nối Supabase](/images/5-Workshop/model/supabase-connect-test.png)
