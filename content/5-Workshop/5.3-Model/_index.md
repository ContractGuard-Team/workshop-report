---
title: "Part B: AI model"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

#### Overview

Part B deploys the AI system from the `contract-risk-management` repository on **one EC2 instance** in its own VPC: 9
Docker Compose containers and the 2 systemd services of the legal data pipeline. You build a network with no inbound
port, a least-privilege IAM role, SQS queues, S3 buckets, DynamoDB tables and a secret, then test the model **on its
own** by playing the web in CloudShell. The last step plugs the model into the web's bucket and queues from Part A and
tests end to end from the UI.

#### Architecture

![Part B architecture](/images/5-Workshop/model/model-architecture.png)

| Container | Role |
| --- | --- |
| `worker` | Long-polls SQS, holds the DynamoDB lease, downloads the file from S3, calls `input-processing` and `langgraph`, writes the result to S3, sends the result message, deletes the SQS message last. Separate processes handle chat and job cancellation |
| `input-processing` | File checks, PDF/DOCX text extraction, OCR of images/scanned PDFs (Vietnamese Tesseract), chunking that keeps source positions |
| `langgraph` | Orchestration: Agent 1 per chunk → aggregation → Agent 2 → Agent 3; risk score computed in Python; result schema checks |
| `agent-1/2/3` | Call Google Gemini (`gemini-3.5-flash-lite`) with their own prompts; Agents 2/3 call tools through MCP |
| `mcp` | Read-only tool gateway: `legal_search` (hybrid dense + sparse RAG, rerank), Supabase, reference S3, Tavily |
| `config` | Reads the JSON secret from Secrets Manager with the IAM role and gives each service only the keys it is allowed |
| `monitoring` | Receives every service's events, strips contract content and secrets, stores SQLite, computes metrics/alerts, exports traces to Langfuse |

#### Data flow

| # | Stage | Components |
| --- | --- | --- |
| 1 | Take work: long-poll `analysis-requests`, read `results/<job_id>/request.json` and the file in `quarantine/` | SQS, S3, `worker` |
| 2 | Hold the lease and record the job's current location (one row per contract) | DynamoDB `contract-risk-jobs` |
| 3 | Text extraction, OCR, chunking with source positions | `input-processing` |
| 4 | Agent 1 per chunk → aggregation → Agent 2 → Agent 3 | `langgraph`, `agent-1/2/3`, Gemini API |
| 5 | Legal and web lookup | `mcp` → Qdrant, Supabase, Tavily, reference S3 |
| 6 | Score, check the schema; write `clean/` + `extraction.json`; send `completed`; delete the `quarantine/` file; delete the message | `langgraph`, `worker`, S3, SQS |
| 7 | Record the final outcome (completed/failed/cancelled) | DynamoDB `contract-risk-job-events` |
| 8 | Events, metrics, alerts, traces | `monitoring` → Langfuse |
| 9 | Scheduled legal data collection | SQS `data-update` → collector → S3 + processor → Supabase, Qdrant |

#### Contents

- [5.3.1 Prerequisites](5.3.1-prerequisite/)
    - [5.3.1.1 Account, tools and external services](5.3.1-prerequisite/5.3.1.1-account-tools/)
    - [5.3.1.2 Create the EC2 IAM role](5.3.1-prerequisite/5.3.1.2-iam-role/)
- [5.3.2 Amazon VPC](5.3.2-vpc/)
    - [5.3.2.1 Create the VPC, subnet and Security Group](5.3.2-vpc/5.3.2.1-create/)
    - [5.3.2.2 Connect the VPC to S3 and DynamoDB with Gateway Endpoints](5.3.2-vpc/5.3.2.2-gateway-endpoints/)
- [5.3.3 Amazon EC2](5.3.3-ec2/)
    - [5.3.3.1 Launch EC2 with the role and connect with Session Manager](5.3.3-ec2/5.3.3.1-launch/)
    - [5.3.3.2 Install Docker, clone the source and create .env](5.3.3-ec2/5.3.3.2-install/)
- [5.3.4 Amazon S3](5.3.4-s3/)
- [5.3.5 Amazon SQS](5.3.5-sqs/)
- [5.3.6 Amazon DynamoDB](5.3.6-dynamodb/)
- [5.3.7 AWS Secrets Manager](5.3.7-secrets-manager/)
- [5.3.8 Google Gemini API](5.3.8-gemini/)
- [5.3.9 Supabase (legal store)](5.3.9-supabase/)
- [5.3.10 Qdrant Cloud](5.3.10-qdrant/)
- [5.3.11 Tavily](5.3.11-tavily/)
- [5.3.12 Langfuse](5.3.12-langfuse/)
- [5.3.13 Running the 9 services with Docker Compose](5.3.13-run-services/)
    - [5.3.13.1 Build, run and check readiness](5.3.13-run-services/5.3.13.1-build-run/)
    - [5.3.13.2 Enable the worker and try one job on its own queues](5.3.13-run-services/5.3.13.2-standalone-check/)
- [5.3.14 Legal data pipeline](5.3.14-data-pipeline/)
    - [5.3.14.1 Install the collector and processor with systemd](5.3.14-data-pipeline/5.3.14.1-install/)
    - [5.3.14.2 Trigger a collection through SQS and check the data](5.3.14-data-pipeline/5.3.14.2-trigger/)
- [5.3.15 Connecting the model to the web](5.3.15-connect-web/)
