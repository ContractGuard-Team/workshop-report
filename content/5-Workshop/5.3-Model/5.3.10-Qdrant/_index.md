---
title: "Qdrant Cloud"
date: 2026-01-01
weight: 10
chapter: false
pre: " <b> 5.3.10. </b> "
---

Qdrant Cloud holds the vectors of every legal article (1024-d e5 dense + sparse). `mcp` searches it for `legal_search`; the processor writes it and creates the `legal_documents` collection and indexes on its first run.

#### Create the cluster

1. Sign in to [cloud.qdrant.io](https://cloud.qdrant.io) → **Create cluster** → **Free** plan, AWS provider, a region near Singapore. Once the cluster is *Healthy*, open **API Keys** → **Create** and copy the cluster URL (like `https://<id>.<region>.aws.cloud.qdrant.io:6333`) and the API key.

{{% notice tip %}}
📸 **Screenshot to take:** Qdrant Cloud → **Clusters**: the cluster *Healthy* on the Free plan (API key hidden).
{{% /notice %}}

![Qdrant cluster](/images/5-Workshop/model/qdrant-cluster.png)

#### Connect MCP and the data pipeline to Qdrant

1. Store the keys in the secret: **Secrets Manager** → `contract-risk/prod/api-keys` → **Retrieve secret value** → **Edit** → **Add row** for `QDRANT_URL`, `QDRANT_API_KEY` (cluster URL and API key) → **Save**. The `config` service hands them to the right service only.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Edit** secret: the new `QDRANT_URL`, `QDRANT_API_KEY` rows (values hidden).
{{% /notice %}}

![Adding keys to the secret](/images/5-Workshop/model/secret-add-qdrant.png)

2. **On EC2**, call the REST API on port 6333 (the Security Group opened outbound 6333 in 5.3.2.1):

```bash
source ~/cr.env
set_env QDRANT_COLLECTION legal_documents
read -rp "Qdrant URL: " QURL; read -rsp "Qdrant API key: " QKEY && echo
curl -s -H "api-key: $QKEY" "$QURL/collections"; echo      # {"result":{"collections":[]},"status":"ok",...}
unset QKEY
```

{{% notice tip %}}
📸 **Screenshot to take:** The EC2 terminal: the `"status":"ok"` JSON from `/collections`.
{{% /notice %}}

![Qdrant connection](/images/5-Workshop/model/qdrant-connect-test.png)
