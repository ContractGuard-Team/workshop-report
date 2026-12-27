---
title: "Trigger a collection through SQS and check the data"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.14.2. </b> "
---

Each message on `contract-risk-data-update` is one collection run: the collector stores the original text in S3, the processor splits it into articles and writes Supabase + Qdrant vectors.

1. **SQS → Queues** → `contract-risk-data-update` → **Send and receive messages** → *Message body* (use `{"mode":"full"}` to scan the whole list) → **Send message**:

```json
{"mode":"incremental"}
```

![Sending the collection message](/images/5-Workshop/model/sqs-send-data-update.png)

2. Follow the logs on EC2:

```bash
sudo journalctl -u contract-data-collector -u contract-data-processor -n 100 --no-pager
```

![Log of one collection run](/images/5-Workshop/5.6-Data-pipeline/pipeline-logs.png)

![Legal data loaded](/images/5-Workshop/5.6-Data-pipeline/legal-data.png)

{{% notice note %}}
To automate it, a schedule (for example EventBridge Scheduler) can send `{"mode":"incremental"}` daily and
`{"mode":"full"}` weekly to this queue. The first run can take a while because embeddings are computed on CPU.
{{% /notice %}}
