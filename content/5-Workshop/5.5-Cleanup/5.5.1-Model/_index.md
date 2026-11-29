---
title: "Clean up the model"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.5.1. </b> "
---

1. **On EC2** (Session Manager), stop the data pipeline and the Docker stack:

```bash
cd /opt/contract-risk-management
sudo systemctl disable --now contract-data-collector contract-data-processor
docker compose down
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: `systemctl disable --now` of both services and `docker compose down` (containers *Removed*).
{{% /notice %}}

![Stopping the services on EC2](/images/5-Workshop/model/compose-down.png)

2. **CloudWatch → Alarms**: select the 3 `contract-risk-*` alarms → **Actions → Delete**; **SNS → Topics** → `contractguard-alerts` → **Delete**.

{{% notice tip %}}
📸 **Screenshot to take:** CloudWatch → the **Delete alarms** dialog with the 3 `contract-risk-*` alarms.
{{% /notice %}}

![Deleting alarms](/images/5-Workshop/model/alarms-delete.png)

3. **EC2 → Instances** → `contract-risk-ec2` → **Instance state → Terminate (delete) instance**.

4. **VPC → Your VPCs** → `contract-risk-vpc` → **Actions → Delete VPC** → type `delete`: the console also removes the subnet, route table, Internet Gateway, endpoints and Security Group.

5. **S3**: for `contract-risk-docs-...` and `contract-risk-legal-...` → **Empty** → type `permanently delete` → then **Delete** → type the bucket name.

6. **SQS**: delete the 8 `contract-risk-*` queues (select → **Delete** → type `confirm`).

7. **DynamoDB → Tables**: select the 2 `contract-risk-*` tables → **Delete** → type `confirm`.

{{% notice tip %}}
📸 **Screenshot to take:** A collage of the delete dialogs: EC2 *Terminate*, *Delete VPC*, *Delete bucket*, *Delete queue*, *Delete tables*.
{{% /notice %}}

![Resources cleaned up](/images/5-Workshop/5.10-Cleanup/cleanup-verify.png)

8. **Secrets Manager** → `contract-risk/prod/api-keys` → **Actions → Delete secret** → *Waiting period* = 7 days (the console minimum) → **Schedule deletion**. To delete at once, run the command below in CloudShell:

```bash
aws secretsmanager delete-secret --secret-id contract-risk/prod/api-keys --force-delete-without-recovery
```

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → the **Delete secret** dialog with the *Waiting period*.
{{% /notice %}}

![Deleting the secret](/images/5-Workshop/model/secret-delete.png)

9. **IAM → Roles** → `ContractRisk-EC2-Role` → **Delete** → type the role name: its inline policies and instance profile go with it.

{{% notice tip %}}
📸 **Screenshot to take:** IAM → the **Delete role** dialog for `ContractRisk-EC2-Role`.
{{% /notice %}}

![Deleting the IAM role](/images/5-Workshop/model/iam-role-delete.png)

10. **External services:** delete the Qdrant cluster, revoke the Gemini key in Google AI Studio, the Tavily key and the
   Langfuse keys (delete the Langfuse project if you no longer need it). The Supabase project is shared with Part A and
   deleted at the end of [5.5.2](../5.5.2-web/).