---
title: "Deploy stack web"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.7.1. </b> "
---

Một lệnh `cdk deploy` tạo toàn bộ hạ tầng web: VPC, ALB nội bộ, ECS Fargate chạy API, CloudFront phục vụ giao diện từ S3 và chuyển `/api/*` vào ALB, cùng task role nối API với S3, SQS, SES và Secrets Manager. CDK cần build image Docker nên phần này chạy trên máy cá nhân.

1. Build giao diện (stack upload thư mục `frontend/build/client`), trong thư mục `ContractGuard`:

```bash
cd frontend && npm ci && npm run build && cd ..
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal sau `npm run build`: build thành công, thư mục `frontend/build/client` có `index.html` và `assets/`.
{{% /notice %}}

![Build giao diện](/images/5-Workshop/web/frontend-build.png)

2. Mở Docker Desktop rồi deploy. CDK liệt kê thay đổi IAM/Security Group và hỏi `Do you wish to deploy these changes (y/n)?`: gõ `y`. Lần đầu mất 15–25 phút.

```bash
cd infra/cdk && npx --yes aws-cdk@2.1149.0 deploy ContractGuard-StagingAws
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal cuối lệnh `cdk deploy`: dòng `✅ ContractGuard-StagingAws` và mục **Outputs** có `AppUrl`, `ApiLogGroup`, `TaskRoleArn`.
{{% /notice %}}

![Output của cdk deploy](/images/5-Workshop/web/cdk-deploy-outputs.png)

3. Ghi lại `AppUrl` (URL web, dạng `https://<id>.cloudfront.net`). Mở **CloudFormation → Stacks → ContractGuard-StagingAws**: *CREATE_COMPLETE*, tab **Resources** có CloudFront, Load Balancer, ECS Service.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudFormation console → stack `ContractGuard-StagingAws`: *Status* = **CREATE_COMPLETE**, tab **Resources** thấy `AWS::CloudFront::Distribution`, `AWS::ElasticLoadBalancingV2::LoadBalancer`, `AWS::ECS::Service`.
{{% /notice %}}

![Stack CloudFormation của web](/images/5-Workshop/web/cloudformation-stack.png)

4. Mở **ECS → Clusters** → cluster của stack → tab **Services**: service API *Active*, *Tasks* 1/1 running; mở task thấy *Platform* Linux/ARM64.

{{% notice tip %}}
📸 **Ảnh cần chụp:** ECS console → **Clusters** → cluster của stack → tab **Services**: service API *Status* = Active, *Tasks* = 1/1 running; mở task thấy *Platform* = Linux/ARM64.
{{% /notice %}}

![ECS service của API](/images/5-Workshop/web/ecs-service.png)
