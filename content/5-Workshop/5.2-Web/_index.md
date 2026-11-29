---
title: "Part A: ContractGuard web"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

#### Overview

Part A deploys the ContractGuard web app with **AWS CDK (C#)** from the `ContractGuard` repository: the React front end
is built into static files on S3 + CloudFront, the ASP.NET Core API runs on **ECS Fargate (ARM64)** behind an internal
Application Load Balancer. The database is PostgreSQL on Supabase, account emails go through **Amazon SES**, Google
sign-in uses OAuth. The documents bucket and the 4 SQS queues are the "contract" with Part B, so they are created first
and the CDK stack only imports them.

At the end of Part A you have a working `https://<id>.cloudfront.net` URL: sign up, sign in, upload a contract and send
an analysis request to SQS. Real analysis results arrive in Part B; until then you check the results page with a
"fake worker" that sends a sample result.

#### Architecture

{{% notice tip %}}
📸 **Screenshot to take:** The Part A architecture diagram (CloudFront, S3, ALB, ECS Fargate, documents S3, SQS, Supabase, SES, Secrets Manager, CloudWatch). Draw it in draw.io with the AWS Architecture Icons and export a PNG.
{{% /notice %}}

![Part A architecture](/images/5-Workshop/web/web-architecture.png)

| Component | Configuration | Why |
| --- | --- | --- |
| Amazon CloudFront | One distribution, `/*` → S3, `/api/*` → VPC origin; HTTPS enforced; a CloudFront Function maps SPA routes to `index.html` | One origin for the browser, so the session cookie needs no CORS; free TLS on the `cloudfront.net` domain |
| S3 (site) | Public access blocked, read only by CloudFront through OAC, `assets/` cached 1 year, `index.html` never cached | SPA hosting without servers; a deploy never leaves browsers on a stale build |
| Application Load Balancer | Internal, in isolated subnets, port 80 only from the `cloudfront.origin-facing` prefix list | Nobody calls the API directly from the Internet |
| ECS Fargate | 1 task 0.5 vCPU / 1 GB ARM64, public subnet with a public IP, Security Group open only to the ALB; automatic rollback when a task never gets healthy | No NAT Gateway (~40 USD/month); ARM is cheaper than x86 |
| Amazon ECR | CDK builds the API image from `backend/Dockerfile` and pushes it to the asset repository | No registry to run yourself |
| Secrets Manager | `contractguard/staging-aws/database`, `contractguard/staging-aws/google`, injected by ECS as environment variables | Passwords never pass through CloudFormation or Git |
| S3 (documents) + SQS | Created with the CLI in 5.2.2 and imported; the task role may only read/write the bucket, send to 3 queues and consume the results queue | Shared with Part B; `cdk destroy` keeps the data |
| Amazon SES | Verification, password reset and invitation emails; the sandbox only sends to verified addresses | No SMTP server to run |
| CloudWatch | API logs (2-week retention), ALB/ECS/SQS metrics, alarms through SNS | Observability and alerting |

#### Data flow

| # | Stage | Data |
| --- | --- | --- |
| 1 | The browser loads the SPA from CloudFront and calls `GET /api/v1/auth/csrf` for an anti-CSRF token | `Secure`, `HttpOnly` session cookie |
| 2 | Sign-up → the API stores the user in `app.user_account` and sends a verification email through SES | |
| 3 | Upload: `POST /api/v1/uploads` returns a presigned POST (≤ 20 MB, PDF/DOCX only, checked by extension and binary signature) → the browser POSTs straight to `quarantine/<user>/<upload>.<ext>` | The file never goes through the API |
| 4 | Context form (own party, contract type, personal data…) → the API creates `app.analysis_run`, writes `results/<job_id>/request.json`, sends `analysis_requested` | |
| 5 | The API long-polls `analysis-results`: `progress` updates the step, `completed` → read `extraction.json`, check schema + quotes, store `app.clause`, `app.finding`; `failed` → show the error | No pickup within 10 minutes, or no message for 20 minutes, and the API marks the job `failed` |
| 6 | Chat: `chat_requested` to `chat-requests`, waits up to 3 minutes for `chat_answered`; Cancel: `cancel_requested` to `analysis-cancels` | |

#### Contents

- [5.2.1 Prerequisites](5.2.1-prerequisite/)
    - [5.2.1.1 AWS account, region and budget](5.2.1-prerequisite/5.2.1.1-account/)
    - [5.2.1.2 Tools, external accounts and source code](5.2.1-prerequisite/5.2.1.2-tools-source/)
    - [5.2.1.3 IAM permissions and the deploy roles (CDK bootstrap)](5.2.1-prerequisite/5.2.1.3-iam-roles/)
- [5.2.2 Supabase PostgreSQL](5.2.2-supabase/)
    - [5.2.2.1 Create the Supabase project](5.2.2-supabase/5.2.2.1-create/)
    - [5.2.2.2 Connect the API to Supabase](5.2.2-supabase/5.2.2.2-connect/)
- [5.2.3 Amazon SES](5.2.3-ses/)
- [5.2.4 Google OAuth](5.2.4-google-oauth/)
- [5.2.5 Amazon SQS](5.2.5-sqs/)
- [5.2.6 Amazon S3](5.2.6-s3/)
- [5.2.7 ECS Fargate, ALB and CloudFront (AWS CDK)](5.2.7-ecs-cloudfront/)
    - [5.2.7.1 Deploy the web stack](5.2.7-ecs-cloudfront/5.2.7.1-deploy/)
    - [5.2.7.2 Connect CloudFront to S3 and Google, check the API](5.2.7-ecs-cloudfront/5.2.7.2-connect/)
