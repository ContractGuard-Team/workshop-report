---
title: "Create the Supabase project"
date: 2026-01-01
weight: 1
chapter: false
pre: " <b> 5.2.2.1. </b> "
---

1. Sign in to [supabase.com](https://supabase.com) → **New project**: pick a name (e.g. `contractguard-lab`), set a
   strong database password and keep it in a password manager, choose the **Southeast Asia (Singapore)** region.

![Create the Supabase project](/images/5-Workshop/web/supabase-new-project.png)

2. Once the project is ready, click **Connect** → **Connection string** tab → **Session pooler** (port `5432`). Turn
   that string into the form the .NET API reads (keep the `Host` and `Username` Supabase shows):

```text
Host=aws-0-<region>.pooler.supabase.com;Port=5432;Database=postgres;Username=postgres.<project-ref>;Password=<database-password>;SSL Mode=Require
```

![Supabase connection string](/images/5-Workshop/web/supabase-connect.png)
