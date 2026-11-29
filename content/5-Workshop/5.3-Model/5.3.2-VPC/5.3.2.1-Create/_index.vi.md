---
title: "Tạo VPC, subnet và Security Group"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.2.1. </b> "
---

1. **VPC → Your VPCs → Create VPC** → **VPC and more**: *Name tag auto-generation* = `contract-risk`, *IPv4 CIDR* = `10.0.0.0/16`, *Number of AZs* = **1**, *public subnets* = **1**, *private subnets* = **0**, *NAT gateways* = **None**, *VPC endpoints* = **S3 Gateway**, bật *DNS hostnames* và *DNS resolution* → **Create VPC**. Không có NAT Gateway nên không tốn phí theo giờ.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC → **Create VPC** → *VPC and more*: phần preview bên phải thấy 1 public subnet, route table, Internet Gateway và endpoint S3.
{{% /notice %}}

![Tạo VPC bằng wizard](/images/5-Workshop/5.3-Network-security/vpc-create-wizard.png)

2. Mở VPC vừa tạo → tab **Resource map**: subnet public ở `ap-southeast-1a`, route table đi `0.0.0.0/0` qua Internet Gateway và tới endpoint S3.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC console → **Your VPCs** → chọn `contract-risk-vpc` → tab **Resource map**: thấy subnet, route table và Internet Gateway.
{{% /notice %}}

![Resource map của VPC](/images/5-Workshop/5.3-Network-security/vpc-resource-map.png)

3. **Subnets** → chọn subnet public của `contract-risk` → **Actions → Edit subnet settings** → tích **Enable auto-assign public IPv4 address** → **Save** (EC2 ra Internet mà không cần NAT).

{{% notice tip %}}
📸 **Ảnh cần chụp:** VPC console → **Subnets** → subnet public: CIDR `10.0.0.0/20`, AZ `ap-southeast-1a`, *Auto-assign public IPv4 address* = Yes.
{{% /notice %}}

![Subnet tự gán IP public](/images/5-Workshop/model/subnet-created.png)

4. **EC2 → Security Groups → Create security group**: *Name* = `contract-risk-ec2-sg`, VPC `contract-risk-vpc`. **Inbound rules**: để trống. **Outbound rules**: xóa dòng *All traffic*, thêm *HTTPS* 443, *Custom TCP* 6333 (REST API Qdrant Cloud), *HTTP* 80 (apt), đích `0.0.0.0/0` → **Create security group**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 console → **Security Groups** → `contract-risk-ec2-sg`: tab **Inbound rules** trống, tab **Outbound rules** chỉ có TCP 80, 443 và 6333.
{{% /notice %}}

![Security Group không có inbound](/images/5-Workshop/5.3-Network-security/security-group.png)

{{% notice info %}}
9 container nói chuyện với nhau qua Docker network `backend` bên trong máy, nên không cần mở cổng nào. Quản trị máy bằng
Session Manager, không cần SSH.
{{% /notice %}}
