---
title: "Cảnh báo với CloudWatch và SNS"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.4.1. </b> "
---

1. **SNS → Topics → Create topic** → *Standard*, *Name* = `contractguard-alerts` → **Create topic** → **Create subscription** → *Protocol* = Email, *Endpoint* = email của bạn → **Create subscription**. Mở email *AWS Notification – Subscription Confirmation* → **Confirm subscription**. Nếu web và model ở hai tài khoản, làm bước này ở **cả hai** tài khoản: alarm chỉ gửi được tới topic cùng tài khoản.

{{% notice tip %}}
📸 **Ảnh cần chụp:** SNS → topic `contractguard-alerts` → tab **Subscriptions**: subscription email ở trạng thái *Confirmed*.
{{% /notice %}}

![SNS topic](/images/5-Workshop/model/sns-topic.png)

2. Đếm lỗi trong log API (tài khoản web): **CloudWatch → Log groups** → log group API (`ContractGuard-StagingAws-ApiLogs...`) → **Metric filters → Create metric filter**: *Filter pattern* `{ $.LogLevel = "Error" }` (log API ở dạng JSON, mỗi dòng có trường `LogLevel`) → **Next** → *Filter name* `contractguard-api-errors`, *Metric namespace* `ContractGuard`, *Metric name* `ApiErrors`, *Metric value* 1, *Default value* 0 → **Create metric filter**.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch → log group API → **Metric filters**: filter `{ $.LogLevel = "Error" }` → metric `ContractGuard/ApiErrors`.
{{% /notice %}}

![Metric filter lỗi API](/images/5-Workshop/web/metric-filter.png)

3. **CloudWatch → Alarms → Create alarm → Select metric**, chọn metric và dimension theo bảng → *Conditions* = Greater/Equal ngưỡng → *Notification* = topic `contractguard-alerts` (trạng thái *In alarm*) → đặt tên → **Create alarm**. Lặp lại cho 8 alarm: 5 alarm `contractguard-web-*` tạo ở tài khoản web, 3 alarm `contract-risk-*` tạo ở tài khoản model (metric EC2 và queue cập nhật dữ liệu nằm ở đó). Với alarm DLQ, mục *Missing data treatment* chọn *Treat missing data as good*, để queue không có tin nhắn không bị coi là lỗi.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch → **Create alarm**: metric đã chọn, điều kiện ngưỡng và mục *Notification* trỏ tới `contractguard-alerts`.
{{% /notice %}}

![Tạo alarm](/images/5-Workshop/web/alarm-create.png)

| Tài khoản | Alarm | Namespace / metric | Dimension | Ngưỡng |
| --- | --- | --- | --- | --- |
| Web | `contractguard-web-api-errors` | `ContractGuard` / `ApiErrors` (metric filter ở bước 2) | – | Sum ≥ 1 trong 5 phút |
| Web | `contractguard-web-unhealthy-targets` | `AWS/ApplicationELB` / `UnHealthyHostCount` | LoadBalancer + TargetGroup của stack | Max ≥ 1, 2 phút |
| Web | `contractguard-web-api-cpu` | `AWS/ECS` / `CPUUtilization` | ClusterName + ServiceName của API | Avg ≥ 80%, 10 phút |
| Web | `contractguard-web-results-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contractguard-dev-analysis-results-dlq` | Max ≥ 1 trong 5 phút |
| Web | `contractguard-web-requests-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contractguard-dev-analysis-requests-dlq` | Max ≥ 1 trong 5 phút |
| Model | `contract-risk-data-update-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contract-risk-data-update-dlq` | Max ≥ 1 trong 5 phút |
| Model | `contract-risk-ec2-status` | `AWS/EC2` / `StatusCheckFailed` | InstanceId của `contract-risk-ec2` | Max ≥ 1, 2 phút |
| Model | `contract-risk-ec2-cpu` | `AWS/EC2` / `CPUUtilization` | InstanceId của `contract-risk-ec2` | Avg ≥ 90%, 15 phút |

4. **CloudWatch → Alarms → All alarms**: tài khoản web có 5 alarm `contractguard-web-*`, tài khoản model có 3 alarm `contract-risk-*`. Trạng thái *OK*, hoặc *Insufficient data* lúc mới tạo và khi EC2 đang tắt.

{{% notice tip %}}
📸 **Ảnh cần chụp:** CloudWatch console ở tài khoản web → **Alarms → All alarms**: 5 alarm `contractguard-web-*`.
{{% /notice %}}

![Danh sách alarm](/images/5-Workshop/web/web-alarms.png)

5. Thử đường gửi cảnh báo trong CloudShell (alarm tự về trạng thái đúng ở lần đánh giá sau):

```bash
aws cloudwatch set-alarm-state --alarm-name contract-risk-ec2-cpu --state-value ALARM --state-reason "Workshop alert test"
```

Vài phút sau, email đăng ký ở bước 1 nhận thư *ALARM: "contract-risk-ec2-cpu" in Asia Pacific (Singapore)*. Muốn thử phía web thì đổi `--alarm-name` thành một alarm `contractguard-web-*` và chạy ở tài khoản web.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Hộp thư: email *ALARM* do SNS `contractguard-alerts` gửi, thấy tên alarm và lý do `Workshop alert test`.
{{% /notice %}}

![Email cảnh báo](/images/5-Workshop/model/model-alarms.png)
