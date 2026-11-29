---
title: "Testing on the web"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.4.2. </b> "
---

Test as a real user in the browser, with the real model behind it.

1. Open `APP_URL` → **Sign up** with the `TEST_EMAIL` address (5.2.3) → open the verification email → sign in. Also
   try **Sign in with Google** with an account added to *Test users*.

{{% notice tip %}}
📸 **Screenshot to take:** A collage: the **Sign up** form, the verification email from SES, and the contract list after signing in.
{{% /notice %}}

![Sign-up and email verification](/images/5-Workshop/web/web-register-verify.png)

2. **Contracts → Upload a new contract**, pick `contracts/examples/sample-contract.pdf` from the web repository (a sample
   contract with no real data).

{{% notice tip %}}
📸 **Screenshot to take:** The **Upload a new contract** page with `sample-contract.pdf` selected, and the **contract context** dialog.
{{% /notice %}}

![Uploading the sample contract](/images/5-Workshop/web/web-upload-dialog.png)

3. Fill in the **contract context** dialog and confirm: the *Analysing the contract* page shows each step as the worker sends `progress`.

{{% notice tip %}}
📸 **Screenshot to take:** The *Analysing the contract* page with the running steps (optionally with the EC2 logs at the same time).
{{% /notice %}}

![Analysis progress](/images/5-Workshop/model/e2e-progress.png)

4. When done, the results page shows the real analysis: overall risk score, risks by level with verbatim quotes and legal grounds, suggested rewrites; click a risk → **View in document** jumps to the clause.

{{% notice tip %}}
📸 **Screenshot to take:** The results page of the contract analysed by the real model: risk score, one risk opened with its quote and legal grounds, suggested rewrite.
{{% /notice %}}

![Analysis result](/images/5-Workshop/model/e2e-result.png)

5. The **Checklist** tab lists the 20 CY/PR/TP items; **Export report** downloads PDF and DOCX.

{{% notice tip %}}
📸 **Screenshot to take:** The **Checklist** tab and the downloaded PDF report opened locally.
{{% /notice %}}

![Checklist and report](/images/5-Workshop/web/web-report-export.png)

6. Ask the chatbot about the contract (e.g. "May the provider keep customer data after the contract ends?"): Agent 3 answers within 3 minutes, with clause citation buttons.

{{% notice tip %}}
📸 **Screenshot to take:** The chat box: the question, the AI assistant's answer and the clause citation buttons.
{{% /notice %}}

![Chatbot](/images/5-Workshop/model/e2e-chat.png)

7. Analyse again and click **Cancel** while it runs: the worker stops within seconds and the page shows the cancelled state.

{{% notice tip %}}
📸 **Screenshot to take:** The contract page after clicking **Cancel** (cancelled state).
{{% /notice %}}

![Cancelling an analysis](/images/5-Workshop/model/e2e-cancel.png)

#### Error scenarios on the web

| Web scenario | How | Expected | Actual result |
| --- | --- | --- | --- |
| Wrong file format | Upload a `.txt` file or a PDF over 20 MB | The UI rejects it, no new object in `quarantine/` | [fill in] |
| Model down | On EC2 run `docker compose stop worker`, then analyse a contract | After 10 minutes the page marks the job `failed` (no worker picked it up); `docker compose start worker` to recover | [fill in] |
| Cancel midway | Click **Cancel** during an analysis | The page shows cancelled; DynamoDB `outcome = cancelled` | [fill in] |
| Several contracts at once | Upload 3 contracts in a row | All 3 finish in turn, none lost | [fill in] |
| Wrong password | Sign in with a wrong password | An error message that does not reveal whether the email exists | [fill in] |