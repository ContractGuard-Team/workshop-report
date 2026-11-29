---
title: "Connecting the model to the web"
date: 2026-01-01
weight: 15
chapter: false
pre: " <b> 5.3.15. </b> "
---

At this point the web (Part A) and the model (Part B) both run but are not connected: the worker still reads the
`contract-risk-*` queues used for standalone tests. The EC2 role already reaches the web's bucket and 4 `contractguard-dev-*`
queues since 5.3.1.2; this section checks that access and moves the worker. The end-to-end test is in 5.4.

```text
Web (ECS) ──analysis_requested──► contractguard-dev-analysis-requests ──► worker (EC2)
Web (ECS) ◄──progress/completed── contractguard-dev-analysis-results  ◄── worker
Web (ECS) ──chat_requested──────► contractguard-dev-chat-requests     ──► worker → agent-3
Web (ECS) ──cancel_requested────► contractguard-dev-analysis-cancels  ──► worker
Browser ─► S3 contractguard-dev-documents-* (quarantine/) ◄─► worker (clean/, results/)
```

1. Clear old requests (if you tried an upload before the model ran): **SQS** → `contractguard-dev-analysis-requests` → **Purge** → type `purge` → **Purge**.

{{% notice tip %}}
📸 **Screenshot to take:** SQS console → `contractguard-dev-analysis-requests`: *Messages available* = 0 after the purge.
{{% /notice %}}

![Old messages cleared](/images/5-Workshop/model/purge-queue.png)

2. **On EC2**, check the role reaches the web's resources (the `contract-risk-web-access` policy, 5.3.1.2):

```bash
source ~/cr.env
WEB_BUCKET="contractguard-dev-documents-$ACCOUNT_ID"; WQ="https://sqs.$AWS_REGION.amazonaws.com/$ACCOUNT_ID/contractguard-dev"
aws s3 ls "s3://$WEB_BUCKET/" > /dev/null && echo "web bucket reachable"
for N in analysis-requests chat-requests analysis-results; do
  aws sqs get-queue-attributes --queue-url "$WQ-$N" --attribute-names ApproximateNumberOfMessages --output text
done
```

3. **On EC2**, move the worker to the web's queues and bucket, then recreate the containers whose configuration changed
   (`worker`, and `mcp` because the `partner_document` tool reads the bucket named by `WORKER_INPUT_BUCKET`):

```bash
source ~/cr.env
cd /opt/contract-risk-management
set_env WORKER_SQS_QUEUE_URL "$WQ-analysis-requests"
set_env WORKER_RESULTS_QUEUE_URL "$WQ-analysis-results"
set_env WORKER_CHAT_QUEUE_URL "$WQ-chat-requests"
set_env WORKER_CANCEL_QUEUE_URL "$WQ-analysis-cancels"
set_env WORKER_INPUT_BUCKET "$WEB_BUCKET"
set_env WORKER_OUTPUT_BUCKET "$WEB_BUCKET"
grep -E "^WORKER_(SQS|RESULTS|CHAT|CANCEL)_QUEUE_URL=|^WORKER_(INPUT|OUTPUT)_BUCKET=" .env
docker compose up -d --wait
docker compose exec -T worker python -m workers --check-config
docker compose logs --tail 30 worker
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: `web bucket reachable`, the 3 web queue counts, the `grep` output with the 4 `contractguard-dev-*` URLs and the web bucket, `--check-config` with no error.
{{% /notice %}}

![Worker pointing at the web resources](/images/5-Workshop/model/worker-web-config.png)
