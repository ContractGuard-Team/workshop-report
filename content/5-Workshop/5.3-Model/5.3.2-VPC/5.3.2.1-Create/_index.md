---
title: "Create the VPC, subnet and Security Group"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.2.1. </b> "
---

1. **VPC → Your VPCs → Create VPC** → **VPC and more**: *Name tag auto-generation* = `contract-risk`, *IPv4 CIDR* = `10.0.0.0/16`, *Number of AZs* = **1**, *public subnets* = **1**, *private subnets* = **0**, *NAT gateways* = **None**, *VPC endpoints* = **S3 Gateway**, *DNS hostnames* and *DNS resolution* on → **Create VPC**. No NAT Gateway, so no hourly charge.

![Creating the VPC with the wizard](/images/5-Workshop/5.3-Network-security/vpc-create-wizard.png)

2. Open the new VPC → **Resource map** tab: the public subnet in `ap-southeast-1a`, the route table to `0.0.0.0/0` through the Internet Gateway and to the S3 endpoint.

![VPC resource map](/images/5-Workshop/5.3-Network-security/vpc-resource-map.png)

3. **Subnets** → select the `contract-risk` public subnet → **Actions → Edit subnet settings** → tick **Enable auto-assign public IPv4 address** → **Save** (EC2 reaches the Internet without NAT).

![Subnet with auto-assigned public IPs](/images/5-Workshop/model/subnet-created.png)

4. **EC2 → Security Groups → Create security group**: *Name* = `contract-risk-ec2-sg`, VPC `contract-risk-vpc`. **Inbound rules**: none. **Outbound rules**: delete *All traffic*, add *HTTPS* 443, *Custom TCP* 6333 (the Qdrant Cloud REST API), *HTTP* 80 (apt), destination `0.0.0.0/0` → **Create security group**.

![Security Group with no inbound rule](/images/5-Workshop/5.3-Network-security/security-group.png)

{{% notice info %}}
The 9 containers talk to each other over the `backend` Docker network inside the host, so no port needs opening. The
instance is managed through Session Manager, no SSH.
{{% /notice %}}
