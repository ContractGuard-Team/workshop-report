---
title: "Blog 3"
date: 2026-11-29
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

{{% notice info %}}
✏️ **Cần điền:** thay toàn bộ nội dung trong dấu `[...]` bằng thông tin của bạn, rồi xóa hộp này.
{{% /notice %}}

# [Kiến trúc AWS Serverless]

&emsp; **Link bài đăng:** [https://www.facebook.com/groups/awsstudygroupfcj/permalink/2353172765447682/]

&emsp; **Ngày đăng:** [29/11/2026]

&emsp; **Chủ đề / dịch vụ AWS:** [Kiến trúc AWS Serverless – Xây dựng công cụ rút gọn URL với API Gateway, Lambda và DynamoDB]

### Tóm tắt

[Bài viết chia sẻ dự án thực hành xây dựng một công cụ rút gọn URL hoạt động trên AWS Serverless trong khoảng 30 phút. Dự án minh họa cách xây dựng ứng dụng có khả năng mở rộng, chi phí thấp mà không cần quản lý server, phù hợp với người mới học AWS.]

### Nội dung chính

* [Kiến trúc: Sử dụng API Gateway để nhận request, Lambda để xử lý logic và DynamoDB để lưu mã rút gọn cùng URL gốc.]
* [Triển khai: Lambda sử dụng Python và DynamoDB để tìm URL gốc, sau đó trả về HTTP 302 để chuyển hướng người dùng.]
* [Bài học chính: Thiết kế bảng DynamoDB đơn giản, truyền tham số URL qua API Gateway và cấu hình quyền IAM.]
* [Tối ưu chi phí: Tận dụng AWS Free Tier cho Lambda và DynamoDB, đồng thời thiết lập Budget Alert để theo dõi chi phí.]

### Hình ảnh minh họa

![Ảnh chụp bài đăng](/images/3-BlogsPosted/blog3.png)

### Tài liệu tham khảo

1. [AWS Free Tier](https://aws.amazon.com/free/serverless)
2. [Theo dõi Free Tier (AWS Billing)](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html?fbclid=IwY2xjawV4jlNleHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfWUHHKVy-S7suOU1myRX5WXotq8Tv_KhXCYnbXP9g0g2t8yBsb-cIDphCapY_aem_J5FRqOzU_TiUjld9QZS3XA)
3. [Lambda proxy integration cho HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html?fbclid=IwY2xjawV4jm1leHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfWiq6hnZCxNpC99OOsHt6rJL_tDg2HFpawduTM2huGduTAT6fKeLFN6C9rcw_aem_vo-PxR1nvWq8c3_bKISTJA)
4. [Boto3 DynamoDB get_item](https://docs.aws.amazon.com/boto3/latest/reference/services/dynamodb/table/get_item.html?fbclid=IwY2xjawV4joNleHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfUKy3LVvl2RaC15E9ViQX2dKu2vPWR_uoLHhF3iIRS2wz9qCKDZ_KllVzew4_aem_ADGWItkRZ035XI_Aza1WnQ)
