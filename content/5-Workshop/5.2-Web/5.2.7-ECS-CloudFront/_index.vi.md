---
title: "ECS Fargate, ALB và CloudFront (AWS CDK)"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.2.7. </b> "
---

Hạ tầng web được viết bằng AWS CDK (C#) trong `infra/cdk/`: `Program.cs` khai báo stack `ContractGuard-StagingAws`,
`AppStack.cs` tạo VPC, ALB, ECS Fargate, CloudFront, bucket site và import bucket tài liệu (5.2.6) + 4 queue (5.2.5).

#### Nội dung

- [5.2.7.1 Deploy stack web](5.2.7.1-deploy/)
- [5.2.7.2 Kết nối CloudFront với S3 và Google, kiểm tra API](5.2.7.2-connect/)
