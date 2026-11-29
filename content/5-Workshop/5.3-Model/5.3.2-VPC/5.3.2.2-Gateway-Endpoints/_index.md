---
title: "Connect the VPC to S3 and DynamoDB with Gateway Endpoints"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.2.2. </b> "
---

The worker reads/writes S3 and DynamoDB all the time. A Gateway Endpoint adds a route to the service's prefix list in the route table, so traffic stays inside the AWS network instead of the Internet Gateway, free of charge. The wizard in 5.3.2.1 already created the S3 endpoint; add DynamoDB.

1. **VPC → Endpoints → Create endpoint**: *Name* = `contract-risk-dynamodb-gwe`, *Type* = **AWS services**, the `com.amazonaws.ap-southeast-1.dynamodb` service of type **Gateway**, VPC `contract-risk-vpc`, tick the public route table, *Policy* = Full access → **Create endpoint**.

{{% notice tip %}}
📸 **Screenshot to take:** VPC → **Create endpoint**: the `...dynamodb` *Gateway* service selected, the public route table ticked.
{{% /notice %}}

![Creating the DynamoDB endpoint](/images/5-Workshop/model/endpoints-create.png)

2. Open **Endpoints**: the S3 and DynamoDB endpoints of type *Gateway*, state *Available*.

{{% notice tip %}}
📸 **Screenshot to take:** VPC console → **Endpoints**: the `com.amazonaws.ap-southeast-1.s3` and `...dynamodb` endpoints, type **Gateway**, state **Available**.
{{% /notice %}}

![Two VPC Gateway Endpoints](/images/5-Workshop/5.3-Network-security/gateway-endpoints.png)

3. Open the public route table → **Routes** tab: two `pl-...` destinations pointing to `vpce-...`, plus `0.0.0.0/0` → `igw-...`.

{{% notice tip %}}
📸 **Screenshot to take:** VPC console → **Route tables** → the public route table → **Routes** tab: two `pl-...` destinations to `vpce-...` plus the `0.0.0.0/0` → `igw-...` route.
{{% /notice %}}

![Route table with prefix lists](/images/5-Workshop/5.3-Network-security/route-table-prefix-lists.png)
