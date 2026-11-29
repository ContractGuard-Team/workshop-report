---
title: "Cài collector và processor bằng systemd"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.14.1. </b> "
---

Collector và processor chạy ngoài Docker dưới dạng service systemd trên cùng EC2, dùng chung IAM role để đọc SQS, ghi S3 tham chiếu và lấy key Qdrant/Supabase từ Secrets Manager.

1. **Cài và chạy thử một văn bản** (`--limit 1` ghi thật vào S3/Supabase/Qdrant), sau đó bật hai service:

```bash
cd /opt/contract-risk-management
sudo sh infrastructure/ec2/data_pipeline_setup.sh
sudo -u contract-data test -r .env && sudo -u contract-data test -r models && echo "readable"
sudo systemctl stop contract-data-collector
sudo -u contract-data env PYTHONPATH="$PWD" \
  /opt/contract-risk/data-pipeline/.venv/bin/python -m data_pipeline collect --mode incremental --limit 1
sudo systemctl start contract-data-processor contract-data-collector
sudo systemctl status contract-data-collector contract-data-processor --no-pager
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả `systemctl status` của `contract-data-collector` và `contract-data-processor`: *active (running)*.
{{% /notice %}}

![Hai service systemd](/images/5-Workshop/5.6-Data-pipeline/pipeline-services.png)
