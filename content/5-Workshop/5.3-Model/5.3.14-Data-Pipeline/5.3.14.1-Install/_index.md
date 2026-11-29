---
title: "Install the collector and processor with systemd"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.3.14.1. </b> "
---

The collector and processor run outside Docker as systemd services on the same EC2, sharing the IAM role to read SQS, write the reference S3 bucket and fetch the Qdrant/Supabase keys from Secrets Manager.

1. **Install and try one document** (`--limit 1` really writes to S3/Supabase/Qdrant), then start both services:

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
📸 **Screenshot to take:** The `systemctl status` output of `contract-data-collector` and `contract-data-processor`: *active (running)*.
{{% /notice %}}

![Two systemd services](/images/5-Workshop/5.6-Data-pipeline/pipeline-services.png)
