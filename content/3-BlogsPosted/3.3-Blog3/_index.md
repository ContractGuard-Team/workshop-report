---
title: "Blog 3"
date: 2026-11-29
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

{{% notice info %}}
✏️ **To fill in:** replace everything inside `[...]` with your own information, then delete this box.
{{% /notice %}}

# [AWS Serverless Architecture]

&emsp; **Post link:** [https://www.facebook.com/groups/awsstudygroupfcj/permalink/2353172765447682/]

&emsp; **Published on:** [11/29/2026]

&emsp; **Topic / AWS service:** [AWS Serverless Architecture – URL Shortener using API Gateway, Lambda, and DynamoDB]

### Summary

[The article describes a hands-on project that builds a working URL Shortener on AWS Serverless in approximately 30 minutes. It demonstrates how to create a scalable, low-cost application without managing servers, making it suitable for beginners learning AWS cloud services.]

### Key points

* [Architecture: Uses Amazon API Gateway to receive requests, AWS Lambda to process them, and Amazon DynamoDB to store short codes and original URLs.]
* [Implementation: Lambda uses Python and DynamoDB to retrieve the original URL and returns an HTTP 302 redirect.]
* [Key Lessons: Simple DynamoDB table design, passing URL parameters through API Gateway, and configuring IAM permissions.]
* [Cost Optimization: Leverages AWS Free Tier benefits for Lambda and DynamoDB, while recommending AWS Budget Alerts to monitor costs.]

### Illustration

![Screenshot of the post](/images/3-BlogsPosted/blog3.png)

### References

1. [AWS Free Tier](https://aws.amazon.com/free/serverless)
2. [Theo dõi Free Tier (AWS Billing)](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html?fbclid=IwY2xjawV4jlNleHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfWUHHKVy-S7suOU1myRX5WXotq8Tv_KhXCYnbXP9g0g2t8yBsb-cIDphCapY_aem_J5FRqOzU_TiUjld9QZS3XA)
3. [Lambda proxy integration cho HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html?fbclid=IwY2xjawV4jm1leHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfWiq6hnZCxNpC99OOsHt6rJL_tDg2HFpawduTM2huGduTAT6fKeLFN6C9rcw_aem_vo-PxR1nvWq8c3_bKISTJA)
4. [Boto3 DynamoDB get_item](https://docs.aws.amazon.com/boto3/latest/reference/services/dynamodb/table/get_item.html?fbclid=IwY2xjawV4joNleHRuA2FlbQIxMABwZG9mAWJyaWQRMWJSbk9VVEF4U21TQmJpM09zcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfUKy3LVvl2RaC15E9ViQX2dKu2vPWR_uoLHhF3iIRS2wz9qCKDZ_KllVzew4_aem_ADGWItkRZ035XI_Aza1WnQ)
