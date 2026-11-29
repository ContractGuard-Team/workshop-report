---
title: "Amazon EC2"
date: 2026-01-01
weight: 3
chapter: false
pre: " <b> 5.3.3. </b> "
---

Một EC2 chạy toàn bộ phần AI: 9 container Docker Compose dùng chung network `backend`, cộng 2 service systemd của data pipeline (mục 5.3.14). Máy không mở cổng nào; bạn vào máy bằng Session Manager.

#### Nội dung

- [5.3.3.1 Khởi tạo EC2 gắn role và vào bằng Session Manager](5.3.3.1-launch/)
- [5.3.3.2 Cài Docker, clone source và tạo .env](5.3.3.2-install/)
