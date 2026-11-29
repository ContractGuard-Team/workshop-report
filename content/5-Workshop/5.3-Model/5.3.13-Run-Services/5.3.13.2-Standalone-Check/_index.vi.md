---
title: "Bật worker và thử một job trên queue riêng"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.13.2. </b> "
---

1. Khi mọi service healthy, bật worker để bắt đầu nhận việc:

```bash
set_env() { if grep -q "^$1=" .env; then sed -i "s|^$1=.*|$1=$2|" .env; else echo "$1=$2" >> .env; fi; }
set_env WORKER_ENABLED true
docker compose up -d --no-deps --wait worker
docker compose logs --tail 50 worker
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** `docker compose logs --tail 50 worker` sau khi bật `WORKER_ENABLED=true`: worker bắt đầu long-poll queue, không có lỗi cấu hình.
{{% /notice %}}

![Worker đang nhận việc](/images/5-Workshop/5.5-Deploy-EC2/worker-enabled.png)

{{% notice info %}}
Với `WORKER_ENABLED=false` worker chạy ở chế độ idle (healthy nhưng không đọc queue). Bật sau cùng để không nhận job
khi các service khác chưa sẵn sàng.
{{% /notice %}}

Tải `sample-contract.pdf` lên CloudShell trước (**Actions → Upload file**).

2. **Bắt tay ping/pong** để chắc worker đang đọc queue và gửi được kết quả:

```bash
source ~/cr.env
PING_ID=$(python3 -c "import uuid; print(uuid.uuid4())")
aws sqs send-message --queue-url "$REQ_URL" \
  --message-body "{\"message_version\":\"1\",\"event_type\":\"ping\",\"job_id\":\"$PING_ID\"}"
aws sqs receive-message --queue-url "$RES_URL" --wait-time-seconds 20 --max-number-of-messages 10 \
  --query 'Messages[].Body' --output text
```

3. **Gửi một job phân tích** đúng giao thức: file vào `quarantine/`, phiếu `results/<job_id>/request.json`, message
   `analysis_requested`:

```bash
source ~/cr.env
JOB_ID=$(python3 -c "import uuid; print(uuid.uuid4())")
CONTRACT_ID=$(python3 -c "import uuid; print(uuid.uuid4())")
echo "export JOB_ID=$JOB_ID CONTRACT_ID=$CONTRACT_ID" >> ~/cr.env
aws s3 cp sample-contract.pdf "s3://$DOCS_BUCKET/quarantine/lab-user/$JOB_ID.pdf"
cat > request.json <<EOF
{
  "schema_version": "1.0.0",
  "job_id": "$JOB_ID",
  "tenant_id": "lab-tenant",
  "contract_id": "$CONTRACT_ID",
  "contract_version": "1",
  "source_file_key": "quarantine/lab-user/$JOB_ID.pdf",
  "clean_file_key": "clean/lab-workspace/$CONTRACT_ID/v1/source.pdf",
  "result_key": "results/$JOB_ID/extraction.json",
  "declared_file_type": "pdf",
  "output_language": "vi",
  "context": {"own_party": "buyer", "contract_type": "service_agreement", "has_personal_data": true},
  "limits": {"max_pages": 100, "max_bytes": 20971520}
}
EOF
aws s3 cp request.json "s3://$DOCS_BUCKET/results/$JOB_ID/request.json"
aws sqs send-message --queue-url "$REQ_URL" --message-body \
  "{\"message_version\":\"1\",\"event_type\":\"analysis_requested\",\"job_id\":\"$JOB_ID\",\"request_key\":\"results/$JOB_ID/request.json\"}"
date -u +"submitted at %H:%M:%S UTC"
```

4. **Theo dõi trên EC2** (Session Manager):

```bash
cd /opt/contract-risk-management
docker compose logs -f --tail 20 worker langgraph agent-1 agent-2 agent-3
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Log trên EC2 khi job đang chạy: thấy worker nhận job, langgraph gọi `agent_1` theo từng chunk rồi `agent_2`, `agent_3`, và dòng hoàn tất.
{{% /notice %}}

![Log ba agent](/images/5-Workshop/5.7-Testing/agents-logs.png)

5. **Xem tiến độ trên DynamoDB** (dòng của hợp đồng được ghi đè ở mỗi bước; web nhận tiến độ qua message `progress`):

```bash
source ~/cr.env
aws dynamodb get-item --table-name contract-risk-jobs \
  --key "{\"job_id\":{\"S\":\"contract:$CONTRACT_ID\"}}" \
  --projection-expression "active_job_id, #s, #l, stage, progress" \
  --expression-attribute-names '{"#s": "status", "#l": "location"}' --output json
# after the job ends: its single outcome row
aws dynamodb get-item --table-name contract-risk-job-events \
  --key "{\"job_id\":{\"S\":\"$JOB_ID\"},\"event_id\":{\"S\":\"outcome\"}}" --output json
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả `get-item`: `location`/`stage` (ví dụ `agent_2_risk_scoring...`) và `progress` tăng dần; chụp thêm dòng `outcome` = `completed` sau khi job xong.
{{% /notice %}}

![Tiến độ trên DynamoDB](/images/5-Workshop/5.7-Testing/dynamodb-progress.png)

6. **Kiểm tra kết quả** khi log báo hoàn tất:

```bash
source ~/cr.env
aws sqs receive-message --queue-url "$RES_URL" --wait-time-seconds 20 --max-number-of-messages 10 \
  --query 'Messages[].Body' --output text
aws s3 ls "s3://$DOCS_BUCKET/results/$JOB_ID/"
aws s3 ls "s3://$DOCS_BUCKET/clean/lab-workspace/$CONTRACT_ID/v1/"
aws s3 ls "s3://$DOCS_BUCKET/quarantine/lab-user/" | grep "$JOB_ID" || echo "quarantine copy removed"
aws s3 cp "s3://$DOCS_BUCKET/results/$JOB_ID/extraction.json" .
jq 'keys' extraction.json
jq '{clauses: (.clauses | length), findings: (.findings | length), checks: (.checks | length), scoring: .scoring}' extraction.json
```

**Tiêu chí đạt:** có message `completed` mang `result_key`; `extraction.json` hợp lệ có clauses, findings, 20 checks
và khối `scoring`; bản `clean/` tồn tại; bản `quarantine/` đã xóa; message trong `analysis-requests` đã được xóa
(queue về 0). Ghi lại **thời gian xử lý** (từ giờ gửi tới message `completed`) để đưa vào báo cáo.
