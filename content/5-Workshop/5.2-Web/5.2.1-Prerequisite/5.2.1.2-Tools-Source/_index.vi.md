---
title: "Công cụ, tài khoản dịch vụ ngoài và source code"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.1.2. </b> "
---

#### Công cụ trên máy cá nhân

CDK phải build image Docker và build giao diện, nên phần A chạy trên máy của bạn (không dùng được CloudShell vì
CloudShell không có Docker). Trên Windows dùng **Git Bash**; macOS/Linux dùng Terminal.

| Công cụ | Phiên bản | Dùng để |
| --- | --- | --- |
| Git | bất kỳ | Clone repository `ContractGuard` |
| Docker Desktop (hoặc Docker Engine) | đang chạy, có `buildx` | CDK build image API ARM64; chạy migration database |
| Node.js | 24 (đúng file `frontend/.nvmrc`) | Build giao diện, chạy CDK CLI bằng `npx` |
| .NET SDK | 10.0.402 trở lên (`backend/global.json`) | Ứng dụng CDK viết bằng C# |
| AWS CLI | v2 | Tạo tài nguyên, đọc output |
| AWS CDK CLI | 2.1149.0, chạy qua `npx`, không cần cài toàn máy | `bootstrap`, `deploy`, `destroy` |

Đăng nhập AWS CLI bằng credential tạm (không tạo access key dài hạn):

```bash
aws configure sso          # IAM Identity Center; or "aws login" on recent AWS CLI versions
export AWS_PROFILE=<your-profile>
aws sts get-caller-identity
```

Kiểm tra công cụ:

```bash
git --version
docker version --format 'Docker server {{.Server.Version}}'
node --version             # v24.x
dotnet --version           # 10.0.402 or later
aws --version              # aws-cli/2.x
npx --yes aws-cdk@2.1149.0 --version
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal/Git Bash sau khi chạy các lệnh kiểm tra công cụ và `aws sts get-caller-identity` (che Account ID nếu muốn).
{{% /notice %}}

![Phiên bản công cụ](/images/5-Workshop/web/tools-versions.png)

#### Tài khoản dịch vụ ngoài

| Dịch vụ | Cần chuẩn bị | Dùng ở |
| --- | --- | --- |
| GitHub | Quyền clone repository `ContractGuard` (web) và `contract-risk-management` (model) | Cả hai phần |
| Supabase | Một project (gói Free), mật khẩu database. **Dùng chung** cho cả hai phần: web dùng schema `app`, kho pháp luật dùng bảng `public.legal_*` | 5.2.2, phần B |
| Google Cloud | Một project để tạo OAuth client (đăng nhập Google) | 5.2.4 |
| Email | Một địa chỉ gửi (sender) và ít nhất một địa chỉ người dùng thử; SES sandbox chỉ gửi tới địa chỉ đã xác minh | 5.2.3 |

#### Lấy source web và trỏ về tài khoản của bạn

1. Clone repository web về máy (Git Bash/Terminal):

```bash
git clone https://github.com/<ORG>/ContractGuard.git
cd ContractGuard
```

2. Mở thư mục `ContractGuard` bằng VS Code. Trong `infra/cdk/Program.cs` thay Account ID gốc (dãy 12 số ở hai dòng `Account = "..."`) bằng Account ID của bạn. Trong `infra/cdk/AppStack.cs` thay Account ID ở hằng `DevBucket` và `DevQueuePrefix`, thay `EmailSender` bằng địa chỉ email gửi bạn sẽ xác minh ở 5.2.3. Lưu file, không commit.

{{% notice tip %}}
📸 **Ảnh cần chụp:** VS Code → **Source Control**: diff của `Program.cs` và `AppStack.cs`, thấy Account ID và email đã thay (che Account ID nếu muốn).
{{% /notice %}}

![Sửa source CDK](/images/5-Workshop/web/cdk-source-edit.png)
