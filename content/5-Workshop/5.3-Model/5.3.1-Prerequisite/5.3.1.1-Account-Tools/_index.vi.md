---
title: "Tài khoản, công cụ và dịch vụ ngoài"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.1.1. </b> "
---

#### Tài khoản AWS, region và quyền IAM

+ Cùng tài khoản và region **ap-southeast-1** với phần A (budget đã tạo ở [5.2.1](../../../5.2-web/5.2.1-prerequisite/)).
+ User làm lab cần quyền trên các dịch vụ dưới đây; với bài lab dùng lại user **AdministratorAccess** của phần A.
  Không dùng tài khoản root.

| Dịch vụ | Dùng để |
| --- | --- |
| EC2, VPC | VPC, subnet, Internet Gateway, Security Group, Gateway Endpoint, instance |
| IAM | Tạo role `ContractRisk-EC2-Role`, instance profile, inline policy (`iam:PassRole` khi gắn role vào EC2) |
| Systems Manager | Session Manager vào EC2, đọc AMI ID từ Parameter Store |
| SQS, S3, DynamoDB, Secrets Manager | Tài nguyên dữ liệu của model |
| CloudWatch, SNS | Alarm và email cảnh báo |

#### Công cụ

| Công cụ | Dùng ở đâu | Ghi chú |
| --- | --- | --- |
| AWS CloudShell | Lệnh kiểm tra trên terminal, đóng vai web khi kiểm thử độc lập | Có sẵn AWS CLI v2, `jq`, `python3`; không cần cài gì trên máy |
| Session Manager | Vào EC2 | Có sẵn trong AWS Console, không cần SSH hay key pair |
| Git, Docker, Docker Compose ≥ 2.24, Python 3.12 | Trên EC2 | Cài ở mục 5.3.3.2 |
| Trình duyệt | Console, Langfuse, Supabase, Qdrant | |

Mở CloudShell (biểu tượng `>_` trên thanh trên cùng của Console) và kiểm tra:

```bash
aws sts get-caller-identity
aws --version
jq --version
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Cửa sổ CloudShell đã mở, chạy xong lệnh `aws sts get-caller-identity` và `jq --version` (thấy Account ID).
{{% /notice %}}

![AWS CloudShell](/images/5-Workshop/5.2-Prerequisite/cloudshell.png)

Tạo file biến cho các lệnh kiểm tra trên terminal (CloudShell giữ thư mục home giữa các phiên):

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
Mỗi lần mở lại CloudShell, chạy `source ~/cr.env` trước khi làm tiếp.
{{% /notice %}}

#### Tài khoản dịch vụ ngoài

| Dịch vụ | Cần chuẩn bị |
| --- | --- |
| Google AI Studio | API key Gemini (model `gemini-3.5-flash-lite`) |
| Qdrant Cloud | Một cluster (gói Free), URL và API key |
| Supabase | Project đã tạo ở phần A: **Project Settings → API**, lấy `Project URL`, publishable key và secret key |
| Tavily | API key (web search cho Agent 2/3) |
| Langfuse Cloud | Một project, public key, secret key và region của project (EU/US/JP) |
| GitHub | Quyền clone repository `contract-risk-management` |

{{% notice tip %}}
📸 **Ảnh cần chụp:** Ghép 1 ảnh gồm: trang API keys của Google AI Studio (che key), cluster Qdrant Cloud, project Supabase, API key Tavily và project Langfuse (che toàn bộ giá trị key).
{{% /notice %}}

![Tài khoản dịch vụ ngoài](/images/5-Workshop/5.2-Prerequisite/external-accounts.png)

#### Hợp đồng mẫu

Dùng file `contracts/examples/sample-contract.pdf` trong repository web (hợp đồng mẫu, không có dữ liệu thật). Tải
file về máy, rồi trong CloudShell chọn **Actions → Upload file** và đặt tên `sample-contract.pdf`.

{{% notice warning %}}
Không dán API key vào code, file được commit, ảnh chụp màn hình hay message SQS. Key chỉ nằm trong Secrets Manager
hoặc file `.env` trên EC2. Không upload hợp đồng thật lên môi trường lab.
{{% /notice %}}
