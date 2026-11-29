---
title: "Alerts with CloudWatch and SNS"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.4.1. </b> "
---

1. **SNS → Topics → Create topic** → *Standard*, *Name* = `contractguard-alerts` → **Create topic** → **Create subscription** → *Protocol* = Email, *Endpoint* = your email → **Create subscription**. Open the *AWS Notification – Subscription Confirmation* email → **Confirm subscription**. If web and model live in two accounts, do this step in **both**: an alarm can only notify a topic in its own account.

{{% notice tip %}}
📸 **Screenshot to take:** SNS → topic `contractguard-alerts` → **Subscriptions** tab: the email subscription *Confirmed*.
{{% /notice %}}

![SNS topic](/images/5-Workshop/model/sns-topic.png)

2. Count errors in the API log (web account): **CloudWatch → Log groups** → the API log group (`ContractGuard-StagingAws-ApiLogs...`) → **Metric filters → Create metric filter**: *Filter pattern* `{ $.LogLevel = "Error" }` (the API logs JSON, each line has a `LogLevel` field) → **Next** → *Filter name* `contractguard-api-errors`, *Metric namespace* `ContractGuard`, *Metric name* `ApiErrors`, *Metric value* 1, *Default value* 0 → **Create metric filter**.

{{% notice tip %}}
📸 **Screenshot to take:** CloudWatch → the API log group → **Metric filters**: `{ $.LogLevel = "Error" }` → metric `ContractGuard/ApiErrors`.
{{% /notice %}}

![API error metric filter](/images/5-Workshop/web/metric-filter.png)

3. **CloudWatch → Alarms → Create alarm → Select metric**, pick the metric and dimension from the table → *Conditions* = Greater/Equal the threshold → *Notification* = the `contractguard-alerts` topic (*In alarm*) → name it → **Create alarm**. Repeat for the 8 alarms: the 5 `contractguard-web-*` alarms in the web account, the 3 `contract-risk-*` alarms in the model account (the EC2 metrics and the data-update queue live there). For the DLQ alarms set *Missing data treatment* to *Treat missing data as good*, so an empty queue does not count as a failure.

{{% notice tip %}}
📸 **Screenshot to take:** CloudWatch → **Create alarm**: the selected metric, the threshold condition and *Notification* pointing to `contractguard-alerts`.
{{% /notice %}}

![Creating an alarm](/images/5-Workshop/web/alarm-create.png)

| Account | Alarm | Namespace / metric | Dimension | Threshold |
| --- | --- | --- | --- | --- |
| Web | `contractguard-web-api-errors` | `ContractGuard` / `ApiErrors` (the metric filter in step 2) | – | Sum ≥ 1 in 5 minutes |
| Web | `contractguard-web-unhealthy-targets` | `AWS/ApplicationELB` / `UnHealthyHostCount` | The stack's LoadBalancer + TargetGroup | Max ≥ 1, 2 minutes |
| Web | `contractguard-web-api-cpu` | `AWS/ECS` / `CPUUtilization` | The API's ClusterName + ServiceName | Avg ≥ 80%, 10 minutes |
| Web | `contractguard-web-results-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contractguard-dev-analysis-results-dlq` | Max ≥ 1 in 5 minutes |
| Web | `contractguard-web-requests-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contractguard-dev-analysis-requests-dlq` | Max ≥ 1 in 5 minutes |
| Model | `contract-risk-data-update-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | QueueName `contract-risk-data-update-dlq` | Max ≥ 1 in 5 minutes |
| Model | `contract-risk-ec2-status` | `AWS/EC2` / `StatusCheckFailed` | The `contract-risk-ec2` InstanceId | Max ≥ 1, 2 minutes |
| Model | `contract-risk-ec2-cpu` | `AWS/EC2` / `CPUUtilization` | The `contract-risk-ec2` InstanceId | Avg ≥ 90%, 15 minutes |

4. **CloudWatch → Alarms → All alarms**: 5 `contractguard-web-*` alarms in the web account, 3 `contract-risk-*` alarms in the model account. *OK*, or *Insufficient data* right after creation and while the EC2 is stopped.

{{% notice tip %}}
📸 **Screenshot to take:** CloudWatch console in the web account → **Alarms → All alarms**: the 5 `contractguard-web-*` alarms.
{{% /notice %}}

![Alarm list](/images/5-Workshop/web/web-alarms.png)

5. Test the alert path in CloudShell (the alarm returns to its real state at the next evaluation):

```bash
aws cloudwatch set-alarm-state --alarm-name contract-risk-ec2-cpu --state-value ALARM --state-reason "Workshop alert test"
```
A few minutes later the email subscribed in step 1 receives *ALARM: "contract-risk-ec2-cpu" in Asia Pacific (Singapore)*. To test the web side, change `--alarm-name` to a `contractguard-web-*` alarm and run it in the web account.

{{% notice tip %}}
📸 **Screenshot to take:** The inbox: the *ALARM* email sent by the `contractguard-alerts` SNS topic, showing the alarm name and the `Workshop alert test` reason.
{{% /notice %}}

![Alert email](/images/5-Workshop/model/model-alarms.png)
