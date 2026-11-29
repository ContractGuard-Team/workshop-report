---
title: "Amazon VPC"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.2. </b> "
---

This section builds the EC2 network: a VPC whose subnet reaches the Internet through an Internet Gateway, a Security Group with **no inbound port**, two VPC Gateway Endpoints so S3/DynamoDB traffic stays off the Internet. Run every command in CloudShell.

#### Contents

- [5.3.2.1 Create the VPC, subnet and Security Group](5.3.2.1-create/)
- [5.3.2.2 Connect the VPC to S3 and DynamoDB with Gateway Endpoints](5.3.2.2-gateway-endpoints/)
