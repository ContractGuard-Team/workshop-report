---
title: "Amazon S3"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.2.6. </b> "
---

The documents bucket holds contract files and results. The API decides every key; the worker reads them from
`request.json` and never builds them:

| Prefix | Content | Written by | Read by |
| --- | --- | --- | --- |
| `quarantine/<user>/<upload>.<ext>` | Freshly uploaded, unchecked file | Browser (presigned POST) | Worker, deleted when done |
| `results/<job_id>/request.json` | Job ticket or chat question | API | Worker |
| `clean/<workspace>/<contract>/v<n>/source.<ext>` | Checked copy | Worker | API, file viewer |
| `results/<job_id>/extraction.json` | Analysis result | Worker | API |

#### Create the documents bucket

1. **Amazon S3 → Create bucket** → *General purpose*, *Bucket name* = `contractguard-dev-documents-<ACCOUNT_ID>`, Singapore region; keep **Block all public access** on, *Default encryption* = SSE-S3 → **Create bucket**.

{{% notice tip %}}
📸 **Screenshot to take:** S3 → **Create bucket**: the bucket name, *Block all public access* on, *Default encryption* = SSE-S3.
{{% /notice %}}

![Creating the documents bucket](/images/5-Workshop/web/s3-create-bucket.png)

2. Open the bucket → **Permissions → Bucket policy → Edit**, paste the policy that denies any non-HTTPS request (replace `<ACCOUNT_ID>`) → **Save changes**:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "DenyInsecureTransport", "Effect": "Deny", "Principal": "*", "Action": "s3:*",
    "Resource": ["arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>",
                 "arn:aws:s3:::contractguard-dev-documents-<ACCOUNT_ID>/*"],
    "Condition": {"Bool": {"aws:SecureTransport": "false"}}
  }]
}
```

{{% notice tip %}}
📸 **Screenshot to take:** S3 console → bucket `contractguard-dev-documents-...` → **Permissions** tab: *Block all public access* = **On** and the `DenyInsecureTransport` bucket policy.
{{% /notice %}}

![Web documents bucket](/images/5-Workshop/web/documents-bucket.png)

#### Connect S3 to the API and the browser

+ **API:** the stack imports the bucket by name, passes `Storage__BucketName` and grants the task role read/write. The
  API never receives the file: it issues a **presigned POST** (exact key only, 1 byte–20 MB, expiring after a few
  minutes) and time-limited read links for the file viewer.
+ **Browser:** POSTs the file straight to `quarantine/` from the CloudFront origin, so the bucket needs a **CORS** rule for
  that URL. The URL only exists after the deploy, so CORS is set in 5.2.7.2.
+ **Model:** reads `quarantine/` and `request.json`, writes `clean/` and `extraction.json` with the EC2 role (5.3.1.2, 5.3.15).
