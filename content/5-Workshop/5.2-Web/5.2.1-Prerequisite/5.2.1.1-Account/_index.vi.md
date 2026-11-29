---
title: "Tài khoản AWS, region và ngân sách"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.1.1. </b> "
---

+ Một tài khoản AWS dùng riêng cho bài lab. **Không dùng tài khoản root**: tạo một user trong IAM Identity Center
  (hoặc IAM user) có policy **AdministratorAccess** cho thời gian làm lab. CDK cần quyền rộng vì bước bootstrap tạo
  IAM role, bucket S3, repository ECR và stack CloudFormation; stack web tạo VPC, ALB, ECS, CloudFront.
+ Region khuyến nghị: **ap-southeast-1 (Singapore)**. Mọi lệnh và stack trong workshop dùng region này.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Góc trên bên phải AWS Console, menu region đang chọn **Asia Pacific (Singapore) ap-southeast-1**.
{{% /notice %}}

![Chọn region Singapore](/images/5-Workshop/5.2-Prerequisite/region.png)

#### Cảnh báo chi phí

Vào **Billing and Cost Management → Budgets → Create budget**, chọn mẫu *Monthly cost budget*, đặt số tiền theo
ngân sách của bạn và email nhận cảnh báo ở 50% và 80%. Budget dùng chung cho cả hai phần.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Billing and Cost Management → **Budgets**: budget vừa tạo với ngưỡng cảnh báo 50% và 80%.
{{% /notice %}}

![AWS Budgets](/images/5-Workshop/5.2-Prerequisite/budget.png)
