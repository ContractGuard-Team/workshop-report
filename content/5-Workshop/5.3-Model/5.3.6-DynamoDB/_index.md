---
title: "Amazon DynamoDB"
date: 2026-01-01
weight: 6
chapter: false
pre: " <b> 5.3.6. </b> "
---

#### Create the tables

`contract-risk-jobs` keeps **one row per contract** (key `contract:<contract_id>`): the running job, its lease, the
current location (`location`: worker → input_processing → agent → complete), `status`, `stage` and `progress`; the
row is overwritten at every step and kept until a new job arrives for the same contract. `contract-risk-job-events`
records **one final outcome row** per job (`event_id = outcome`: completed, failed or cancelled). The worker checks the key schema at start-up
(`DescribeTable`) and writes with conditional transactions so an old owner cannot overwrite a new one when SQS
redelivers a message.

1. **DynamoDB → Tables → Create table**: *Table name* = `contract-risk-jobs`, *Partition key* = `job_id` (String), *Table settings* = **Customize** → *Capacity mode* = **On-demand** → **Create table**.

![Creating a DynamoDB table](/images/5-Workshop/model/dynamodb-create.png)

2. Create the second table `contract-risk-job-events`: *Partition key* = `job_id` (String), *Sort key* = `event_id` (String), On-demand.

![Two DynamoDB tables](/images/5-Workshop/5.4-Data-services/dynamodb-tables.png)

#### Connect DynamoDB to EC2

The worker may only `GetItem`, `PutItem`, `UpdateItem` and `DescribeTable` on the two tables (statement
`JobStateTables`). Traffic goes through the DynamoDB Gateway Endpoint.

1. **On EC2**, write the table names into `.env` and check the key schema the worker verifies at start-up:

```bash
source ~/cr.env
set_env WORKER_DYNAMODB_TABLE contract-risk-jobs
set_env WORKER_DYNAMODB_EVENTS_TABLE contract-risk-job-events
for T in contract-risk-jobs contract-risk-job-events; do
  aws dynamodb describe-table --table-name "$T" --query 'Table.[TableName,TableStatus,KeySchema]' --output json
done
aws dynamodb scan --table-name contract-risk-jobs --max-items 1 || echo "scan denied: not in the role, as designed"
```

![DynamoDB connection from EC2](/images/5-Workshop/model/dynamodb-connect-test.png)
