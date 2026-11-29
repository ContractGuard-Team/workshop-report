---
title: "Workshop overview"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

#### The problem

Small and medium businesses sign many B2B contracts but rarely have a lawyer review every clause. ContractGuard lets a
user upload a contract (PDF or DOCX) to the web app and get back the list of clauses, the risks with verbatim quotes
and Vietnamese legal grounds, a 0–100 risk score, suggested clause rewrites, a chatbot about the contract and a
PDF/DOCX report.

#### Overall architecture

![ContractGuard AI architecture](/images/5-Workshop/5.1-Workshop-overview/architecture.png)

#### End-to-end flow of one contract

| # | Stage | Part | Components |
| --- | --- | --- | --- |
| 1 | The user opens the web app and signs in (email/password or Google) | Web | CloudFront → S3 (SPA), `/api/*` → ALB → ECS Fargate |
| 2 | The browser uploads the file straight to S3 with a presigned POST into `quarantine/` | Web | Documents bucket |
| 3 | The user declares the context; the API writes `results/<job_id>/request.json` and sends `analysis_requested` | Web | S3, SQS `analysis-requests` |
| 4 | The worker receives the message, takes a lease, downloads the file, calls file processing and LangGraph | Model | EC2, DynamoDB |
| 5 | Agent 1 splits clauses → Agent 2 scores risks (legal lookup through MCP) → Agent 3 suggests rewrites | Model | Gemini API, Qdrant, Supabase, Tavily |
| 6 | The worker sends `progress` after each step, writes `clean/` and `extraction.json`, sends `completed`, deletes the message | Model | S3, SQS `analysis-results` |
| 7 | The API reads the result, checks the schema and quotes, stores it; the results page shows it | Web | SQS, S3, Supabase (`app` schema) |
| 8 | Chatbot: the API sends `chat_requested`, agent 3 returns `chat_answered`; cancelling: `cancel_requested` | Both | SQS `chat-requests`, `analysis-cancels` |
| 9 | Observability: CloudWatch logs (API), Langfuse traces (agents), CloudWatch metrics and alarms | Both | CloudWatch, SNS, Langfuse |

#### Design principles

+ **The two parts only meet through S3 and SQS.** The web never calls the model directly; the model never touches the
  web database. Each side can stop, redeploy or scale on its own. Duplicate or late messages are ignored safely.
+ **No long-lived access keys.** ECS tasks use a task role, EC2 uses an instance role (IMDSv2). Secrets live in
  Secrets Manager or in an uncommitted `.env` file.
+ **No inbound port on servers.** The ALB sits in internal subnets that only CloudFront reaches; EC2 has no inbound
  rule and is managed through Session Manager.
+ **Model output is untrusted data.** The risk score is computed by code; schema and quotes are checked on both sides
  before anything is stored.

#### Time and cost

+ Time: about 4–6 hours (Part A ~2 hours, Part B ~3 hours, connection and testing ~1 hour). The first `cdk deploy`
  takes 15–25 minutes, downloading the models on EC2 takes 10–15 minutes.
+ Cost is mostly hourly: EC2, ALB, ECS Fargate. Gemini, Qdrant, Supabase, Tavily and Langfuse free tiers are enough
  for the lab.
