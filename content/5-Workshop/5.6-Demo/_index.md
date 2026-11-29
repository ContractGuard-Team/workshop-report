---
title: "Product demo"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

{{% notice info %}}
✏️ **Fill in** the two links below. The CloudFront URL only lives while the stack runs, so **the video is the required
evidence**; the web link is a bonus. Under the FCAJ rules, no product demo means 0 points for the Demo item.
{{% /notice %}}

| Evidence | Link |
| --- | --- |
| 🌐 **Running ContractGuard web** |  `https://d14vjnvqmaba35.cloudfront.net` |
| 🎬 Part A demo video  | https://drive.google.com/drive/folders/12ivvaOez5WLkLUE4XYDcFWIr9Bj5g8ud |

{{% notice tip %}}
📸 **Screenshot to take:** The browser on `https://<id>.cloudfront.net`: the ContractGuard home page, with the HTTPS padlock.
{{% /notice %}}

![Running ContractGuard web](/images/5-Workshop/web/app-landing.png)

#### Recording script (7–9 minutes)

Record with OBS Studio or Xbox Game Bar (`Win + G`), at least 1080p, hiding every key, token, password and Account ID.

| Time | What to record |
| --- | --- |
| 0:00–0:45 | Architecture diagram, the flow web → SQS → worker → 3 agents → S3/SQS → web |
| 0:45–1:45 | AWS Console, web side: CloudFormation stack, ECS service 1/1 task, target group *healthy*, CloudFront |
| 1:45–2:30 | AWS Console, model side: EC2, Security Group with no inbound rule, VPC Endpoints, IAM role, `docker compose ps` with 9 healthy services |
| 2:30–5:00 | Browser: sign up, sign in, upload the sample contract, progress steps, the real result (score, risks, quotes, rewrites), chatbot, PDF report export |
| 5:00–6:30 | Agent logs on EC2, CloudWatch Logs Insights, the DynamoDB row, the Langfuse trace, the alarm list |
| 6:30–7:30 | One error scenario: cancelling an analysis, the sign-in loop returning 429, or a message landing in a DLQ |
