---
title: "Amazon SES"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.2.3. </b> "
---

The API sends verification, password reset and invitation emails through SES. A new account is in the **SES sandbox**: it only sends to verified addresses, so verify the sender and every test user address.

#### Verify the sender and recipient addresses

1. **Amazon SES → Configuration → Identities → Create identity** → *Email address* → enter the sender (the `EmailSender` from 5.2.1.2) → **Create identity**. Repeat for the test user email.

{{% notice tip %}}
📸 **Screenshot to take:** SES → **Create identity**: *Email address* selected, the email filled in.
{{% /notice %}}

![Creating an SES identity](/images/5-Workshop/web/ses-create-identity.png)

2. Open each mailbox and click the *Email Address Verification Request* link. Back in **Identities**, both show *Identity status* = **Verified**.

{{% notice tip %}}
📸 **Screenshot to take:** Amazon SES console → **Identities**: both email addresses with *Identity status* = **Verified**.
{{% /notice %}}

![Verified SES identities](/images/5-Workshop/web/ses-identities.png)

#### Connect the API to SES

The API needs no SMTP server or access key. The CDK stack connects the API to SES like this (nothing to do):

| Stack setting | Effect |
| --- | --- |
| `Email__Provider = ses`, `Email__FromAddress = EmailSender` | The API sends through the SES API with the task role |
| The task role gets `ses:SendEmail` with the condition `ses:FromAddress = EmailSender` | It can only send from the verified address |
| `Email__FrontendBaseUrl = the CloudFront URL` | Links in emails point to the web app |

Checked in 5.4.2: signing up must deliver a verification email.
