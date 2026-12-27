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

1. **CloudWatch → Alarms**: delete the 4 `contractguard-web-*` alarms; **SNS → Topics** → `contractguard-alerts` → **Delete**.

![Deleting alarms and the topic](/images/5-Workshop/web/web-alarms-delete.png)

2. Delete the CDK stack from your computer (removes CloudFront, the site bucket, ALB, ECS, the task role, the API log group and the VPC; CloudFront takes 5–15 minutes):

```bash
cd ContractGuard/infra/cdk
npx --yes aws-cdk@2.1149.0 destroy ContractGuard-StagingAws --force
```

![cdk destroy](/images/5-Workshop/web/cdk-destroy.png)

3. **S3** → `contractguard-dev-documents-...` (imported, so `cdk destroy` keeps it) → **Empty** → **Delete**.

![Deleting the documents bucket](/images/5-Workshop/web/s3-empty-delete.png)

4. **SQS**: delete the 8 `contractguard-dev-*` queues.

![Deleting queues](/images/5-Workshop/web/sqs-delete.png)

5. **Secrets Manager**: delete `contractguard/staging-aws/database` and `.../google` (as in 5.5.1). **SES → Identities**: select the 2 addresses → **Delete**.

![Deleting secrets and SES identities](/images/5-Workshop/web/secrets-ses-delete.png)

6. Remove the CDK bootstrap (skip if the account has other CDK projects): **ECR** → repository `cdk-hnb659fds-container-assets-...` → **Delete**; **S3** → `cdk-hnb659fds-assets-...` → **Empty** → **Delete**; **CloudFormation** → `CDKToolkit` → **Delete**.

![CDK bootstrap removed](/images/5-Workshop/web/cdk-bootstrap-removed.png)

7. **EC2 → Elastic IPs**: the list is empty (the lab allocates none; release any address you created while experimenting, since an unattached Elastic IP is billed).

![No Elastic IP left](/images/5-Workshop/web/elastic-ip-empty.png)

8. External services and your computer: delete the OAuth client (or *Shut down* the Google Cloud project), delete the Supabase project (**Project Settings → General → Delete project**), delete the budget if not needed, remove the `ContractGuard` folder and the `contractguard-migrate` Docker image.

![Web resources cleaned up](/images/5-Workshop/web/web-cleanup-verify.png)

#### 9. Check the costs

One day after cleaning up both parts, open Cost Explorer:

![Cost check](/images/5-Workshop/5.10-Cleanup/cost-explorer.png)
