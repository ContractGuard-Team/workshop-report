---
title: "Launch EC2 with the role and connect with Session Manager"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.3.1. </b> "
---

Suggested configuration: Ubuntu 24.04, **t3.xlarge** (4 vCPU, 16 GiB RAM: the embedding and reranker models run on CPU
and each process loads about 2.2 GB of model), an encrypted 60 GB gp3 volume (images + build cache + ~3.3 GB of
models). Pick another instance type to match your cost estimate if needed.

{{% notice warning %}}
`HttpPutResponseHopLimit=2` is mandatory. With 1, the host gets credentials but Docker containers do not
(`NoCredentialsError`), because IMDS requests from a container cross one more hop through the bridge network.
{{% /notice %}}

1. **EC2 → Instances → Launch instances**: *Name* = `contract-risk-ec2`, AMI **Ubuntu Server 24.04 LTS** (64-bit x86), *Instance type* = **t3.xlarge**, *Key pair* = **Proceed without a key pair**.

{{% notice tip %}}
📸 **Screenshot to take:** EC2 → **Launch instances**: name, Ubuntu 24.04 AMI, `m7i-flex.large`, *Proceed without a key pair*.
{{% /notice %}}

![EC2 settings](/images/5-Workshop/model/ec2-launch-basic.png)

2. **Network settings → Edit**: VPC `contract-risk-vpc`, the public subnet, *Auto-assign public IP* = **Enable**, *Select existing security group* = `ContractRisk-Worker-SG`. **Configure storage**: 60 GiB **gp3**, **Encrypted**.

{{% notice tip %}}
📸 **Screenshot to take:** EC2 → **Launch instances** → *Network settings* (VPC, subnet, `ContractRisk-Worker-SG`) and *Configure storage* 60 GiB gp3 encrypted.
{{% /notice %}}

![EC2 network and storage](/images/5-Workshop/model/ec2-launch-network.png)

3. **Advanced details**: *IAM instance profile* = `ContractRisk-EC2-Role` (the role from 5.3.1.2), *Metadata version* = **V2 only (token required)**, *Metadata response hop limit* = **2** → **Launch instance**.

{{% notice tip %}}
📸 **Screenshot to take:** EC2 → **Launch instances** → *Advanced details*: *IAM instance profile* = `ContractRisk-EC2-Role`, *Metadata version* = V2 only, *Metadata response hop limit* = 2.
{{% /notice %}}

![IMDSv2 and hop limit](/images/5-Workshop/5.5-Deploy-EC2/imds-settings.png)

4. Wait for *Running* and *Status check* 2/2; the **Security** tab shows the role and the Security Group.

{{% notice tip %}}
📸 **Screenshot to take:** EC2 console → **Instances** → `contract-risk-ec2`: *Instance state* = Running, *Status check* = 2/2, the **Security** tab shows the `ContractRisk-EC2-Role` IAM role and the `contract-risk-ec2-sg` Security Group.
{{% /notice %}}

![EC2 instance](/images/5-Workshop/5.5-Deploy-EC2/ec2-instance.png)

5. Select the instance → **Connect** → **Session Manager** tab → **Connect**, then switch to the `ubuntu` user:

```bash
sudo su - ubuntu
```

{{% notice tip %}}
📸 **Screenshot to take:** The browser Session Manager terminal after `sudo su - ubuntu` and `whoami`.
{{% /notice %}}

![Session Manager connection](/images/5-Workshop/5.5-Deploy-EC2/session-manager.png)
