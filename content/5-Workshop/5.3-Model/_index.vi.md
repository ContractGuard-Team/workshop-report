---
title: "Phần B: Model AI"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3. </b> "
---

#### Tổng quan

Phần B triển khai hệ thống AI từ repository `contract-risk-management` lên **một EC2** trong VPC riêng: 9 container
Docker Compose và 2 service systemd của data pipeline pháp luật. Bạn dựng mạng không mở cổng inbound, IAM role theo
quyền tối thiểu, hàng đợi SQS, bucket S3, bảng DynamoDB, secret, rồi kiểm thử model **độc lập** bằng cách đóng vai web
trong CloudShell. Bước cuối nối model vào bucket và queue của web ở phần A và kiểm thử end-to-end từ giao diện.

#### Kiến trúc

![Kiến trúc phần Model](/images/5-Workshop/model/model-architecture.png)

| Container | Vai trò |
| --- | --- |
| `worker` | Long-poll SQS, giữ lease DynamoDB, tải file từ S3, gọi `input-processing` và `langgraph`, ghi kết quả S3, gửi message kết quả, xóa message SQS sau cùng. Có tiến trình riêng cho chat và hủy job |
| `input-processing` | Kiểm tra file, trích text PDF/DOCX, OCR ảnh/PDF scan (Tesseract tiếng Việt), chia chunk giữ vị trí nguồn |
| `langgraph` | Điều phối: Agent 1 theo từng chunk → tổng hợp → Agent 2 → Agent 3; tính điểm rủi ro bằng Python; kiểm schema kết quả |
| `agent-1/2/3` | Gọi Google Gemini (`gemini-3.5-flash-lite`) với prompt riêng; Agent 2/3 gọi tool qua MCP |
| `mcp` | Cổng tool chỉ đọc: `legal_search` (RAG hybrid dense + sparse, rerank), Supabase, S3 tham chiếu, Tavily |
| `config` | Đọc secret JSON từ Secrets Manager bằng IAM role, cấp cho từng service đúng khóa được phép |
| `monitoring` | Nhận event của mọi service, lọc nội dung hợp đồng và secret, lưu SQLite, tính metric/alert, xuất trace sang Langfuse |

#### Luồng dữ liệu

| # | Bước | Thành phần |
| --- | --- | --- |
| 1 | Nhận việc: long-poll `analysis-requests`, đọc `results/<job_id>/request.json` và file trong `quarantine/` | SQS, S3, `worker` |
| 2 | Giữ lease và ghi vị trí hiện tại của job (một dòng cho mỗi hợp đồng) | DynamoDB `contract-risk-jobs` |
| 3 | Trích text, OCR, chia chunk có vị trí nguồn | `input-processing` |
| 4 | Agent 1 từng chunk → tổng hợp → Agent 2 → Agent 3 | `langgraph`, `agent-1/2/3`, Gemini API |
| 5 | Tra cứu pháp luật và web | `mcp` → Qdrant, Supabase, Tavily, S3 tham chiếu |
| 6 | Tính điểm, kiểm schema; ghi `clean/` + `extraction.json`; gửi `completed`; xóa file `quarantine/`; xóa message | `langgraph`, `worker`, S3, SQS |
| 7 | Ghi kết quả cuối (completed/failed/cancelled) | DynamoDB `contract-risk-job-events` |
| 8 | Event, metric, alert, trace | `monitoring` → Langfuse |
| 9 | Thu thập luật theo lịch | SQS `data-update` → collector → S3 + processor → Supabase, Qdrant |

#### Nội dung

- [5.3.1 Điều kiện tiên quyết](5.3.1-prerequisite/)
    - [5.3.1.1 Tài khoản, công cụ và dịch vụ ngoài](5.3.1-prerequisite/5.3.1.1-account-tools/)
    - [5.3.1.2 Tạo IAM role cho EC2](5.3.1-prerequisite/5.3.1.2-iam-role/)
- [5.3.2 Amazon VPC](5.3.2-vpc/)
    - [5.3.2.1 Tạo VPC, subnet và Security Group](5.3.2-vpc/5.3.2.1-create/)
    - [5.3.2.2 Kết nối VPC với S3 và DynamoDB qua Gateway Endpoint](5.3.2-vpc/5.3.2.2-gateway-endpoints/)
- [5.3.3 Amazon EC2](5.3.3-ec2/)
    - [5.3.3.1 Khởi tạo EC2 gắn role và vào bằng Session Manager](5.3.3-ec2/5.3.3.1-launch/)
    - [5.3.3.2 Cài Docker, clone source và tạo .env](5.3.3-ec2/5.3.3.2-install/)
- [5.3.4 Amazon S3](5.3.4-s3/)
- [5.3.5 Amazon SQS](5.3.5-sqs/)
- [5.3.6 Amazon DynamoDB](5.3.6-dynamodb/)
- [5.3.7 AWS Secrets Manager](5.3.7-secrets-manager/)
- [5.3.8 Google Gemini API](5.3.8-gemini/)
- [5.3.9 Supabase (kho pháp luật)](5.3.9-supabase/)
- [5.3.10 Qdrant Cloud](5.3.10-qdrant/)
- [5.3.11 Tavily](5.3.11-tavily/)
- [5.3.12 Langfuse](5.3.12-langfuse/)
- [5.3.13 Chạy 9 service bằng Docker Compose](5.3.13-run-services/)
    - [5.3.13.1 Build, chạy và kiểm tra readiness](5.3.13-run-services/5.3.13.1-build-run/)
    - [5.3.13.2 Bật worker và thử một job trên queue riêng](5.3.13-run-services/5.3.13.2-standalone-check/)
- [5.3.14 Data pipeline pháp luật](5.3.14-data-pipeline/)
    - [5.3.14.1 Cài collector và processor bằng systemd](5.3.14-data-pipeline/5.3.14.1-install/)
    - [5.3.14.2 Kích hoạt thu thập qua SQS và kiểm tra dữ liệu](5.3.14-data-pipeline/5.3.14.2-trigger/)
- [5.3.15 Kết nối model với web](5.3.15-connect-web/)
