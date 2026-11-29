---
title: "Qdrant Cloud"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 5.3.10. </b> "
---

Qdrant Cloud giữ vector của từng Điều luật (dense e5 1024 chiều + sparse). `mcp` tìm kiếm ở đây cho `legal_search`; processor ghi vào và tự tạo collection `legal_documents` cùng các index ở lần chạy đầu.

#### Tạo cluster

1. Đăng nhập [cloud.qdrant.io](https://cloud.qdrant.io) → **Create cluster** → gói **Free**, nhà cung cấp AWS, region gần Singapore. Khi cluster *Healthy*, vào **API Keys** → **Create**, copy URL cluster (dạng `https://<id>.<region>.aws.cloud.qdrant.io:6333`) và API key.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Qdrant Cloud → **Clusters**: cluster *Healthy*, gói Free (che API key).
{{% /notice %}}

![Cluster Qdrant](/images/5-Workshop/model/qdrant-cluster.png)

#### Kết nối MCP và data pipeline với Qdrant

1. Lưu key vào secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** cho `QDRANT_URL`, `QDRANT_API_KEY` (URL cluster và API key) → **Save**. Service `config` sẽ cấp các khóa này cho đúng service cần dùng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Edit** secret: các dòng mới `QDRANT_URL`, `QDRANT_API_KEY` (che giá trị).
{{% /notice %}}

![Thêm khóa vào secret](/images/5-Workshop/model/secret-add-qdrant.png)

2. **Trên EC2**, gọi thử REST API qua cổng 6333 (Security Group đã mở outbound 6333 ở mục 5.3.2.1):

```bash
source ~/cr.env
set_env QDRANT_COLLECTION legal_documents
read -rp "Qdrant URL: " QURL; read -rsp "Qdrant API key: " QKEY && echo
curl -s -H "api-key: $QKEY" "$QURL/collections"; echo      # {"result":{"collections":[]},"status":"ok",...}
unset QKEY
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: JSON `"status":"ok"` từ `/collections`.
{{% /notice %}}

![Kết nối Qdrant](/images/5-Workshop/model/qdrant-connect-test.png)
