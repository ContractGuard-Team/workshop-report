---
title: "Sự cố và bài học kinh nghiệm"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.7. </b> "
---

#### Các sự cố đã gặp và cách xử lý

| Sự cố | Nguyên nhân | Cách xử lý |
| --- | --- | --- |
| Container báo `NoCredentialsError`, nhưng `aws` trên host vẫn chạy | IMDS hop limit = 1, request từ container qua bridge network bị chặn | Đặt `HttpPutResponseHopLimit=2`; `preflight.sh` kiểm tra STS từ bên trong container |
| GitHub Push Protection từ chối push | Key Gemini bị ghi thẳng trong `common/settings.py` | Xóa key khỏi code, chỉ đọc `GEMINI_API_KEY` từ `.env` (gitignored), sửa lại commit chưa push; đổi key mới |
| Gemini trả lỗi 400 ở vòng gọi tool thứ hai | Gemini 3 yêu cầu gửi lại `thoughtSignature` của mỗi `functionCall` | Client giữ chữ ký trong tool call và agent đưa lại vào transcript |
| `MALFORMED_FUNCTION_CALL` | Prompt bảo model gọi tool trong lượt không cung cấp tool | Chỉ yêu cầu dùng tool khi agent có tool (Agent 2/3) |
| Tiến độ trên DynamoDB báo lùi từ `agent_3` về `agent_1` | Span `reflect` (long-term memory) chạy sau Agent 3 bị tính là một stage | Monitoring bỏ qua span reflect khi tính tiến độ |
| Request bị 429 dù câu trả lời ngắn | Nhà cung cấp tính `max_output_tokens` vào hạn mức token/phút ngay khi nhận request | Đặt `max_completion_tokens` vừa đủ cho từng agent (32k/64k/32k) |
| Systemd không đọc được source | `ProtectHome=true` chặn thư mục `/home` | Clone vào `/opt/contract-risk-management` |
| Agent LLM có thể đọc bảng nghiệp vụ của web qua Supabase | Bảng app nằm chung schema `public`, secret key bỏ qua RLS | Bảng app chuyển sang schema `app`; MCP chỉ mở các bảng trong `SUPABASE_TABLES` |
| Đổi model embedding làm hỏng tìm kiếm | Số chiều vector khác collection Qdrant cũ | Tạo lại collection 1024 chiều + sparse vector, index lại; ghi rõ "đổi tokenizer = index lại" |

#### Sự cố thường gặp ở phần Web và khi nối hai phần

| Triệu chứng | Nguyên nhân | Cách xử lý |
| --- | --- | --- |
| Upload báo lỗi mạng, console trình duyệt có lỗi CORS | Bucket tài liệu chưa có URL CloudFront trong `AllowedOrigins` (hoặc URL đổi sau khi deploy lại) | Làm lại mục 1 của 5.2.7.2 với `APP_URL` mới |
| Đăng nhập Google báo `redirect_uri_mismatch` | Chưa thêm `<APP_URL>/api/v1/auth/google/callback` vào OAuth client | Làm lại mục 2 của 5.2.7.2; tài khoản Google phải nằm trong *Test users* |
| Không nhận được email xác minh | SES sandbox chỉ gửi tới địa chỉ đã xác minh | Xác minh địa chỉ người nhận (mục 5.2.3) hoặc xin production access |
| `cdk deploy` báo lỗi build image hoặc treo ở bước Docker | Docker Desktop chưa chạy | Mở Docker Desktop, chạy lại `cdk deploy` |
| ECS task khởi động rồi dừng, deployment rollback | Secret sai tên/sai định dạng, hoặc chuỗi kết nối Supabase sai | Xem `aws logs tail "$API_LOG_GROUP"`; secret database là chuỗi text, secret Google là JSON `ClientId`/`ClientSecret` |
| Trang báo "worker không nhận việc trong 10 phút" | Worker tắt, `WORKER_ENABLED=false`, hoặc worker còn trỏ queue `contract-risk-*` | Làm mục 5.3.15; kiểm tra `docker compose logs worker` |
| Kết quả và câu trả lời chat "biến mất" | Hai API cùng đọc queue `analysis-results` (ví dụ một bản chạy local với cùng queue) và xóa message của nhau | Chỉ để một API đọc queue kết quả |
| Worker báo `AccessDenied` khi đọc `request.json` của web | Thiếu policy `contract-risk-web-access`, hoặc web và model ở hai tài khoản mà bucket/queue policy chưa cho role của EC2 | Mục 5.3.1.2 và ghi chú hai tài khoản |
| Queue mã hóa bằng KMS key riêng thì gửi/nhận lỗi | Role thiếu `kms:Decrypt`/`kms:GenerateDataKey` | Dùng SSE-SQS như bài lab, hoặc cấp quyền KMS cho cả task role và EC2 role |

#### Bài học

* Kiểm tra quyền **từ bên trong container**, không chỉ trên host.
* Không bao giờ ghi secret vào code, kể cả khi "chỉ để thử"; bật secret scanning từ đầu.
* Kết quả của LLM là dữ liệu không tin cậy: luôn kiểm bằng code (schema, trích dẫn nguyên văn, điểm do code tính).
* Chỉ xóa message SQS ở bước cuối cùng, sau khi kết quả đã được lưu bền vững.

#### Định hướng phát triển

* Chuyển worker sang Amazon ECS và tự scale theo độ dài hàng đợi.
* Đưa EC2 vào private subnet với Interface Endpoint và NAT Gateway khi ngân sách cho phép.
* Dựng hạ tầng bằng IaC (AWS CDK hoặc Terraform) và CI/CD bằng GitHub Actions với OIDC.
* Bộ eval chất lượng (recall/precision của finding) trên tập hợp đồng có nhãn.
