---
title: "Amazon S3"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.3.4. </b> "
---

#### Create the buckets

`contract-risk-docs-*` holds contract files and results in the `quarantine/`, `clean/`, `results/<job_id>/` layout.
`contract-risk-legal-*` holds original legal documents under the `legal/` prefix. Both block public access, use
SSE-S3 encryption (the default) and reject any request that does not use HTTPS.

1. **S3 → Create bucket**: `contract-risk-docs-<ACCOUNT_ID>`, Singapore region, keep **Block all public access** on, *Default encryption* = SSE-S3 → **Create bucket**. Repeat for `contract-risk-legal-<ACCOUNT_ID>`.

{{% notice tip %}}
📸 **Screenshot to take:** S3 console → **Buckets**: the `contract-risk-docs-...` and `contract-risk-legal-...` buckets in Asia Pacific (Singapore).
{{% /notice %}}

![Two S3 buckets](/images/5-Workshop/5.4-Data-services/s3-buckets.png)

2. For each bucket: **Permissions → Bucket policy → Edit**, paste the policy that denies non-HTTPS requests (replace `<BUCKET>` with the bucket name) → **Save changes**:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyInsecureTransport", "Effect": "Deny", "Principal": "*", "Action": "s3:*",
    "Resource": ["arn:aws:s3:::<BUCKET>", "arn:aws:s3:::<BUCKET>/*"],
    "Condition": {"Bool": {"aws:SecureTransport": "false"}}
  }]
}
```

{{% notice tip %}}
📸 **Screenshot to take:** Bucket `contract-risk-docs-...` → **Permissions** tab: *Block all public access* = **On** and the `DenyInsecureTransport` bucket policy.
{{% /notice %}}

![Block public access](/images/5-Workshop/5.4-Data-services/s3-block-public.png)

3. (Cost optimisation) bucket `contract-risk-docs-...` → **Management → Create lifecycle rule**: *Name* = `expire-quarantine`, *Prefix* = `quarantine/`, *Expire current versions of objects* after **7** days → **Create rule**.

{{% notice tip %}}
📸 **Screenshot to take:** S3 console → `contract-risk-docs-...` → **Management** → *Lifecycle rules*: rule `expire-quarantine`, prefix `quarantine/`, 7 days.
{{% /notice %}}

![Lifecycle rule](/images/5-Workshop/model/s3-lifecycle.png)

#### Connect S3 to EC2

The worker reads contract files in `contract-risk-docs-*` and writes results; MCP and the data pipeline use
`contract-risk-legal-*`. Traffic goes through the S3 Gateway Endpoint (5.3.2.2); the rights come from the role's
`ReadJobInputs`, `WriteJobOutputs`, `RemoveQuarantined` and `LegalBucket*` statements (5.3.1.2).

1. **On EC2**, write the bucket names into `.env`:

```bash
source ~/cr.env
set_env WORKER_INPUT_BUCKET "contract-risk-docs-$ACCOUNT_ID"
set_env WORKER_OUTPUT_BUCKET "contract-risk-docs-$ACCOUNT_ID"
set_env WORKER_OUTPUT_PREFIX results
set_env MCP_S3_BUCKETS "contract-risk-legal-$ACCOUNT_ID"
set_env DATA_S3_BUCKET "contract-risk-legal-$ACCOUNT_ID"
set_env DATA_S3_PREFIX legal
```

2. Check the connection of the **web S3** to the **worker** and **MCP**: the worker reads the `quarantine/` file and the `request.json` ticket and writes `clean/` and `extraction.json`; MCP (the `partner_document` tool) reads the job's original document. Capture it once the services run (5.3.13) and the worker points at the web bucket (5.3.15).

{{% notice tip %}}
📸 **Screenshot to take:** The check that the worker and MCP reach the documents bucket (e.g. `docker compose exec -T worker python -m workers --check-config` with no error and an MCP `partner_document` log line reading the file), with the bucket in the S3 console.
{{% /notice %}}

![Web S3 connected to the worker and MCP](/images/5-Workshop/model/s3-web-worker-mcp.png)

3. Check the connection of the **model S3** (`contract-risk-legal-*`) to **MCP**: MCP lists and reads the original legal texts through the read-only `s3_list_objects`/`s3_get_object` tools.

{{% notice tip %}}
📸 **Screenshot to take:** The `deploy.sh` log with the `MCP S3 read-only access OK` line (preflight from the `mcp` container), with the `contract-risk-legal-...` bucket in the S3 console.
{{% /notice %}}

![Model S3 connected to MCP](/images/5-Workshop/model/s3-legal-mcp.png)
