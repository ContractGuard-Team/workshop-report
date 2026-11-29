---
title: "Phần A: Web ContractGuard"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2. </b> "
---

#### Tổng quan

Phần A triển khai web ContractGuard bằng **AWS CDK (C#)** từ repository `ContractGuard`: giao diện React build thành
file tĩnh trên S3 + CloudFront, API ASP.NET Core chạy trên **ECS Fargate (ARM64)** sau một Application Load Balancer
nội bộ. Database là PostgreSQL trên Supabase, email xác minh tài khoản gửi qua **Amazon SES**, đăng nhập Google qua
OAuth. Bucket tài liệu và 4 queue SQS là "hợp đồng giao tiếp" với phần B, nên tạo trước và stack CDK chỉ import.

Sau phần A bạn có một URL `https://<id>.cloudfront.net` chạy được: đăng ký, đăng nhập, upload hợp đồng, gửi yêu cầu
phân tích vào SQS. Kết quả phân tích thật đến ở phần B; trước đó bạn kiểm tra trang kết quả bằng một "worker giả" gửi
kết quả mẫu.

#### Kiến trúc

{{% notice tip %}}
📸 **Ảnh cần chụp:** Sơ đồ kiến trúc phần Web (CloudFront, S3, ALB, ECS Fargate, S3 tài liệu, SQS, Supabase, SES, Secrets Manager, CloudWatch). Vẽ bằng draw.io với AWS Architecture Icons, xuất PNG.
{{% /notice %}}

![Kiến trúc phần Web](/images/5-Workshop/web/web-architecture.png)

| Thành phần | Cấu hình | Lý do |
| --- | --- | --- |
| Amazon CloudFront | Một distribution, `/*` → S3, `/api/*` → VPC origin; HTTPS bắt buộc; CloudFront Function chuyển route của SPA về `index.html` | Một origin cho trình duyệt nên cookie phiên không cần CORS; TLS miễn phí với domain `cloudfront.net` |
| S3 (site) | Chặn public, chỉ CloudFront đọc qua OAC, `assets/` cache 1 năm, `index.html` không cache | Host SPA không cần máy chủ; deploy mới không làm trình duyệt chạy bản cũ |
| Application Load Balancer | Internal, ở subnet isolated, chỉ nhận cổng 80 từ prefix list `cloudfront.origin-facing` | Không ai gọi thẳng API từ Internet |
| ECS Fargate | 1 task 0,5 vCPU / 1 GB ARM64, subnet public có IP public, Security Group chỉ cho ALB vào; rollback tự động khi task không healthy | Không cần NAT Gateway (~40 USD/tháng); ARM rẻ hơn x86 |
| Amazon ECR | CDK build image API từ `backend/Dockerfile` và đẩy lên repository asset | Không phải tự quản lý registry |
| Secrets Manager | `contractguard/staging-aws/database`, `contractguard/staging-aws/google`, ECS inject vào biến môi trường | Mật khẩu không đi qua CloudFormation hay Git |
| S3 (tài liệu) + SQS | Tạo bằng CLI ở mục 5.2.2, stack import; task role chỉ được đọc/ghi bucket, gửi 3 queue, đọc queue kết quả | Dùng chung với phần B; `cdk destroy` không xóa dữ liệu |
| Amazon SES | Gửi email xác minh, quên mật khẩu, mời thành viên; sandbox chỉ gửi tới địa chỉ đã xác minh | Không phải vận hành SMTP |
| CloudWatch | Log API (giữ 2 tuần), metric ALB/ECS/SQS, alarm qua SNS | Quan sát và cảnh báo |

#### Luồng dữ liệu

| # | Bước | Dữ liệu |
| --- | --- | --- |
| 1 | Trình duyệt tải SPA từ CloudFront, gọi `GET /api/v1/auth/csrf` lấy token chống CSRF | Cookie phiên `Secure`, `HttpOnly` |
| 2 | Đăng ký → API lưu user vào `app.user_account`, gửi email xác minh qua SES | |
| 3 | Upload: `POST /api/v1/uploads` trả presigned POST (≤ 20 MB, chỉ PDF/DOCX, kiểm cả đuôi file lẫn chữ ký nhị phân) → trình duyệt POST thẳng lên `quarantine/<user>/<upload>.<ext>` | File không đi qua API |
| 4 | Khai báo ngữ cảnh (bên mình, loại hợp đồng, có dữ liệu cá nhân...) → API tạo `app.analysis_run`, ghi `results/<job_id>/request.json`, gửi `analysis_requested` | |
| 5 | API long-poll `analysis-results`: `progress` cập nhật bước, `completed` → đọc `extraction.json`, kiểm schema + trích dẫn, lưu `app.clause`, `app.finding`; `failed` → hiện lỗi | Sau 10 phút không ai nhận việc, hoặc 20 phút không có tin, API tự đánh `failed` |
| 6 | Chat: `chat_requested` vào `chat-requests`, chờ `chat_answered` tối đa 3 phút; Hủy: `cancel_requested` vào `analysis-cancels` | |

#### Nội dung

- [5.2.1 Điều kiện tiên quyết](5.2.1-prerequisite/)
    - [5.2.1.1 Tài khoản AWS, region và ngân sách](5.2.1-prerequisite/5.2.1.1-account/)
    - [5.2.1.2 Công cụ, tài khoản dịch vụ ngoài và source code](5.2.1-prerequisite/5.2.1.2-tools-source/)
    - [5.2.1.3 Quyền IAM và tạo role triển khai (CDK bootstrap)](5.2.1-prerequisite/5.2.1.3-iam-roles/)
- [5.2.2 Supabase PostgreSQL](5.2.2-supabase/)
    - [5.2.2.1 Tạo project Supabase](5.2.2-supabase/5.2.2.1-create/)
    - [5.2.2.2 Kết nối API với Supabase](5.2.2-supabase/5.2.2.2-connect/)
- [5.2.3 Amazon SES](5.2.3-ses/)
- [5.2.4 Google OAuth](5.2.4-google-oauth/)
- [5.2.5 Amazon SQS](5.2.5-sqs/)
- [5.2.6 Amazon S3](5.2.6-s3/)
- [5.2.7 ECS Fargate, ALB và CloudFront (AWS CDK)](5.2.7-ecs-cloudfront/)
    - [5.2.7.1 Deploy stack web](5.2.7-ecs-cloudfront/5.2.7.1-deploy/)
    - [5.2.7.2 Kết nối CloudFront với S3 và Google, kiểm tra API](5.2.7-ecs-cloudfront/5.2.7.2-connect/)
