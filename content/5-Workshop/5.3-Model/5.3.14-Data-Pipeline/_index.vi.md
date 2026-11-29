---
title: "Data pipeline pháp luật"
date: 2026-01-01
weight: 14
chapter: false
pre: " <b> 5.3.14. </b> "
---

Kho pháp luật cho RAG được nạp bởi hai service systemd chạy ngoài Docker trên cùng EC2:
+ **collector**: nhận message từ SQS `contract-risk-data-update`, tải văn bản từ vanban.chinhphu.vn, lưu bản gốc lên
  S3 tham chiếu, chuyển bytes trong RAM sang processor;
+ **processor**: trích text/OCR, tách theo Điều, tính hiệu lực và quan hệ sửa đổi, ghi Supabase và vector dense +
  sparse vào Qdrant; định kỳ retry job lỗi.

#### Nội dung

- [5.3.14.1 Cài collector và processor bằng systemd](5.3.14.1-install/)
- [5.3.14.2 Kích hoạt thu thập qua SQS và kiểm tra dữ liệu](5.3.14.2-trigger/)
