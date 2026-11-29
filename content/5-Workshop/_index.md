---
title: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# Deploying ContractGuard AI on AWS: the contract analysis web app and the multi-agent AI system

#### Overview

This workshop rebuilds **the whole ContractGuard AI** in one AWS account, from preparing the account until the web app
and the model talk to each other, then tests it, cleans it up and records the demo.

| Part | You build | Services | Done on |
| --- | --- | --- | --- |
| **A. ContractGuard web (5.2)** | React front end and .NET API: sign-up, contract upload, results, chatbot, report export | Supabase, SES, Google OAuth, SQS, S3, ECS Fargate, ALB, CloudFront (AWS CDK) | Your computer: Git, Docker, Node.js, .NET SDK, AWS CLI |
| **B. AI model (5.3)** | 9 containers on EC2 and the legal data pipeline | VPC, EC2, S3, SQS, DynamoDB, Secrets Manager, Gemini, Supabase, Qdrant, Tavily, Langfuse | AWS CloudShell and Session Manager |

Each part starts with **Prerequisites** (including the IAM roles created up front), then one section per service:
**create** the service, then **connect** it to the component that uses it, with a check command. The two parts only
exchange data through S3 and SQS; section 5.3.15 plugs the model into the web's bucket and queues. Testing, clean-up and
the demo cover the whole system in 5.4–5.6.

#### FCAJ criteria map

| Criterion | Sections |
| --- | --- |
| Overview | [5.1](5.1-overview/), [5.2](5.2-web/), [5.3](5.3-model/) |
| Prerequisite | [5.2.1](5.2-web/5.2.1-prerequisite/), [5.3.1](5.3-model/5.3.1-prerequisite/) |
| Architecture & Data Flow | [5.1](5.1-overview/), [5.2](5.2-web/), [5.3](5.3-model/) |
| Step-by-step Lab Guide | [5.2.2](5.2-web/5.2.2-supabase/)–[5.2.7](5.2-web/5.2.7-ecs-cloudfront/), [5.3.2](5.3-model/5.3.2-vpc/)–[5.3.15](5.3-model/5.3.15-connect-web/) |
| Testing & Validation (logs, metrics, alerts) | [5.4](5.4-testing/) |
| Clean-up | [5.5](5.5-cleanup/) |
| Demo | [5.6](5.6-demo/) |

{{% notice warning %}}
Several resources are billed by the hour (EC2, Application Load Balancer, ECS Fargate). Do the lab in one or two days,
then clean up with [5.5](5.5-cleanup/). The cost estimate is in the [Proposal](../2-proposal/).
{{% /notice %}}

#### Contents

- [5.1 Workshop overview](5.1-overview/)
- [5.2 Part A: ContractGuard web](5.2-web/)
    - [5.2.1 Prerequisites](5.2-web/5.2.1-prerequisite/)
    - [5.2.2 Supabase PostgreSQL](5.2-web/5.2.2-supabase/)
    - [5.2.3 Amazon SES](5.2-web/5.2.3-ses/)
    - [5.2.4 Google OAuth](5.2-web/5.2.4-google-oauth/)
    - [5.2.5 Amazon SQS](5.2-web/5.2.5-sqs/)
    - [5.2.6 Amazon S3](5.2-web/5.2.6-s3/)
    - [5.2.7 ECS Fargate, ALB and CloudFront (AWS CDK)](5.2-web/5.2.7-ecs-cloudfront/)
- [5.3 Part B: AI model](5.3-model/)
    - [5.3.1 Prerequisites](5.3-model/5.3.1-prerequisite/)
    - [5.3.2 Amazon VPC](5.3-model/5.3.2-vpc/)
    - [5.3.3 Amazon EC2](5.3-model/5.3.3-ec2/)
    - [5.3.4 Amazon S3](5.3-model/5.3.4-s3/)
    - [5.3.5 Amazon SQS](5.3-model/5.3.5-sqs/)
    - [5.3.6 Amazon DynamoDB](5.3-model/5.3.6-dynamodb/)
    - [5.3.7 AWS Secrets Manager](5.3-model/5.3.7-secrets-manager/)
    - [5.3.8 Google Gemini API](5.3-model/5.3.8-gemini/)
    - [5.3.9 Supabase (legal store)](5.3-model/5.3.9-supabase/)
    - [5.3.10 Qdrant Cloud](5.3-model/5.3.10-qdrant/)
    - [5.3.11 Tavily](5.3-model/5.3.11-tavily/)
    - [5.3.12 Langfuse](5.3-model/5.3.12-langfuse/)
    - [5.3.13 Running the 9 services with Docker Compose](5.3-model/5.3.13-run-services/)
    - [5.3.14 Legal data pipeline](5.3-model/5.3.14-data-pipeline/)
    - [5.3.15 Connecting the model to the web](5.3-model/5.3.15-connect-web/)
- [5.4 Testing and validation](5.4-testing/)
    - [5.4.1 Alerts with CloudWatch and SNS](5.4-testing/5.4.1-alarms/)
    - [5.4.2 Testing on the web](5.4-testing/5.4.2-web/)
- [5.5 Clean-up](5.5-cleanup/)
    - [5.5.1 Clean up the model](5.5-cleanup/5.5.1-model/)
    - [5.5.2 Clean up the web](5.5-cleanup/5.5.2-web/)
- [5.6 Product demo](5.6-demo/)
- [5.7 Troubleshooting and lessons learned](5.7-troubleshooting/)
