---
title: "Connect the API to Supabase"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.2.2.2. </b> "
---

1. Run the migrations with the `migrator` image (an EF Core bundle that applies only the
   missing migrations, then exits). The connection string is typed with `read -s`, so it is not echoed nor kept in the
   shell history:

```bash
cd ContractGuard
docker build -f backend/Dockerfile --target migrator -t contractguard-migrate .
read -rsp "Supabase connection string: " DB && echo
export Database__ConnectionString="$DB"
docker run --rm -e Database__ConnectionString contractguard-migrate
unset Database__ConnectionString
```

{{% notice note %}}
On an Apple-silicon Mac add `--platform linux/amd64` to both `docker build` and `docker run` above (the migration
bundle is built for `linux-x64`).
{{% /notice %}}

{{% notice tip %}}
📸 **Screenshot to take:** The terminal after `docker run ... contractguard-migrate`: the *Applying migration* and *Done* lines (connection string not shown).
{{% /notice %}}

![Running the migrations](/images/5-Workshop/web/supabase-migration-run.png)

2. Check: Supabase → **Table Editor** → pick the **`app`** schema: it lists `user_account`, `organization`, `contract`,
   `contract_version`, `analysis_run`, `clause`, `finding`, `chat_message`…

{{% notice warning %}}
Do not add the `app` schema to **Settings → Data API → Exposed schemas**. The web tables are read only by the .NET API
over a PostgreSQL connection; Supabase's Data API (used by Part B) exposes only the legal tables in `public`.
{{% /notice %}}

{{% notice tip %}}
📸 **Screenshot to take:** Supabase **Table Editor** on the `app` schema: the `user_account`, `contract`, `analysis_run`, `clause`, `finding`... tables.
{{% /notice %}}

![Web database migration](/images/5-Workshop/web/supabase-app-schema.png)

3. Store the connection string for the API: **Secrets Manager → Store a new secret** → *Other type of secret* → **Plaintext** tab, paste the connection string from 5.2.2.1 → **Next** → *Secret name* = `contractguard/staging-aws/database` → **Next** → **Store**. ECS injects it into the API's `Database__ConnectionString`.

{{% notice tip %}}
📸 **Screenshot to take:** Secrets Manager → **Store a new secret**: the *Plaintext* tab (connection string hidden) and the name `contractguard/staging-aws/database`.
{{% /notice %}}

![Database secret](/images/5-Workshop/web/secret-database.png)
