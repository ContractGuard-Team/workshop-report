---
title: "Kết nối VPC với S3 và DynamoDB qua Gateway Endpoint"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.2.2. </b> "
---

Worker đọc/ghi S3 và DynamoDB liên tục. Gateway Endpoint thêm route tới prefix list của dịch vụ vào route table, nên lưu lượng đi trong mạng AWS thay vì qua Internet Gateway, và không tính phí. Endpoint S3 đã được wizard tạo ở 5.3.2.1; tạo thêm DynamoDB.

1. **VPC → Endpoints → Create endpoint**: *Name* = `contract-risk-dynamodb-gwe`, *Type* = **AWS services**, dịch vụ `com.amazonaws.ap-southeast-1.dynamodb` loại **Gateway**, VPC `contract-risk-vpc`, tích route table public, *Policy* = Full access → **Create endpoint**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC → **Create endpoint**: dịch vụ `...dynamodb` loại *Gateway* đã chọn, route table public đã tích.
{{% /notice %}}

![Tạo endpoint DynamoDB](/images/5-Workshop/model/endpoints-create.png)

2. Mở **Endpoints**: hai endpoint S3 và DynamoDB loại *Gateway*, trạng thái *Available*.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC console → **Endpoints**: hai endpoint `com.amazonaws.ap-southeast-1.s3` và `...dynamodb`, loại **Gateway**, trạng thái **Available**.
{{% /notice %}}

![Hai VPC Gateway Endpoint](/images/5-Workshop/5.3-Network-security/gateway-endpoints.png)

3. Mở route table public → tab **Routes**: hai dòng đích `pl-...` trỏ tới `vpce-...`, cùng route `0.0.0.0/0` → `igw-...`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC console → **Route tables** → route table public → tab **Routes**: hai dòng đích `pl-...` trỏ tới `vpce-...` cùng route `0.0.0.0/0` → `igw-...`.
{{% /notice %}}

![Route table có prefix list](/images/5-Workshop/5.3-Network-security/route-table-prefix-lists.png)
