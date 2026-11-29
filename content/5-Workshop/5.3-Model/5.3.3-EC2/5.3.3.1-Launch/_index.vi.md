---
title: "Khởi tạo EC2 gắn role và vào bằng Session Manager"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.3.1. </b> "
---

Cấu hình đề xuất: Ubuntu 24.04, **t3.xlarge** (4 vCPU, 16 GiB RAM: model embedding và reranker chạy CPU, mỗi tiến trình
nạp model khoảng 2,2 GB), ổ gp3 60 GB mã hóa (image + build cache + ~3,3 GB model). Chọn loại máy khác theo dự toán
chi phí của bạn nếu cần.

{{% notice warning %}}
`HttpPutResponseHopLimit=2` là bắt buộc. Với giá trị 1, máy host lấy được credential nhưng container Docker thì không
(`NoCredentialsError`), vì request IMDS từ container phải đi qua thêm một hop của bridge network.
{{% /notice %}}

1. **EC2 → Instances → Launch instances**: *Name* = `contract-risk-ec2`, AMI **Ubuntu Server 24.04 LTS** (64-bit x86), *Instance type* = **t3.xlarge**, *Key pair* = **Proceed without a key pair**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 → **Launch instances**: tên, AMI Ubuntu 24.04, `m7i-flex.large`, *Proceed without a key pair*.
{{% /notice %}}

![Thông số EC2](/images/5-Workshop/model/ec2-launch-basic.png)

2. **Network settings → Edit**: VPC `contract-risk-vpc`, subnet public, *Auto-assign public IP* = **Enable**, *Select existing security group* = `ContractRisk-Worker-SG`. **Configure storage**: 60 GiB **gp3**, **Encrypted**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 → **Launch instances** → *Network settings* (VPC, subnet, SG `ContractRisk-Worker-SG`) và *Configure storage* 60 GiB gp3 encrypted.
{{% /notice %}}

![Mạng và ổ đĩa của EC2](/images/5-Workshop/model/ec2-launch-network.png)

3. **Advanced details**: *IAM instance profile* = `ContractRisk-EC2-Role` (role tạo ở 5.3.1.2), *Metadata version* = **V2 only (token required)**, *Metadata response hop limit* = **2** → **Launch instance**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 → **Launch instances** → *Advanced details*: *IAM instance profile* = `ContractRisk-EC2-Role`, *Metadata version* = V2 only, *Metadata response hop limit* = 2.
{{% /notice %}}

![IMDSv2 và hop limit](/images/5-Workshop/5.5-Deploy-EC2/imds-settings.png)

4. Chờ instance *Running* và *Status check* 2/2; tab **Security** thấy role và Security Group.

{{% notice tip %}}
📸 **Ảnh cần chụp:** EC2 console → **Instances** → `contract-risk-ec2`: *Instance state* = Running, *Status check* = 2/2, tab **Security** thấy IAM role `ContractRisk-EC2-Role` và Security Group `ContractRisk-Worker-SG`.
{{% /notice %}}

![EC2 instance](/images/5-Workshop/5.5-Deploy-EC2/ec2-instance.png)

5. Chọn instance → **Connect** → tab **Session Manager** → **Connect**, rồi chuyển sang user `ubuntu`:

```bash
sudo su - ubuntu
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal Session Manager trên trình duyệt sau khi chạy `sudo su - ubuntu` và `whoami`.
{{% /notice %}}

![Kết nối Session Manager](/images/5-Workshop/5.5-Deploy-EC2/session-manager.png)
