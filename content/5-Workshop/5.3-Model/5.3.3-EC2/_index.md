---
title: "Amazon EC2"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3.3. </b> "
---

One EC2 instance runs the whole AI side: 9 Docker Compose containers on a shared `backend` network, plus the 2 systemd services of the data pipeline (5.3.14). The instance opens no port; you reach it through Session Manager.

#### Contents

- [5.3.3.1 Launch EC2 with the role and connect with Session Manager](5.3.3.1-launch/)
- [5.3.3.2 Install Docker, clone the source and create .env](5.3.3.2-install/)
