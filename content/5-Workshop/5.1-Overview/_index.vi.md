---
title: "Tổng quan workshop"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.1. </b> "
---

#### Bài toán

Doanh nghiệp vừa và nhỏ ký nhiều hợp đồng B2B nhưng ít khi có luật sư rà từng điều khoản. ContractGuard cho phép
người dùng tải hợp đồng (PDF hoặc DOCX) lên web, rồi nhận lại danh sách điều khoản, các rủi ro kèm trích dẫn nguyên
văn và căn cứ pháp luật Việt Nam, điểm rủi ro từ 0 đến 100, đề xuất sửa điều khoản, chatbot hỏi đáp về hợp đồng và báo
cáo PDF/DOCX.

#### Kiến trúc tổng thể

![Kiến trúc ContractGuard AI](/images/5-Workshop/5.1-Workshop-overview/architecture.png)

#### Luồng end-to-end của một hợp đồng

| # | Bước | Phần | Thành phần |
| --- | --- | --- | --- |
| 1 | Người dùng mở web, đăng nhập (email/mật khẩu hoặc Google) | Web | CloudFront → S3 (SPA), `/api/*` → ALB → ECS Fargate |
| 2 | Trình duyệt upload file thẳng lên S3 bằng presigned POST vào `quarantine/` | Web | S3 bucket tài liệu |
| 3 | Người dùng khai báo ngữ cảnh; API ghi `results/<job_id>/request.json` và gửi `analysis_requested` | Web | S3, SQS `analysis-requests` |
| 4 | Worker nhận message, giữ lease, tải file, gọi xử lý file và LangGraph | Model | EC2, DynamoDB |
| 5 | Agent 1 tách điều khoản → Agent 2 chấm rủi ro (tra luật qua MCP) → Agent 3 đề xuất sửa | Model | Gemini API, Qdrant, Supabase, Tavily |
| 6 | Worker gửi `progress` sau mỗi bước, ghi `clean/` và `extraction.json`, gửi `completed`, xóa message | Model | S3, SQS `analysis-results` |
| 7 | API đọc kết quả, kiểm schema và trích dẫn, lưu database; trang kết quả hiển thị | Web | SQS, S3, Supabase (schema `app`) |
| 8 | Chatbot: API gửi `chat_requested`, agent 3 trả `chat_answered`; hủy phân tích: `cancel_requested` | Cả hai | SQS `chat-requests`, `analysis-cancels` |
| 9 | Theo dõi: log CloudWatch (API), trace Langfuse (agent), metric và alarm CloudWatch | Cả hai | CloudWatch, SNS, Langfuse |

#### Nguyên tắc thiết kế

+ **Hai phần chỉ nối qua S3 và SQS.** Web không gọi model trực tiếp; model không truy cập database của web. Mỗi
  bên có thể dừng, deploy lại hoặc scale riêng. Message bị giao trùng hay đến muộn đều được bỏ qua an toàn.
+ **Không có access key dài hạn.** ECS task dùng task role, EC2 dùng instance role (IMDSv2). Secret nằm trong
  Secrets Manager hoặc file `.env` không commit.
+ **Không mở cổng vào máy chủ.** ALB nằm ở subnet nội bộ, chỉ CloudFront tới được; EC2 không có luật inbound, quản
  trị bằng Session Manager.
+ **Kết quả của model là dữ liệu không tin cậy.** Điểm rủi ro do code tính, schema và trích dẫn được kiểm ở cả hai
  phía trước khi lưu.

#### Thời gian và chi phí

+ Thời gian: khoảng 4–6 giờ (phần A ~2 giờ, phần B ~3 giờ, kết nối và kiểm thử ~1 giờ). `cdk deploy` lần đầu mất
  15–25 phút, tải model trên EC2 mất 10–15 phút.
+ Chi phí phát sinh chủ yếu theo giờ: EC2, ALB, ECS Fargate. Gemini, Qdrant, Supabase, Tavily, Langfuse dùng gói
  miễn phí là đủ cho bài lab.
