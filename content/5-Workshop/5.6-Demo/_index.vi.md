---
title: "Minh chứng sản phẩm"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.6. </b> "
---

{{% notice info %}}
✏️ **Cần điền** hai link dưới. URL CloudFront chỉ sống khi stack còn chạy, nên **video là minh chứng bắt buộc**; link web là bổ
sung. Theo quy định FCAJ, không có demo sản phẩm thì mục Demo nhận 0 điểm.
{{% /notice %}}

| Minh chứng | Link |
| --- | --- |
| 🌐 **Web ContractGuard đang chạy** | <https://d2qytbpferitmc.cloudfront.net> (chỉ chạy khi stack demo đang bật) |
| 🎬 **Video demo end-to-end (web + model)** | [Dán link YouTube *Unlisted* hoặc Google Drive chia sẻ công khai] |
| 🎬 Video demo phần Web (tùy chọn) | [Dán link video] |

{{% notice tip %}}
📸 **Ảnh cần chụp:** Khung hình đầu video demo end-to-end (hoặc trang YouTube/Drive của video) để người đọc bấm vào xem.
{{% /notice %}}

![Ảnh đại diện video demo](/images/5-Workshop/5.8-Demo/demo-thumbnail.png)

{{% notice tip %}}
📸 **Ảnh cần chụp:** Trình duyệt mở `https://<id>.cloudfront.net`: trang chủ ContractGuard, thanh địa chỉ có biểu tượng khóa HTTPS.
{{% /notice %}}

![Web ContractGuard đang chạy](/images/5-Workshop/web/app-landing.png)

#### Kịch bản quay video (7–9 phút)

Quay bằng OBS Studio hoặc Xbox Game Bar (`Win + G`), tối thiểu 1080p, che mọi key, token, mật khẩu và Account ID.

| Thời lượng | Nội dung cần quay |
| --- | --- |
| 0:00–0:45 | Sơ đồ kiến trúc, luồng web → SQS → worker → 3 agent → S3/SQS → web |
| 0:45–1:45 | AWS Console phần Web: stack CloudFormation, ECS service 1/1 task, target group *healthy*, CloudFront |
| 1:45–2:30 | AWS Console phần Model: EC2, Security Group không có inbound, VPC Endpoint, IAM role, `docker compose ps` 9 service healthy |
| 2:30–5:00 | Trình duyệt: đăng ký, đăng nhập, upload hợp đồng mẫu, các bước tiến độ, kết quả thật (điểm, rủi ro, trích dẫn, đề xuất), chatbot, xuất báo cáo PDF |
| 5:00–6:30 | Log agent trên EC2, CloudWatch Logs Insights, dòng DynamoDB, trace Langfuse, danh sách alarm |
| 6:30–7:30 | Một kịch bản lỗi: hủy phân tích, vòng lặp đăng nhập trả 429, hoặc message vào DLQ |
