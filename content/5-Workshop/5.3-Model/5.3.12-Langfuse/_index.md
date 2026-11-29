---
title: "Langfuse"
date: 2026-01-01
weight: 12
chapter: false
pre: " <b> 5.3.12. </b> "
---

The `monitoring` container collects every service's events (contract content and secrets stripped) and exports OTLP traces to Langfuse Cloud. Langfuse is an observation channel only: the worker never waits for it.

#### Create the project and API keys

1. Sign in to [cloud.langfuse.com](https://cloud.langfuse.com) (or `us.`/`jp.` by region) → **New project** → **Settings → API Keys → Create new API keys**, copy the *Public key* and *Secret key*.

{{% notice tip %}}
📸 **Screenshot to take:** Langfuse → project → **Settings → API Keys**: the new key pair (secret key hidden).
{{% /notice %}}

![Langfuse project](/images/5-Workshop/model/langfuse-project.png)

#### Connect monitoring to Langfuse

1. Store the keys in the secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** for `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` (the project key pair) → **Save**. The `config` service hands them to the right service only.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Edit** secret: the new `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` rows (values hidden).
{{% /notice %}}

![Adding keys to the secret](/images/5-Workshop/model/secret-add-langfuse.png)

2. **On EC2**, enable the export and check the key pair against the Langfuse API (the URL must match the project region):

```bash
source ~/cr.env
LF_URL=https://cloud.langfuse.com          # EU; US: https://us.cloud.langfuse.com, JP: https://jp.cloud.langfuse.com
set_env LANGFUSE_ENABLED true
set_env LANGFUSE_BASE_URL "$LF_URL"
read -rp "Langfuse public key: " LPK; read -rsp "Langfuse secret key: " LSK && echo
curl -s -u "$LPK:$LSK" "$LF_URL/api/public/projects" | python3 -c "import json,sys; print([p['name'] for p in json.load(sys.stdin)['data']])"
unset LSK
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: the Langfuse project name printed from the API.
{{% /notice %}}

![Langfuse connection](/images/5-Workshop/model/langfuse-connect-test.png)
