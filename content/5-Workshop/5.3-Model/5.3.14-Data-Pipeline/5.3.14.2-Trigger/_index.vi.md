---
title: "Kích hoạt thu thập qua SQS và kiểm tra dữ liệu"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.14.2. </b> "
---

Mỗi message vào `contract-risk-data-update` là một lượt thu thập: collector lưu văn bản gốc lên S3, processor tách Điều và ghi Supabase + vector Qdrant.

1. **SQS → Queues** → `contract-risk-data-update` → **Send and receive messages** → *Message body* (dùng `{"mode":"full"}` để quét toàn bộ danh sách) → **Send message**:

```json
{"mode":"incremental"}
```

![Gửi message thu thập](/images/5-Workshop/model/sqs-send-data-update.png)

2. Theo dõi log trên EC2:

```bash
sudo journalctl -u contract-data-collector -u contract-data-processor -n 100 --no-pager
```

![Log một lượt thu thập](/images/5-Workshop/5.6-Data-pipeline/pipeline-logs.png)

![Dữ liệu pháp luật đã nạp](/images/5-Workshop/5.6-Data-pipeline/legal-data.png)

{{% notice note %}}
Để tự động hóa, có thể dùng một lịch (ví dụ EventBridge Scheduler) gửi message `{"mode":"incremental"}` hằng ngày và
`{"mode":"full"}` hằng tuần vào queue này. Lần thu thập đầu có thể kéo dài vì phải tính embedding trên CPU.
{{% /notice %}}
