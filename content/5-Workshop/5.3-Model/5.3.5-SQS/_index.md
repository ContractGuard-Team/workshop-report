---
title: "Amazon SQS"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.3.5. </b> "
---

#### Create the queues with Dead-Letter Queues

| Queue | Sender → receiver | Visibility timeout |
| --- | --- | --- |
| `contract-risk-analysis-requests` | Web (you, via CLI) → worker | 900 s: long jobs, the worker extends it |
| `contract-risk-analysis-results` | Worker → web (`progress`, `completed`, `failed`, `pong`, `chat_answered`) | 60 s |
| `contract-risk-chat-requests` | Web → the worker's chat process | 300 s |
| `contract-risk-data-update` | Collection schedule → collector (`{"mode":"incremental"}`) | 900 s |

A message received more than 3 times without being deleted moves to the DLQ, so one bad message cannot make the
worker loop forever.

1. **Amazon SQS → Create queue** → *Standard*, *Name* = `contract-risk-analysis-requests-dlq`, *Encryption* = SSE-SQS → **Create queue**. Repeat for the other 3 DLQs (`...-analysis-results-dlq`, `...-chat-requests-dlq`, `...-data-update-dlq`).

{{% notice tip %}}
📸 **Screenshot to take:** SQS → **Create queue**: *Standard*, name `contract-risk-...-dlq`, *Encryption* = SSE-SQS.
{{% /notice %}}

![Creating a DLQ](/images/5-Workshop/model/sqs-create-dlq.png)

2. **Create queue** for each main queue in the table: the *Visibility timeout* from the table, *Receive message wait time* = 20 seconds, SSE-SQS, **Dead-letter queue** → *Enabled*, pick the matching DLQ, *Maximum receives* = **3** → **Create queue**.

{{% notice tip %}}
📸 **Screenshot to take:** Queue `contract-risk-analysis-requests` → **Dead-letter queue** tab: pointing to `...-dlq`, *Maximum receives* = 3; **Details** tab: *Visibility timeout* = 15 minutes.
{{% /notice %}}

![DLQ configuration](/images/5-Workshop/5.4-Data-services/sqs-redrive.png)

3. Open **Queues** filtered by `contract-risk`: 4 main queues and 4 `-dlq` queues.

{{% notice tip %}}
📸 **Screenshot to take:** SQS console → **Queues** filtered by `contract-risk`: 4 main and 4 `-dlq` queues, *Encryption* = SSE-SQS.
{{% /notice %}}

![Eight SQS queues](/images/5-Workshop/5.4-Data-services/sqs-queues.png)

#### Connect SQS to EC2

The worker long-polls the request queue and sends progress/results to the results queue; the data pipeline collector reads `contract-risk-data-update`. The rights live in the role's `contract-risk-runtime` inline policy (5.3.1.2).

1. Add the SQS IAM permission: **IAM → Roles** → `ContractRisk-EC2-Role` → the `contract-risk-runtime` policy → **Edit** → **JSON** tab, add the statement below to the `Statement` array (`Resource` is the queue ARN from its **Details** tab; replace `<ACCOUNT_ID>`) → **Next** → **Save changes**:

```json
{
  "Sid": "ConsumeDataUpdates",
  "Effect": "Allow",
  "Action": [
    "sqs:ReceiveMessage",
    "sqs:DeleteMessage",
    "sqs:GetQueueAttributes",
    "sqs:GetQueueUrl",
    "sqs:ChangeMessageVisibility"
  ],
  "Resource": "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-data-update"
}
```

{{% notice tip %}}
📸 **Screenshot to take:** IAM → the `contract-risk-runtime` policy in **JSON** view: the `ConsumeDataUpdates` statement with the `contract-risk-data-update` queue ARN.
{{% /notice %}}

![SQS IAM permission](/images/5-Workshop/model/sqs-iam-policy.png)

2. Set up the connection with the SQS URLs: **on EC2**, write the queue URLs into `.env` (from each queue's **Details** tab, or built from the Account ID as below):

```bash
source ~/cr.env
Q="https://sqs.$AWS_REGION.amazonaws.com/$ACCOUNT_ID"
set_env WORKER_SQS_QUEUE_URL "$Q/contract-risk-analysis-requests"
set_env WORKER_RESULTS_QUEUE_URL "$Q/contract-risk-analysis-results"
set_env WORKER_CHAT_QUEUE_URL "$Q/contract-risk-chat-requests"
set_env DATA_SQS_QUEUE_URL "$Q/contract-risk-data-update"
grep -E "^(WORKER_(SQS|RESULTS|CHAT)_QUEUE_URL|DATA_SQS_QUEUE_URL)=" .env
```

3. Test the connection: **on EC2**, read the queue attributes with the instance role (replace `<QUEUE_URL>` with the `contract-risk-data-update` URL, then try the request queue). A JSON `Attributes` answer (ARN, message count, `VisibilityTimeout`, `RedrivePolicy`) means the role has access; `AccessDenied` means step 1 is missing.

```bash
aws sqs get-queue-attributes \
  --queue-url <QUEUE_URL> \
  --attribute-names All \
  --region ap-southeast-1 \
  --no-cli-pager
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: the `get-queue-attributes` output with the queue's `QueueArn`, `ApproximateNumberOfMessages`, `VisibilityTimeout`, `RedrivePolicy`.
{{% /notice %}}

![SQS connection test](/images/5-Workshop/model/sqs-connect-test.png)
