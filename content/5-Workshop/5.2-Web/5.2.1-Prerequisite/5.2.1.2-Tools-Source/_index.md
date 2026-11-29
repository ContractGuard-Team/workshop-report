---
title: "Tools, external accounts and source code"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.1.2. </b> "
---

#### Tools on your computer

CDK has to build a Docker image and the front end, so Part A runs on your own computer (CloudShell has no Docker). On
Windows use **Git Bash**; on macOS/Linux use Terminal.

| Tool | Version | Used for |
| --- | --- | --- |
| Git | any | Clone the `ContractGuard` repository |
| Docker Desktop (or Docker Engine) | running, with `buildx` | CDK builds the ARM64 API image; database migration |
| Node.js | 24 (matches `frontend/.nvmrc`) | Build the front end, run the CDK CLI with `npx` |
| .NET SDK | 10.0.402 or later (`backend/global.json`) | The CDK app is written in C# |
| AWS CLI | v2 | Create resources, read outputs |
| AWS CDK CLI | 2.1149.0, run through `npx`, no global install | `bootstrap`, `deploy`, `destroy` |

Sign the AWS CLI in with temporary credentials (no long-lived access key):

```bash
aws configure sso          # IAM Identity Center; or "aws login" on recent AWS CLI versions
export AWS_PROFILE=<your-profile>
aws sts get-caller-identity
```

Check the tools:

```bash
git --version
docker version --format 'Docker server {{.Server.Version}}'
node --version             # v24.x
dotnet --version           # 10.0.402 or later
aws --version              # aws-cli/2.x
npx --yes aws-cdk@2.1149.0 --version
```

{{% notice tip %}}
📸 **Screenshot to take:** Terminal/Git Bash after the tool checks and `aws sts get-caller-identity` (hide the Account ID if you prefer).
{{% /notice %}}

![Tool versions](/images/5-Workshop/web/tools-versions.png)

#### External accounts

| Service | What you need | Used in |
| --- | --- | --- |
| GitHub | Access to clone the `ContractGuard` (web) and `contract-risk-management` (model) repositories | Both parts |
| Supabase | One project (Free plan) and its database password. **Shared** by both parts: the web uses the `app` schema, the legal store uses the `public.legal_*` tables | 5.2.2, Part B |
| Google Cloud | A project to create the OAuth client (Google sign-in) | 5.2.4 |
| Email | One sender address and at least one test user address; the SES sandbox only sends to verified addresses | 5.2.3 |

#### Get the web source and point it at your account

1. Clone the web repository (Git Bash/Terminal):

```bash
git clone https://github.com/<ORG>/ContractGuard.git
cd ContractGuard
```

2. Open the `ContractGuard` folder in VS Code. In `infra/cdk/Program.cs` replace the original Account ID (the 12 digits on the two `Account = "..."` lines) with yours. In `infra/cdk/AppStack.cs` replace the Account ID in the `DevBucket` and `DevQueuePrefix` constants and set `EmailSender` to the sender address you will verify in 5.2.3. Save, do not commit.

{{% notice tip %}}
📸 **Screenshot to take:** VS Code → **Source Control**: the diff of `Program.cs` and `AppStack.cs` with your Account ID and email (hide the Account ID if you prefer).
{{% /notice %}}

![Editing the CDK source](/images/5-Workshop/web/cdk-source-edit.png)
