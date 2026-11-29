---
title: "Connect CloudFront to S3 and Google, check the API"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.7.2. </b> "
---

The CloudFront URL only exists after the deploy, so these two connections are made now. Every `cdk destroy` followed by a new deploy changes the URL and requires this page again.

1. **S3** → bucket `contractguard-dev-documents-...` → **Permissions → Cross-origin resource sharing (CORS) → Edit**, paste the rule below (replace `https://<id>.cloudfront.net` with `AppUrl`, no trailing `/`) → **Save changes**:

```json
[
  {
    "AllowedOrigins": ["https://<id>.cloudfront.net"],
    "AllowedMethods": ["POST", "GET", "HEAD"],
    "AllowedHeaders": ["*"],
    "ExposeHeaders": ["Accept-Ranges", "Content-Length", "Content-Range"]
  }
]
```

{{% notice tip %}}
📸 **Screenshot to take:** S3 console → bucket `contractguard-dev-documents-...` → **Permissions** → *Cross-origin resource sharing (CORS)*: `AllowedOrigins` is the CloudFront URL, methods POST/GET/HEAD.
{{% /notice %}}

![Documents bucket CORS](/images/5-Workshop/web/s3-cors.png)

2. **Google Cloud Console → APIs & Services → Credentials** → client `contractguard-lab-web` → *Authorized redirect URIs* → **Add URI** = `<AppUrl>/api/v1/auth/google/callback` → **Save**.

{{% notice tip %}}
📸 **Screenshot to take:** Google Cloud Console → client `contractguard-lab-web`: *Authorized redirect URIs* lists `https://<id>.cloudfront.net/api/v1/auth/google/callback`.
{{% /notice %}}

![Google redirect URI](/images/5-Workshop/web/google-redirect-uri.png)

3. Check the API behind the ALB: **EC2 → Target Groups** → the stack's target group → **Targets** tab: 1 *healthy* target.

4. Open `AppUrl` in a browser: the ContractGuard home page loads over HTTPS and **Sign up** works.

{{% notice tip %}}
📸 **Screenshot to take:** The browser on `https://<id>.cloudfront.net`: the ContractGuard home page, with the HTTPS padlock in the address bar.
{{% /notice %}}

![Web home page on CloudFront](/images/5-Workshop/web/app-landing.png)
