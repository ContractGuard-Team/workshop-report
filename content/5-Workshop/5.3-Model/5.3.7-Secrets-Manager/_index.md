---
title: "AWS Secrets Manager"
date: 2026-01-01
weight: 7
chapter: false
pre: " <b> 5.3.7. </b> "
---

#### Create the secret

The `config` service reads this JSON secret at start-up and gives each service **only the keys it is allowed**
(`config/policy.json`): for example only `mcp` gets the Qdrant/Supabase/Tavily keys, only `monitoring` gets the Langfuse
keys. This step creates the secret with two random internal tokens; the Supabase, Qdrant, Tavily and Langfuse keys are
added in each service's section.

1. In CloudShell, generate two random internal tokens (copy the output for the next step):

```bash
openssl rand -hex 32   # INTERNAL_API_TOKEN
openssl rand -hex 32   # MCP_API_TOKEN
```

2. **Secrets Manager → Store a new secret** → *Other type of secret* → **Key/value** tab: the `INTERNAL_API_TOKEN` and `MCP_API_TOKEN` rows with the two tokens → **Next** → *Secret name* = `contract-risk/prod/api-keys` → **Next** → **Store**.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Store a new secret**: the *Key/value* tab with the `INTERNAL_API_TOKEN` and `MCP_API_TOKEN` rows (values hidden), name `contract-risk/prod/api-keys`.
{{% /notice %}}

![Creating the api-keys secret](/images/5-Workshop/model/secret-api-keys-create.png)

#### Connect the config service to Secrets Manager

The EC2 role may only `GetSecretValue` this one secret (statement `ReadProjectApiKeys`). The `config` container
uses that role; every other service only talks to `config` with its own `CONFIG_TOKEN_*`.

1. **On EC2**, point `.env` at the secret and check the role can read it (prints **key names only**, never values):

```bash
source ~/cr.env
set_env API_KEYS_SECRET_ID contract-risk/prod/api-keys
python3 -c "import json,sys; print(sorted(json.load(sys.stdin)))" <<< \
  "$(aws secretsmanager get-secret-value --secret-id contract-risk/prod/api-keys --query SecretString --output text)"
```

For now you see `INTERNAL_API_TOKEN` and `MCP_API_TOKEN`; after the Supabase, Qdrant, Tavily and Langfuse sections there are 10.

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: the key-name list `['INTERNAL_API_TOKEN', 'MCP_API_TOKEN']` (no value).
{{% /notice %}}

![Reading the secret from EC2](/images/5-Workshop/model/secrets-connect-test.png)
