---
title: "Tavily"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 5.3.11. </b> "
---

Agent 2/3 dùng Tavily (`web_search` qua MCP) khi kho pháp luật chưa đủ bằng chứng.

#### Tạo API key

1. Đăng nhập [app.tavily.com](https://app.tavily.com) → **API Keys** → copy key mặc định (gói Free đủ cho bài lab).

{{% notice tip %}}
📸 **Ảnh cần chụp:** Tavily dashboard → **API Keys** (che key) và hạn mức còn lại.
{{% /notice %}}

![API key Tavily](/images/5-Workshop/model/tavily-key.png)

#### Kết nối MCP với Tavily

1. Lưu key vào secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** cho `TAVILY_API_KEY` (key Tavily) → **Save**. Service `config` sẽ cấp các khóa này cho đúng service cần dùng.

{{% notice tip %}}
📸 **Ảnh cần chụp:** Secrets Manager → **Edit** secret: các dòng mới `TAVILY_API_KEY` (che giá trị).
{{% /notice %}}

![Thêm khóa vào secret](/images/5-Workshop/model/secret-add-tavily.png)

2. **Trên EC2**, gọi thử một truy vấn:

```bash
aws secretsmanager get-secret-value \
  --secret-id contract-risk/prod/api-keys \
  --region ap-southeast-1 \
  --query SecretString \
  --output text | python3 -c '
import json, sys, urllib.request, urllib.error

secrets = json.load(sys.stdin)
key = secrets.get("TAVILY_API_KEY")

print("===== EC2 -> TAVILY =====")
print("API KEY:", "SET" if key else "MISSING")

if not key:
    sys.exit("FAILED: Missing TAVILY_API_KEY")

payload = {
    "query": "Bo luat Dan su 2015 dieu 351",
    "search_depth": "basic",
    "country": "vietnam",
    "max_results": 2
}

req = urllib.request.Request(
    "https://api.tavily.com/search",
    data=json.dumps(payload).encode(),
    headers={
        "Authorization": "Bearer " + key,
        "Content-Type": "application/json"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=30) as res:
        data = json.load(res)
        print("HTTP Status:", res.status)
        print("Tavily: CONNECTED")
        print("Results:", len(data.get("results", [])))

        for i, r in enumerate(data.get("results", []), 1):
            print("\n[" + str(i) + "]", r.get("title"))
            print("URL:", r.get("url"))

except urllib.error.HTTPError as e:
    print("HTTP Status:", e.code)
    sys.exit("Tavily: FAILED")

except Exception as e:
    sys.exit("Connection FAILED: " + type(e).__name__)
'
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal EC2: danh sách 2 tiêu đề kết quả tìm kiếm.
{{% /notice %}}

![Kết nối Tavily](/images/5-Workshop/model/tavily-connect-test.png)
