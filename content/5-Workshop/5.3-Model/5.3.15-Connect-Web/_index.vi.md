---
title: "Kết nối model với web"
date: 2026-01-01
weight: 15
chapter: false
pre: " <b> 5.3.15. </b> "
---

Tới đây web (phần A) và model (phần B) đều chạy nhưng chưa nối với nhau: worker đang đọc queue `contract-risk-*` dùng
để kiểm thử độc lập. Role của EC2 đã có quyền vào bucket và 4 queue `contractguard-dev-*` của web từ mục 5.3.1.2; phần này kiểm tra
quyền đó và chuyển worker sang. Kiểm thử end-to-end ở mục 5.4.

```text
Web (ECS) ──analysis_requested──► contractguard-dev-analysis-requests ──► worker (EC2)
Web (ECS) ◄──progress/completed── contractguard-dev-analysis-results  ◄── worker
Web (ECS) ──chat_requested──────► contractguard-dev-chat-requests     ──► worker → agent-3
Web (ECS) ──cancel_requested────► contractguard-dev-analysis-cancels  ──► worker
Trình duyệt ─► S3 contractguard-dev-documents-* (quarantine/) ◄─► worker (clean/, results/)
```

1. Xóa yêu cầu cũ (nếu bạn đã thử upload trước khi model chạy): **SQS** → `contractguard-dev-analysis-requests` → **Purge** → gõ `purge` → **Purge**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SQS console → `contractguard-dev-analysis-requests`: *Messages available* = 0 sau khi purge.
{{% /notice %}}

![Xóa message cũ](/images/5-Workshop/model/purge-queue.png)

2. **Trên EC2**, kiểm tra role đã truy cập được tài nguyên của web (policy `contract-risk-web-access`, mục 5.3.1.2):

```bash
source ~/cr.env
WEB_BUCKET="contractguard-dev-documents-$ACCOUNT_ID"; WQ="https://sqs.$AWS_REGION.amazonaws.com/$ACCOUNT_ID/contractguard-dev"
aws s3 ls "s3://$WEB_BUCKET/" > /dev/null && echo "web bucket reachable"
for N in analysis-requests chat-requests analysis-results; do
  aws sqs get-queue-attributes --queue-url "$WQ-$N" --attribute-names ApproximateNumberOfMessages --output text
done
```

3. **Trên EC2**, chuyển worker sang queue và bucket của web rồi tạo lại container có cấu hình đổi (`worker`, và `mcp` vì
   tool `partner_document` đọc bucket theo `WORKER_INPUT_BUCKET`):

```bash
source ~/cr.env
cd /opt/contract-risk-management
set_env WORKER_SQS_QUEUE_URL "$WQ-analysis-requests"
set_env WORKER_RESULTS_QUEUE_URL "$WQ-analysis-results"
set_env WORKER_CHAT_QUEUE_URL "$WQ-chat-requests"
set_env WORKER_CANCEL_QUEUE_URL "$WQ-analysis-cancels"
set_env WORKER_INPUT_BUCKET "$WEB_BUCKET"
set_env WORKER_OUTPUT_BUCKET "$WEB_BUCKET"
grep -E "^WORKER_(SQS|RESULTS|CHAT|CANCEL)_QUEUE_URL=|^WORKER_(INPUT|OUTPUT)_BUCKET=" .env
docker compose up -d --wait
docker compose exec -T worker python -m workers --check-config
docker compose logs --tail 30 worker
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: `web bucket reachable`, số message của 3 queue web, kết quả `grep` thấy 4 URL `contractguard-dev-*` và bucket của web, `--check-config` không lỗi.
{{% /notice %}}

![Worker trỏ sang tài nguyên web](/images/5-Workshop/model/worker-web-config.png)
