---
title: "Workshop"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5. </b> "
---

# Triển khai ContractGuard AI trên AWS: web phân tích hợp đồng và hệ thống AI đa agent

#### Tổng quan

Workshop dựng lại **toàn bộ ContractGuard AI** trên một tài khoản AWS, từ lúc chuẩn bị tài khoản tới khi web và model nói
chuyện được với nhau, rồi kiểm thử, dọn dẹp và quay demo.

| Phần | Bạn dựng | Dịch vụ | Làm trên |
| --- | --- | --- | --- |
| **A. Web ContractGuard (5.2)** | Giao diện React và API .NET: đăng ký, upload hợp đồng, xem kết quả, chatbot, xuất báo cáo | Supabase, SES, Google OAuth, SQS, S3, ECS Fargate, ALB, CloudFront (AWS CDK) | Máy cá nhân: Git, Docker, Node.js, .NET SDK, AWS CLI |
| **B. Model AI (5.3)** | 9 container trên EC2 và data pipeline pháp luật | VPC, EC2, S3, SQS, DynamoDB, Secrets Manager, Gemini, Supabase, Qdrant, Tavily, Langfuse | AWS CloudShell và Session Manager |

Mỗi phần bắt đầu bằng **Điều kiện tiên quyết** (gồm tạo sẵn IAM role), sau đó mỗi dịch vụ một mục: **tạo** dịch vụ rồi
**kết nối** nó với thành phần dùng nó, kèm lệnh kiểm tra. Hai phần chỉ trao đổi qua S3 và SQS; mục 5.3.15 nối model vào
bucket và queue của web. Kiểm thử, dọn dẹp và demo gộp cho cả hệ thống ở 5.4–5.6.

#### Đối chiếu tiêu chí FCAJ

| Tiêu chí | Mục |
| --- | --- |
| Overview | [5.1](5.1-overview/), [5.2](5.2-web/), [5.3](5.3-model/) |
| Prerequisite | [5.2.1](5.2-web/5.2.1-prerequisite/), [5.3.1](5.3-model/5.3.1-prerequisite/) |
| Architecture & Data Flow | [5.1](5.1-overview/), [5.2](5.2-web/), [5.3](5.3-model/) |
| Step-by-step Lab Guide | [5.2.2](5.2-web/5.2.2-supabase/)–[5.2.7](5.2-web/5.2.7-ecs-cloudfront/), [5.3.2](5.3-model/5.3.2-vpc/)–[5.3.15](5.3-model/5.3.15-connect-web/) |
| Testing & Validation (logs, metrics, alerts) | [5.4](5.4-testing/) |
| Clean-up | [5.5](5.5-cleanup/) |
| Demo | [5.6](5.6-demo/) |

{{% notice warning %}}
Nhiều tài nguyên tính phí theo giờ (EC2, Application Load Balancer, ECS Fargate). Làm liền mạch trong 1–2 ngày rồi dọn
dẹp theo [5.5](5.5-cleanup/). Dự toán chi phí ở mục [Proposal](../2-proposal/).
{{% /notice %}}

#### Nội dung

- [5.1 Tổng quan workshop](5.1-overview/)
- [5.2 Phần A: Web ContractGuard](5.2-web/)
    - [5.2.1 Điều kiện tiên quyết](5.2-web/5.2.1-prerequisite/)
    - [5.2.2 Supabase PostgreSQL](5.2-web/5.2.2-supabase/)
    - [5.2.3 Amazon SES](5.2-web/5.2.3-ses/)
    - [5.2.4 Google OAuth](5.2-web/5.2.4-google-oauth/)
    - [5.2.5 Amazon SQS](5.2-web/5.2.5-sqs/)
    - [5.2.6 Amazon S3](5.2-web/5.2.6-s3/)
    - [5.2.7 ECS Fargate, ALB và CloudFront (AWS CDK)](5.2-web/5.2.7-ecs-cloudfront/)
- [5.3 Phần B: Model AI](5.3-model/)
    - [5.3.1 Điều kiện tiên quyết](5.3-model/5.3.1-prerequisite/)
    - [5.3.2 Amazon VPC](5.3-model/5.3.2-vpc/)
    - [5.3.3 Amazon EC2](5.3-model/5.3.3-ec2/)
    - [5.3.4 Amazon S3](5.3-model/5.3.4-s3/)
    - [5.3.5 Amazon SQS](5.3-model/5.3.5-sqs/)
    - [5.3.6 Amazon DynamoDB](5.3-model/5.3.6-dynamodb/)
    - [5.3.7 AWS Secrets Manager](5.3-model/5.3.7-secrets-manager/)
    - [5.3.8 Google Gemini API](5.3-model/5.3.8-gemini/)
    - [5.3.9 Supabase (kho pháp luật)](5.3-model/5.3.9-supabase/)
    - [5.3.10 Qdrant Cloud](5.3-model/5.3.10-qdrant/)
    - [5.3.11 Tavily](5.3-model/5.3.11-tavily/)
    - [5.3.12 Langfuse](5.3-model/5.3.12-langfuse/)
    - [5.3.13 Chạy 9 service bằng Docker Compose](5.3-model/5.3.13-run-services/)
    - [5.3.14 Data pipeline pháp luật](5.3-model/5.3.14-data-pipeline/)
    - [5.3.15 Kết nối model với web](5.3-model/5.3.15-connect-web/)
- [5.4 Kiểm thử và đo lường](5.4-testing/)
    - [5.4.1 Cảnh báo với CloudWatch và SNS](5.4-testing/5.4.1-alarms/)
    - [5.4.2 Kiểm thử trên web](5.4-testing/5.4.2-web/)
- [5.5 Dọn dẹp tài nguyên](5.5-cleanup/)
    - [5.5.1 Dọn phần Model](5.5-cleanup/5.5.1-model/)
    - [5.5.2 Dọn phần Web](5.5-cleanup/5.5.2-web/)
- [5.6 Minh chứng sản phẩm](5.6-demo/)
- [5.7 Sự cố và bài học kinh nghiệm](5.7-troubleshooting/)
