---
title: "ECS Fargate, ALB and CloudFront (AWS CDK)"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.2.7. </b> "
---

The web infrastructure is written with AWS CDK (C#) in `infra/cdk/`: `Program.cs` declares the
`ContractGuard-StagingAws` stack, `AppStack.cs` creates the VPC, ALB, ECS Fargate, CloudFront and site bucket, and
imports the documents bucket (5.2.6) and the 4 queues (5.2.5).

#### Contents

- [5.2.7.1 Deploy the web stack](5.2.7.1-deploy/)
- [5.2.7.2 Connect CloudFront to S3 and Google, check the API](5.2.7.2-connect/)
