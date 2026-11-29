---
title: "Google Gemini API"
date: 2026-01-01
weight: 8
chapter: false
pre: " <b> 5.3.8. </b> "
---

The three agents call Google Gemini (`gemini-3.5-flash-lite`) over REST. The Gemini key lives **only** in `.env` on EC2 (the code reads `GEMINI_API_KEY` from the environment, not from Secrets Manager).

#### Create the API key

1. Open [Google AI Studio](https://aistudio.google.com) → **Get API key** → **Create API key**, pick a Google Cloud project. Copy the key (paste it only into the command below).

{{% notice tip %}}
📸 **Screenshot to take:** Google AI Studio → **API keys**: the new key (value hidden).
{{% /notice %}}

![Gemini API key](/images/5-Workshop/model/gemini-key.png)

#### Connect the agents to Gemini

1. **On EC2**, write the key into `.env` (typed hidden) and call the model API once:

```bash
cd /opt/contract-risk-management

for n in 1 2 3; do
  echo "========== AGENT $n =========="

  python -c '
import json
from dotenv import dotenv_values

env = dotenv_values(".env")
print(json.dumps({
    "key": env.get("GEMINI_API_KEY") or env.get("GOOGLE_API_KEY"),
    "model": env.get("AGENT_" + __import__("sys").argv[1] + "_MODEL")
             or env.get("GEMINI_MODEL")
}))
' "$n" | docker compose exec -T "agent-$n" python -c '
import os, sys, json, urllib.request, urllib.error

config = json.load(sys.stdin)

key = config.get("key")
model = config.get("model")

if not key:
    sys.exit("FAILED: API key missing")

if not model:
    sys.exit("FAILED: Model missing")

model = model.removeprefix("models/")
print("Model:", model)

url = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    + model + ":generateContent"
)

payload = {
    "contents": [
        {"parts": [{"text": "Reply only with OK"}]}
    ]
}

req = urllib.request.Request(
    url,
    data=json.dumps(payload).encode(),
    headers={
        "x-goog-api-key": key,
        "Content-Type": "application/json"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=30) as res:
        print("HTTP status:", res.status)
        print("Gemini API: CONNECTED")

except urllib.error.HTTPError as e:
    print("HTTP status:", e.code)
    print("Gemini API: FAILED")
    try:
        print("Error:", json.loads(e.read())["error"]["status"])
    except Exception:
        print("Error:", e.reason)
    sys.exit(1)

except Exception as e:
    print("Connection FAILED:", type(e).__name__)
    sys.exit(1)
'
done
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: `Gemini model endpoint: 200` and the `1` from `grep -c` (key not shown).
{{% /notice %}}

![Gemini connection](/images/5-Workshop/model/gemini-connect-test.png)
