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

{{% notice tip %}}
📸 **Screenshot to take:** SQS → `contract-risk-data-update` → **Send and receive messages**: the `{"mode":"incremental"}` body and the success banner.
{{% /notice %}}

![Sending the collection message](/images/5-Workshop/model/sqs-send-data-update.png)

2. Follow the logs on EC2:

```bash
sudo journalctl -u contract-data-collector -u contract-data-processor -n 100 --no-pager
```

{{% notice tip %}}
📸 **Screenshot to take:** `journalctl` after sending `{"mode":"incremental"}`: run_id, number of documents processed, no error.
{{% /notice %}}

![Log of one collection run](/images/5-Workshop/5.6-Data-pipeline/pipeline-logs.png)

{{% notice tip %}}
📸 **Screenshot to take:** Two images combined: the Supabase **Table Editor** showing rows in `legal_articles`; the Qdrant Cloud `legal_documents` collection with *Points count* > 0; optionally `aws s3 ls s3://<LEGAL_BUCKET>/legal/ --recursive | head`.
{{% /notice %}}

![Legal data loaded](/images/5-Workshop/5.6-Data-pipeline/legal-data.png)

{{% notice note %}}
To automate it, a schedule (for example EventBridge Scheduler) can send `{"mode":"incremental"}` daily and
`{"mode":"full"}` weekly to this queue. The first run can take a while because embeddings are computed on CPU.
{{% /notice %}}
