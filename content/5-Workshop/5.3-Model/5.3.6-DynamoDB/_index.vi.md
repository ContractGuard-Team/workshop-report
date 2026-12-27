---
title: "Amazon DynamoDB"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.3.6. </b> "
---

#### Tạo bảng

`contract-risk-jobs` giữ **một dòng cho mỗi hợp đồng** (khóa `contract:<contract_id>`): job đang chạy, lease, vị trí
hiện tại (`location`: worker → input_processing → agent → complete), `status`, `stage`, `progress`; dòng được ghi đè
ở mỗi bước và giữ nguyên tới khi có job mới cho cùng hợp đồng. `contract-risk-job-events` chỉ ghi **một dòng kết quả
cuối** cho mỗi job (`event_id = outcome`: completed, failed hoặc cancelled). Worker kiểm đúng key schema lúc khởi động (`DescribeTable`)
và ghi bằng transaction có điều kiện để owner cũ không ghi đè owner mới khi SQS giao lại message.

1. **DynamoDB → Tables → Create table**: *Table name* = `contract-risk-jobs`, *Partition key* = `job_id` (String), *Table settings* = **Customize** → *Capacity mode* = **On-demand** → **Create table**.

![Tạo bảng DynamoDB](/images/5-Workshop/model/dynamodb-create.png)

2. Tạo bảng thứ hai `contract-risk-job-events`: *Partition key* = `job_id` (String), *Sort key* = `event_id` (String), On-demand.

![Hai bảng DynamoDB](/images/5-Workshop/5.4-Data-services/dynamodb-tables.png)

#### Kết nối DynamoDB với EC2

Worker chỉ được `GetItem`, `PutItem`, `UpdateItem`, `DescribeTable` trên hai bảng (statement `JobStateTables`). Đi qua
Gateway Endpoint DynamoDB.

1. **Trên EC2**, ghi tên bảng vào `.env` và kiểm tra key schema mà worker sẽ kiểm lúc khởi động:

```bash
source ~/cr.env
set_env WORKER_DYNAMODB_TABLE contract-risk-jobs
set_env WORKER_DYNAMODB_EVENTS_TABLE contract-risk-job-events
for T in contract-risk-jobs contract-risk-job-events; do
  aws dynamodb describe-table --table-name "$T" --query 'Table.[TableName,TableStatus,KeySchema]' --output json
done
aws dynamodb scan --table-name contract-risk-jobs --max-items 1 || echo "scan denied: not in the role, as designed"
```

![Kết nối DynamoDB từ EC2](/images/5-Workshop/model/dynamodb-connect-test.png)
