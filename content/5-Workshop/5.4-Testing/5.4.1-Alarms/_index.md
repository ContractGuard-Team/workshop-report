---
title: "Alerts with CloudWatch and SNS"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.4.1. </b> "
---

1. **SNS → Topics → Create topic** → *Standard*, *Name* = `contractguard-alerts` → **Create topic** → **Create subscription** → *Protocol* = Email, *Endpoint* = your email → **Create subscription**. Open the *AWS Notification – Subscription Confirmation* email → **Confirm subscription**.

![SNS topic](/images/5-Workshop/model/sns-topic.png)

2. Count errors in the API log: **CloudWatch → Log groups** → the API log group (`ContractGuard-StagingAws-ApiLogs...`) → **Metric filters → Create metric filter**: *Filter pattern* `{ $.LogLevel = "Error" }`, *Metric namespace* `ContractGuard`, *Metric name* `ApiErrors`, *Metric value* 1, *Default value* 0 → **Create metric filter**.

![API error metric filter](/images/5-Workshop/web/metric-filter.png)

3. **CloudWatch → Alarms → Create alarm → Select metric**, pick the metric and dimension from the table → *Conditions* = Greater/Equal the threshold → *Notification* = the `contractguard-alerts` topic (*In alarm*) → name it → **Create alarm**. Repeat for the 8 alarms:

![Creating an alarm](/images/5-Workshop/web/alarm-create.png)

| Alarm | Namespace / metric | Dimension | Threshold |
| --- | --- | --- | --- |
| `contractguard-web-api-errors` | `ContractGuard` / `ApiErrors` (the metric filter in step 2) | – | Sum ≥ 1 in 5 minutes |
| `contractguard-web-unhealthy-targets` | `AWS/ApplicationELB` / `UnHealthyHostCount` | The stack's LoadBalancer + TargetGroup | Max ≥ 1, 2 minutes |
| `contractguard-web-api-cpu` | `AWS/ECS` / `CPUUtilization` | The API's ClusterName + ServiceName | Avg ≥ 80%, 10 minutes |
| `contractguard-web-results-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contractguard-dev-analysis-results-dlq` | Max ≥ 1 |
| `contract-risk-requests-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contractguard-dev-analysis-requests-dlq` | Max ≥ 1 |
| `contract-risk-data-update-dlq` | `AWS/SQS` / `ApproximateNumberOfMessagesVisible` | `contract-risk-data-update-dlq` | Max ≥ 1 |
| `contract-risk-ec2-status` | `AWS/EC2` / `StatusCheckFailed` | The `contract-risk-ec2` InstanceId | Max ≥ 1, 2 minutes |
| `contract-risk-ec2-cpu` | `AWS/EC2` / `CPUUtilization` | The `contract-risk-ec2` InstanceId | Avg ≥ 90%, 15 minutes |

4. **CloudWatch → Alarms → All alarms**: 8 alarms, *OK* (or *Insufficient data* right after creation).

![Alarm list](/images/5-Workshop/web/web-alarms.png)

5. Test the alert path in CloudShell (the alarm returns to its real state at the next evaluation):

```bash
aws cloudwatch set-alarm-state --alarm-name contract-risk-ec2-cpu --state-value ALARM --state-reason "Workshop alert test"
```
