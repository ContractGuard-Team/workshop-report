---
title: "Amazon VPC"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.2. </b> "
---

Mục này dựng mạng cho EC2: một VPC với subnet đi ra Internet qua Internet Gateway, Security Group **không mở cổng inbound nào**, hai VPC Gateway Endpoint để lưu lượng S3/DynamoDB không đi qua Internet. Chạy mọi lệnh trong CloudShell.

#### Nội dung

- [5.3.2.1 Tạo VPC, subnet và Security Group](5.3.2.1-create/)
- [5.3.2.2 Kết nối VPC với S3 và DynamoDB qua Gateway Endpoint](5.3.2.2-gateway-endpoints/)
