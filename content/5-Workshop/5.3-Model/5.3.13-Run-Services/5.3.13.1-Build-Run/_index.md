---
title: "Build, run and check readiness"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.13.1. </b> "
---

1. Check `.env` holds the settings from the previous sections (no key value printed):

```bash
cd /opt/contract-risk-management
grep -E "^(APP_ENV|MODEL_PROVIDER|WORKER_SQS_QUEUE_URL|WORKER_INPUT_BUCKET|MCP_S3_BUCKETS|API_KEYS_SECRET_ID|LANGFUSE_ENABLED|IMAGE_TAG)=" .env
grep -c "^GEMINI_API_KEY=." .env   # 1 = key is set (the value is not printed)
git check-ignore -v .env           # .env is never committed
```

{{% notice tip %}}
📸 **Screenshot to take:** The output of the 3 `.env` checks (your queues/buckets/secret, the `1` for the Gemini key, `.gitignore:...:.env`). **Never capture the `GEMINI_API_KEY` content.**
{{% /notice %}}

![.env configured](/images/5-Workshop/5.5-Deploy-EC2/env-configured.png)

2. `setup.sh` checks Compose ≥ 2.24 and a production `.env` (no API key inside, all 8 `CONFIG_TOKEN_*`, `models/`
   present). `deploy.sh` builds the 9 images, runs a **preflight** from inside a container (role credentials through
   IMDS, read access to the reference bucket), then `up -d --wait`:

```bash
cd /opt/contract-risk-management
sh infrastructure/ec2/setup.sh
sh infrastructure/ec2/deploy.sh
docker compose ps
```

{{% notice tip %}}
📸 **Screenshot to take:** The part of the `deploy.sh` log showing `AWS identity from container: ...ContractRisk-EC2-Role...` and `MCP S3 read-only access OK`.
{{% /notice %}}

![AWS preflight](/images/5-Workshop/5.5-Deploy-EC2/preflight.png)

{{% notice tip %}}
📸 **Screenshot to take:** The `docker compose ps` output: the 9 services `config`, `monitoring`, `input-processing`, `agent-1`, `agent-2`, `agent-3`, `langgraph`, `mcp`, `worker` all *Up (healthy)*.
{{% /notice %}}

![9 healthy services](/images/5-Workshop/5.5-Deploy-EC2/compose-ps.png)

3. Check each service's readiness and the worker configuration (SQS, S3, DynamoDB with the right schema):

```bash
for S in agent-1 agent-2 agent-3 langgraph mcp; do
  echo "== $S"; docker compose exec -T "$S" python -m common.service_health
done
docker compose exec -T worker python -m workers --check-config
```

{{% notice tip %}}
📸 **Screenshot to take:** The `common.service_health` output of the 5 services (all ready) and `python -m workers --check-config` with no error.
{{% /notice %}}

![Per-service readiness](/images/5-Workshop/model/service-health.png)
