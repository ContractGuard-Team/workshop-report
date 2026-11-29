---
title: "Amazon SQS"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.2.5. </b> "
---

The 4 queues are where the web and the model meet. The CDK stack only **imports** them by name, so `cdk destroy` keeps the data. Each queue has a Dead-Letter Queue: a message received more than 3 times without being deleted moves there.

| Queue | Sender → receiver | Visibility timeout | DLQ |
| --- | --- | --- | --- |
| `contractguard-dev-analysis-requests` | API → worker (`analysis_requested`, `ping`) | 15 minutes | `contractguard-dev-analysis-requests-dlq` |
| `contractguard-dev-analysis-results` | Worker → API (`progress`, `completed`, `failed`, `pong`, `chat_answered`) | 1 minute | `contractguard-dev-analysis-results-dlq` |
| `contractguard-dev-chat-requests` | API → worker (`chat_requested`) | 5 minutes | `contractguard-dev-chat-requests-dlq` |
| `contractguard-dev-analysis-cancels` | API → worker (`cancel_requested`) | 30 seconds | `contractguard-dev-analysis-cancels-dlq` |

#### Create the 4 queues with Dead-Letter Queues

1. **Amazon SQS → Create queue** → *Standard* → *Name* = `contractguard-dev-analysis-requests-dlq`, defaults, *Encryption* = **SSE-SQS** → **Create queue**. Repeat for the other 3 DLQs in the table.

{{% notice tip %}}
📸 **Screenshot to take:** SQS → **Create queue**: *Standard* type, the `...-dlq` name, *Encryption* = SSE-SQS.
{{% /notice %}}

![Creating a DLQ](/images/5-Workshop/web/sqs-create-dlq.png)

2. **Create queue** for `contractguard-dev-analysis-requests`: *Visibility timeout* = **15 minutes**, *Receive message wait time* = **20 seconds**, *Encryption* = SSE-SQS; **Dead-letter queue** → *Enabled*, pick `...-analysis-requests-dlq`, *Maximum receives* = **3** → **Create queue**. Repeat for the other 3 queues with the visibility timeouts in the table.

{{% notice tip %}}
📸 **Screenshot to take:** SQS → **Create queue** of a main queue: *Visibility timeout* 15 minutes, **Dead-letter queue** pointing to its `...-dlq`, *Maximum receives* = 3.
{{% /notice %}}

![Creating a main queue](/images/5-Workshop/web/sqs-create-main.png)

3. Open **Queues** filtered by `contractguard-dev`: 8 queues, *Encryption* = SSE-SQS.

{{% notice tip %}}
📸 **Screenshot to take:** SQS console → **Queues**, filtered by `contractguard-dev`: 4 main queues and 4 `-dlq` queues, *Encryption* = SSE-SQS.
{{% /notice %}}

![The web's eight SQS queues](/images/5-Workshop/web/web-queues.png)

#### Connect the API to SQS

The CDK stack imports the 4 queues by name and gives the API task role exactly the rights it needs:

| Queue | API right | Environment variable |
| --- | --- | --- |
| `analysis-requests`, `chat-requests`, `analysis-cancels` | Send messages | `Queues__AnalysisRequests`, `Queues__ChatRequests`, `Queues__AnalysisCancels` |
| `analysis-results` | Receive and delete messages | `Queues__AnalysisResults` |

The model joins the same 4 queues in 5.3.15. Never let two APIs read `analysis-results`: whichever deletes a message first
takes the other's result.
