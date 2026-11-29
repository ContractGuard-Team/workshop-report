---
title: "Build, chạy và kiểm tra readiness"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.13.1. </b> "
---

1. Kiểm tra `.env` có đủ cấu hình từ các mục trước (không in giá trị key):

```bash
cd /opt/contract-risk-management
grep -E "^(APP_ENV|MODEL_PROVIDER|WORKER_SQS_QUEUE_URL|WORKER_INPUT_BUCKET|MCP_S3_BUCKETS|API_KEYS_SECRET_ID|LANGFUSE_ENABLED|IMAGE_TAG)=" .env
grep -c "^GEMINI_API_KEY=." .env   # 1 = key is set (the value is not printed)
git check-ignore -v .env           # .env is never committed
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả 3 lệnh kiểm tra `.env` (queue/bucket/secret của bạn, dòng `1` cho key Gemini, `.gitignore:...:.env`). **Không chụp nội dung `GEMINI_API_KEY`.**
{{% /notice %}}

![File .env đã cấu hình](/images/5-Workshop/5.5-Deploy-EC2/env-configured.png)

2. `setup.sh` kiểm Compose ≥ 2.24, `.env` production (không có API key trong `.env`, đủ 8 `CONFIG_TOKEN_*`, có
   `models/`). `deploy.sh` build 9 image, chạy **preflight** từ bên trong container (lấy được credential của role qua
   IMDS, đọc được bucket tham chiếu) rồi `up -d --wait`:

```bash
cd /opt/contract-risk-management
sh infrastructure/ec2/setup.sh
sh infrastructure/ec2/deploy.sh
docker compose ps
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Đoạn log của `deploy.sh` có dòng `AWS identity from container: ...ContractRisk-EC2-Role...` và `MCP S3 read-only access OK`.
{{% /notice %}}

![Preflight AWS](/images/5-Workshop/5.5-Deploy-EC2/preflight.png)

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả `docker compose ps`: 9 service `config`, `monitoring`, `input-processing`, `agent-1`, `agent-2`, `agent-3`, `langgraph`, `mcp`, `worker` đều *Up (healthy)*.
{{% /notice %}}

![9 service healthy](/images/5-Workshop/5.5-Deploy-EC2/compose-ps.png)

3. Kiểm tra readiness từng service và cấu hình worker (SQS, S3, DynamoDB đúng schema):

```bash
for S in agent-1 agent-2 agent-3 langgraph mcp; do
  echo "== $S"; docker compose exec -T "$S" python -m common.service_health
done
docker compose exec -T worker python -m workers --check-config
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả `common.service_health` của 5 service (đều ready) và `python -m workers --check-config` không lỗi.
{{% /notice %}}

![Readiness từng service](/images/5-Workshop/model/service-health.png)
