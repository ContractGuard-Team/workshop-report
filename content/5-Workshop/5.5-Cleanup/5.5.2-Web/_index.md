---
title: "Clean up the web"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.5.2. </b> "
---

{{% notice warning %}}
Do this **after** Part B is finished and cleaned up with [5.5.1](../5.5.1-model/): the model uses the
web's bucket and queues. Console deletions and `cdk destroy --force` cannot be undone; check the names before deleting.
{{% /notice %}}

1. **CloudWatch → Alarms**: delete the 5 `contractguard-web-*` alarms and the `contractguard-api-errors` metric filter on the API log group; **SNS → Topics** → `contractguard-alerts` → **Delete**.

{{% notice tip %}}
📸 **Screenshot to take:** CloudWatch with no alarm left; SNS without the `contractguard-alerts` topic.
{{% /notice %}}

![Deleting alarms and the topic](/images/5-Workshop/web/web-alarms-delete.png)

2. Delete the CDK stack from your computer (removes CloudFront, the site bucket, ALB, ECS, the task role, the API log group and the VPC; CloudFront takes 5–15 minutes):

```bash
cd ContractGuard/infra/cdk
npx --yes aws-cdk@2.1149.0 destroy ContractGuard-StagingAws --force
```

{{% notice tip %}}
📸 **Screenshot to take:** The terminal after `cdk destroy`: the `✅ ContractGuard-StagingAws: destroyed` line.
{{% /notice %}}

![cdk destroy](/images/5-Workshop/web/cdk-destroy.png)

3. **S3** → `contractguard-dev-documents-...` (imported, so `cdk destroy` keeps it) → **Empty** → **Delete**.

{{% notice tip %}}
📸 **Screenshot to take:** S3 → the **Empty bucket** / **Delete bucket** dialog for `contractguard-dev-documents-...`.
{{% /notice %}}

![Deleting the documents bucket](/images/5-Workshop/web/s3-empty-delete.png)

4. **SQS**: delete the 8 `contractguard-dev-*` queues.

{{% notice tip %}}
📸 **Screenshot to take:** SQS → the **Delete queue** dialog of a `contractguard-dev-*` queue.
{{% /notice %}}

![Deleting queues](/images/5-Workshop/web/sqs-delete.png)

5. **Secrets Manager**: delete `contractguard/staging-aws/database` and `.../google` (as in 5.5.1). **SES → Identities**: select every verified address → **Delete**. Deleted secrets wait 7–30 days before they are gone; until then `aws secretsmanager restore-secret` brings one back.

{{% notice tip %}}
📸 **Screenshot to take:** A collage: Secrets Manager without `contractguard/*` secrets (or *Scheduled for deletion*), SES with no identity.
{{% /notice %}}

![Deleting secrets and SES identities](/images/5-Workshop/web/secrets-ses-delete.png)

6. Remove the CDK bootstrap (skip if the account has other CDK projects): **ECR** → repository `cdk-hnb659fds-container-assets-...` → **Delete**; **S3** → `cdk-hnb659fds-assets-...` → **Empty** → **Delete**; **CloudFormation** → `CDKToolkit` → **Delete**.

{{% notice tip %}}
📸 **Screenshot to take:** CloudFormation console: the `CDKToolkit` stack in **DELETE_COMPLETE** (with the *Deleted* filter on).
{{% /notice %}}

![CDK bootstrap removed](/images/5-Workshop/web/cdk-bootstrap-removed.png)

7. **EC2 → Elastic IPs**: the list is empty (the lab allocates none; release any address you created while experimenting, since an unattached Elastic IP is billed).

{{% notice tip %}}
📸 **Screenshot to take:** EC2 → **Elastic IPs**: no address.
{{% /notice %}}

![No Elastic IP left](/images/5-Workshop/web/elastic-ip-empty.png)

8. External services and your computer: delete the OAuth client (or *Shut down* the Google Cloud project), delete the Supabase project (**Project Settings → General → Delete project**), delete the budget if not needed, remove the `ContractGuard` folder and the `contractguard-migrate` Docker image.

{{% notice tip %}}
📸 **Screenshot to take:** A collage: CloudFormation without `ContractGuard-StagingAws` and `CDKToolkit`, S3 without `contractguard-dev-documents-...`, SQS without `contractguard-dev-*` queues.
{{% /notice %}}

![Web resources cleaned up](/images/5-Workshop/web/web-cleanup-verify.png)

#### 9. Check the costs

One day after cleaning up both parts, open Cost Explorer:

{{% notice tip %}}
📸 **Screenshot to take:** Billing → **Cost Explorer** (or **Bills**) one day after the clean-up: cost per service no longer grows.
{{% /notice %}}

![Cost check](/images/5-Workshop/5.10-Cleanup/cost-explorer.png)
