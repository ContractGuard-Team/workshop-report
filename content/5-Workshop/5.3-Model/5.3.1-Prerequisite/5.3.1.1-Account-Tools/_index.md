---
title: "Account, tools and external services"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.1.1. </b> "
---

#### AWS account, region and IAM permissions

+ The same account and **ap-southeast-1** region as Part A (budget created in [5.2.1](../../../5.2-web/5.2.1-prerequisite/)).
+ The lab user needs rights on the services below; for the lab, reuse the **AdministratorAccess** user from Part A.
  Do not use the root user.

| Service | Used for |
| --- | --- |
| EC2, VPC | VPC, subnet, Internet Gateway, Security Group, Gateway Endpoints, instance |
| IAM | The `ContractRisk-EC2-Role` role, instance profile and inline policies (`iam:PassRole` to attach the role to EC2) |
| Systems Manager | Session Manager into EC2, AMI ID from Parameter Store |
| SQS, S3, DynamoDB, Secrets Manager | The model's data resources |
| CloudWatch, SNS | Alarms and alert emails |

#### Tools

| Tool | Where | Note |
| --- | --- | --- |
| AWS CloudShell | Terminal checks, play the web during standalone tests | Ships AWS CLI v2, `jq`, `python3`; nothing to install locally |
| Session Manager | Get into EC2 | Built into the AWS Console, no SSH or key pair |
| Git, Docker, Docker Compose ≥ 2.24, Python 3.12 | On EC2 | Installed in 5.3.3.2 |
| Browser | Console, Langfuse, Supabase, Qdrant | |

Open CloudShell (the `>_` icon in the Console's top bar) and check:

```bash
aws sts get-caller-identity
aws --version
jq --version
```

{{% notice tip %}}
📸 **Screenshot to take:** The CloudShell window after `aws sts get-caller-identity` and `jq --version` (Account ID visible).
{{% /notice %}}

![AWS CloudShell](/images/5-Workshop/5.2-Prerequisite/cloudshell.png)

Create the variables file used by the terminal checks (CloudShell keeps the home folder between sessions):

```bash
cat > ~/cr.env <<'EOF'
export AWS_REGION=ap-southeast-1 AWS_DEFAULT_REGION=ap-southeast-1
export ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
export DOCS_BUCKET=contract-risk-docs-$ACCOUNT_ID LEGAL_BUCKET=contract-risk-legal-$ACCOUNT_ID
export WEB_BUCKET=contractguard-dev-documents-$ACCOUNT_ID
Q=https://sqs.$AWS_REGION.amazonaws.com/$ACCOUNT_ID
export REQ_URL=$Q/contract-risk-analysis-requests RES_URL=$Q/contract-risk-analysis-results DATA_URL=$Q/contract-risk-data-update
export WEB_REQ_URL=$Q/contractguard-dev-analysis-requests WEB_RES_URL=$Q/contractguard-dev-analysis-results
stack_out() { aws cloudformation describe-stacks --stack-name ContractGuard-StagingAws \
  --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue" --output text 2>/dev/null; }
export APP_URL=$(stack_out AppUrl) API_LOG_GROUP=$(stack_out ApiLogGroup)
EOF
source ~/cr.env && echo "$ACCOUNT_ID $APP_URL"
```

{{% notice warning %}}
Every time you reopen CloudShell, run `source ~/cr.env` before continuing.
{{% /notice %}}

#### External accounts

| Service | What you need |
| --- | --- |
| Google AI Studio | A Gemini API key (model `gemini-3.5-flash-lite`) |
| Qdrant Cloud | One cluster (Free plan), its URL and API key |
| Supabase | The project created in Part A: **Project Settings → API**, take the `Project URL`, publishable key and secret key |
| Tavily | An API key (web search for Agents 2/3) |
| Langfuse Cloud | One project, its public key, secret key and region (EU/US/JP) |
| GitHub | Access to clone the `contract-risk-management` repository |

{{% notice tip %}}
📸 **Screenshot to take:** One collage of: the Google AI Studio API keys page (key hidden), the Qdrant Cloud cluster, the Supabase project, the Tavily API key and the Langfuse project (every key value hidden).
{{% /notice %}}

![External service accounts](/images/5-Workshop/5.2-Prerequisite/external-accounts.png)

#### Sample contract

Use `contracts/examples/sample-contract.pdf` from the web repository (a sample contract with no real data). Download it,
then in CloudShell choose **Actions → Upload file** and keep the name `sample-contract.pdf`.

{{% notice warning %}}
Never paste an API key into code, a committed file, a screenshot or an SQS message. Keys live only in Secrets Manager
or in the `.env` file on EC2. Never upload a real contract to the lab environment.
{{% /notice %}}
