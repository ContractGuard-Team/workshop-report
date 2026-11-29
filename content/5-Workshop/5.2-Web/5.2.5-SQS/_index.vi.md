---
title: "Amazon SQS"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.2.5. </b> "
---

4 queue là điểm nối giữa web và model. Stack CDK chỉ **import** chúng theo tên, nên `cdk destroy` không xóa dữ liệu. Mỗi queue có một Dead-Letter Queue: message nhận quá 3 lần chưa xóa được sẽ sang DLQ.

| Queue | Gửi → nhận | Visibility timeout | DLQ |
| --- | --- | --- | --- |
| `contractguard-dev-analysis-requests` | API → worker (`analysis_requested`, `ping`) | 15 phút | `contractguard-dev-analysis-requests-dlq` |
| `contractguard-dev-analysis-results` | Worker → API (`progress`, `completed`, `failed`, `pong`, `chat_answered`) | 1 phút | `contractguard-dev-analysis-results-dlq` |
| `contractguard-dev-chat-requests` | API → worker (`chat_requested`) | 5 phút | `contractguard-dev-chat-requests-dlq` |
| `contractguard-dev-analysis-cancels` | API → worker (`cancel_requested`) | 30 giây | `contractguard-dev-analysis-cancels-dlq` |

#### Tạo 4 queue kèm Dead-Letter Queue

1. **Amazon SQS → Create queue** → *Standard* → *Name* = `contractguard-dev-analysis-requests-dlq`, để mặc định, *Encryption* = **SSE-SQS** → **Create queue**. Làm lại cho 3 DLQ còn lại trong bảng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS → **Create queue**: loại *Standard*, tên `...-dlq`, mục *Encryption* = SSE-SQS.
{{% /notice %}}

![Tạo DLQ](/images/5-Workshop/web/sqs-create-dlq.png)

2. **Create queue** cho `contractguard-dev-analysis-requests`: *Visibility timeout* = **15 minutes**, *Receive message wait time* = **20 seconds**, *Encryption* = SSE-SQS; mục **Dead-letter queue** → *Enabled*, chọn `...-analysis-requests-dlq`, *Maximum receives* = **3** → **Create queue**. Làm lại cho 3 queue còn lại với visibility timeout theo bảng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS → **Create queue** của queue chính: *Visibility timeout* 15 phút, mục **Dead-letter queue** trỏ tới `...-dlq`, *Maximum receives* = 3.
{{% /notice %}}

![Tạo queue chính](/images/5-Workshop/web/sqs-create-main.png)

3. Mở **Queues**, lọc `contractguard-dev`: đủ 8 queue, cột *Encryption* = SSE-SQS.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS console → **Queues**, lọc `contractguard-dev`: 4 queue chính và 4 queue `-dlq`, cột *Encryption* = SSE-SQS.
{{% /notice %}}

![Tám queue SQS của web](/images/5-Workshop/web/web-queues.png)

#### Kết nối API với SQS

Stack CDK import 4 queue theo tên và cấp cho task role của API đúng quyền cần dùng:

| Queue | Quyền của API | Biến môi trường |
| --- | --- | --- |
| `analysis-requests`, `chat-requests`, `analysis-cancels` | Gửi message | `Queues__AnalysisRequests`, `Queues__ChatRequests`, `Queues__AnalysisCancels` |
| `analysis-results` | Nhận và xóa message | `Queues__AnalysisResults` |

Phía model nối vào cùng 4 queue ở mục 5.3.15. Không để hai API cùng đọc `analysis-results`: API nào xóa message trước thì API
kia mất kết quả.
