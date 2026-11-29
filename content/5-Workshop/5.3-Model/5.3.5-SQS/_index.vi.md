---
title: "Amazon SQS"
date: 2026-01-01
weight: 5
chapter: false
pre: " <b> 5.3.5. </b> "
---

#### Tạo hàng đợi kèm Dead-Letter Queue

| Queue | Ai gửi → ai nhận | Visibility timeout |
| --- | --- | --- |
| `contract-risk-analysis-requests` | Web (bạn, qua CLI) → worker | 900 s: job dài, worker tự gia hạn |
| `contract-risk-analysis-results` | Worker → web (`progress`, `completed`, `failed`, `pong`, `chat_answered`) | 60 s |
| `contract-risk-chat-requests` | Web → chat process của worker | 300 s |
| `contract-risk-data-update` | Lịch thu thập → collector (`{"mode":"incremental"}`) | 900 s |

Message nhận quá 3 lần chưa xóa được sẽ chuyển sang DLQ, để một message lỗi không làm worker xử lý lặp mãi.

1. **Amazon SQS → Create queue** → *Standard*, *Name* = `contract-risk-analysis-requests-dlq`, *Encryption* = SSE-SQS → **Create queue**. Làm lại cho 3 DLQ còn lại (`...-analysis-results-dlq`, `...-chat-requests-dlq`, `...-data-update-dlq`).

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS → **Create queue**: loại *Standard*, tên `contract-risk-...-dlq`, *Encryption* = SSE-SQS.
{{% /notice %}}

![Tạo DLQ](/images/5-Workshop/model/sqs-create-dlq.png)

2. **Create queue** cho từng queue chính theo bảng: *Visibility timeout* như bảng, *Receive message wait time* = 20 giây, SSE-SQS, mục **Dead-letter queue** → *Enabled*, chọn DLQ tương ứng, *Maximum receives* = **3** → **Create queue**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Mở queue `contract-risk-analysis-requests` → tab **Dead-letter queue**: trỏ tới `...-dlq`, *Maximum receives* = 3; tab **Details**: *Visibility timeout* = 15 phút.
{{% /notice %}}

![Cấu hình DLQ](/images/5-Workshop/5.4-Data-services/sqs-redrive.png)

3. Mở **Queues**, lọc `contract-risk`: 4 queue chính và 4 queue `-dlq`.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS console → **Queues**, lọc `contract-risk`: 4 queue chính và 4 queue `-dlq`, cột *Encryption* = SSE-SQS.
{{% /notice %}}

![Tám queue SQS](/images/5-Workshop/5.4-Data-services/sqs-queues.png)

#### Kết nối SQS với EC2

Worker long-poll queue yêu cầu và gửi tiến độ/kết quả vào queue kết quả; collector của data pipeline đọc `contract-risk-data-update`. Quyền nằm trong inline policy `contract-risk-runtime` của role (mục 5.3.1.2).

1. Tạo thêm quyền IAM cho SQS: **IAM → Roles** → `ContractRisk-EC2-Role` → policy `contract-risk-runtime` → **Edit** → tab **JSON**, thêm statement dưới vào mảng `Statement` (`Resource` là ARN của queue, xem ở tab **Details** của queue; thay `<ACCOUNT_ID>`) → **Next** → **Save changes**:

```json
{
  "Sid": "ConsumeDataUpdates",
  "Effect": "Allow",
  "Action": [
    "sqs:ReceiveMessage",
    "sqs:DeleteMessage",
    "sqs:GetQueueAttributes",
    "sqs:GetQueueUrl",
    "sqs:ChangeMessageVisibility"
  ],
  "Resource": "arn:aws:sqs:ap-southeast-1:<ACCOUNT_ID>:contract-risk-data-update"
}
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** IAM → policy `contract-risk-runtime` ở chế độ **JSON**: statement `ConsumeDataUpdates` với ARN của queue `contract-risk-data-update`.
{{% /notice %}}

![Quyền IAM cho SQS](/images/5-Workshop/model/sqs-iam-policy.png)

2. Thiết lập kết nối với URL của SQS: **trên EC2**, ghi URL các queue vào `.env` (URL lấy ở tab **Details** của queue, hoặc dựng từ Account ID như dưới):

```bash
source ~/cr.env
Q="https://sqs.$AWS_REGION.amazonaws.com/$ACCOUNT_ID"
set_env WORKER_SQS_QUEUE_URL "$Q/contract-risk-analysis-requests"
set_env WORKER_RESULTS_QUEUE_URL "$Q/contract-risk-analysis-results"
set_env WORKER_CHAT_QUEUE_URL "$Q/contract-risk-chat-requests"
set_env DATA_SQS_QUEUE_URL "$Q/contract-risk-data-update"
grep -E "^(WORKER_(SQS|RESULTS|CHAT)_QUEUE_URL|DATA_SQS_QUEUE_URL)=" .env
```

3. Kiểm thử kết nối: **trên EC2**, đọc thuộc tính của queue bằng role của máy (thay `<QUEUE_URL>` bằng URL của `contract-risk-data-update`, rồi thử với queue yêu cầu). Lệnh trả JSON `Attributes` (ARN, số message, `VisibilityTimeout`, `RedrivePolicy`) là role đã có quyền; `AccessDenied` là thiếu quyền ở bước 1.

```bash
aws sqs get-queue-attributes \
  --queue-url <QUEUE_URL> \
  --attribute-names All \
  --region ap-southeast-1 \
  --no-cli-pager
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: kết quả `get-queue-attributes` có `QueueArn`, `ApproximateNumberOfMessages`, `VisibilityTimeout`, `RedrivePolicy` của queue.
{{% /notice %}}

![Kiểm thử kết nối SQS](/images/5-Workshop/model/sqs-connect-test.png)
