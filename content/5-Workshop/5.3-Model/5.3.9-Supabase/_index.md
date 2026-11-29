---
title: "Supabase (legal store)"
date: 2026-01-01
weight: 9
chapter: false
pre: " <b> 5.3.9. </b> "
---

The legal store **shares the Supabase project with the web** (created in 5.2.2) but lives in the `public` schema (`legal_*` tables). The processor writes them; Agents 2/3 read them through MCP over the Data API (PostgREST).

#### Create the legal schema

1. **Create the schema in Supabase:** open the project → **SQL Editor**, run
   `data_pipeline/migrations/001_legal_schema.sql`, then `002_versions_without_s3_json.sql`.

{{% notice tip %}}
📸 **Screenshot to take:** Supabase → **SQL Editor** after running `001_legal_schema.sql` (*Success*), and the **Table Editor** listing `legal_documents`, `legal_document_versions`, `legal_articles`, `legal_relations`, `ingest_jobs`, `crawl_runs`.
{{% /notice %}}

![Supabase migration](/images/5-Workshop/5.6-Data-pipeline/supabase-migration.png)

#### Connect MCP and the data pipeline to Supabase

1. Store the keys in the secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** for `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY` (from Supabase **Project Settings → API Keys**) → **Save**. The `config` service hands them to the right service only.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Edit** secret: the new `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY` rows (values hidden).
{{% /notice %}}

![Adding keys to the secret](/images/5-Workshop/model/secret-add-supabase.png)

2. **On EC2**, check the connection from MCP to Supabase:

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
📸 **Screenshot to take:** A collage: CloudShell printing `SUPABASE_URL stored`... and the EC2 terminal getting `[]` from the Data API.
{{% /notice %}}

![Supabase connection](/images/5-Workshop/model/supabase-connect-test.png)
