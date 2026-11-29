---
title: "Legal data pipeline"
date: 2026-01-01
weight: 14
chapter: false
pre: " <b> 5.3.14. </b> "
---

The legal corpus used by RAG is loaded by two systemd services running outside Docker on the same EC2 host:
+ **collector**: takes a message from the `contract-risk-data-update` SQS queue, downloads documents from
  vanban.chinhphu.vn, stores the originals in the reference S3 bucket and hands the bytes in memory to the processor;
+ **processor**: text extraction/OCR, splitting per Article, validity and amendment relations, writes Supabase and
  dense + sparse vectors to Qdrant; retries failed jobs periodically.

#### Contents

- [5.3.14.1 Install the collector and processor with systemd](5.3.14.1-install/)
- [5.3.14.2 Trigger a collection through SQS and check the data](5.3.14.2-trigger/)
