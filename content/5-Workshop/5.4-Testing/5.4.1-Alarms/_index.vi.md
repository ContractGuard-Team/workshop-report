---
title: "Cảnh báo với CloudWatch và SNS"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.4.1. </b> "
---

1. **SNS → Topics → Create topic** → *Standard*, *Name* = `contractguard-alerts` → **Create topic** → **Create subscription** → *Protocol* = Email, *Endpoint* = email của bạn → **Create subscription**. Mở email *AWS Notification – Subscription Confirmation* → **Confirm subscription**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SNS → topic `contractguard-alerts` → tab **Subscriptions**: subscription email ở trạng thái *Confirmed*.
{{% /notice %}}

![SNS topic](/images/5-Workshop/model/sns-topic.png)

2. Đếm lỗi trong log API: **CloudWatch → Log groups** → log group API (`ContractGuard-StagingAws-ApiLogs...`) → **Metric filters → Create metric filter**: *Filter pattern* `{ $.LogLevel = "Error" }`, *Metric namespace* `ContractGuard`, *Metric name* `ApiErrors`, *Metric value* 1, *Default value* 0 → **Create metric filter**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch → log group API → **Metric filters**: filter `{ $.LogLevel = "Error" }` → metric `ContractGuard/ApiErrors`.
{{% /notice %}}

![Metric filter lỗi API](/images/5-Workshop/web/metric-filter.png)

3. **CloudWatch → Alarms → Create alarm → Select metric**, chọn metric và dimension theo bảng → *Conditions* = Greater/Equal ngưỡng → *Notification* = topic `contractguard-alerts` (trạng thái *In alarm*) → đặt tên → **Create alarm**. Lặp lại cho 8 alarm:

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch → **Create alarm**: metric đã chọn, điều kiện ngưỡng và mục *Notification* trỏ tới `contractguard-alerts`.
{{% /notice %}}

![Tạo alarm](/images/5-Workshop/web/alarm-create.png)

| Alarm | Namespace / metric | Dimension | Ngưỡng |
| --- | --- | --- | --- |
| `contractguard-web-api-errors` | `ContractGuard` / `ApiErrors` (metric filter ở bước 2) | – | Sum ≥ 1 trong 5 phút |
| `contractguard-web-unhealthy-targets` | `AWS/ApplicationELB` / `UnHealthyHostCount` | LoadBalancer + TargetGroup của stack | Max ≥ 1, 2 phút |
| `contractguard-web-api-cpu` | `AWS/ECS` / `CPUUtilization` | ClusterName + ServiceName của API | Avg ≥ 80%, 10 phút |
| `contractguard-web-results-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contractguard-dev-analysis-results-dlq` | Max ≥ 1 |
| `contract-risk-requests-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contractguard-dev-analysis-requests-dlq` | Max ≥ 1 |
| `contract-risk-data-update-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contract-risk-data-update-dlq` | Max ≥ 1 |
| `contract-risk-ec2-status` | `AWS/EC2` / `StatusCheckFailed` | InstanceId của `contract-risk-ec2` | Max ≥ 1, 2 phút |
| `contract-risk-ec2-cpu` | `AWS/EC2` / `CPUUtilization` | InstanceId của `contract-risk-ec2` | Avg ≥ 90%, 15 phút |

4. **CloudWatch → Alarms → All alarms**: đủ 8 alarm, trạng thái *OK* (hoặc *Insufficient data* lúc mới tạo).

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch console → **Alarms → All alarms**: 4 alarm `contractguard-web-*` và 4 alarm `contract-risk-*`.
{{% /notice %}}

![Danh sách alarm](/images/5-Workshop/web/web-alarms.png)

5. Thử đường gửi cảnh báo trong CloudShell (alarm tự về trạng thái đúng ở lần đánh giá sau):

```bash
aws cloudwatch set-alarm-state --alarm-name contract-risk-ec2-cpu --state-value ALARM --state-reason "Workshop alert test"
```
