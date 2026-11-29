---
title: "Tavily"
date: 2026-01-01
weight: 11
chapter: false
pre: " <b> 5.3.11. </b> "
---

Agents 2/3 use Tavily (`web_search` through MCP) when the legal store lacks evidence.

#### Create the API key

1. Sign in to [app.tavily.com](https://app.tavily.com) → **API Keys** → copy the default key (the Free plan is enough).

{{% notice tip %}}
📸 **Screenshot to take:** Tavily dashboard → **API Keys** (key hidden) and the remaining quota.
{{% /notice %}}

![Tavily API key](/images/5-Workshop/model/tavily-key.png)

#### Connect MCP to Tavily

1. Store the keys in the secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** for `TAVILY_API_KEY` (the Tavily key) → **Save**. The `config` service hands them to the right service only.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Edit** secret: the new `TAVILY_API_KEY` rows (values hidden).
{{% /notice %}}

![Adding keys to the secret](/images/5-Workshop/model/secret-add-tavily.png)

2. **On EC2**, run one query:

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
📸 **Screenshot to take:** The EC2 terminal: the list of 2 result titles.
{{% /notice %}}

![Tavily connection](/images/5-Workshop/model/tavily-connect-test.png)
