---
title: "Google OAuth"
date: 2026-01-01
weight: 4
chapter: false
pre: " <b> 5.2.4. </b> "
---

The **Sign in with Google** button uses OAuth 2.0: Google sends the user back to the API's `<APP_URL>/api/v1/auth/google/callback`. This section creates the OAuth client; the redirect URI is added once the CloudFront URL exists.

#### Create the OAuth client

1. [Google Cloud Console](https://console.cloud.google.com) → create a `contractguard-lab` project.

![Google Cloud project](/images/5-Workshop/web/google-project.png)

2. **APIs & Services → OAuth consent screen**: *User type* = External, fill in the app name and support email; under
   **Audience** keep *Testing* and add your `TEST_EMAIL` to **Test users**.

![OAuth consent screen](/images/5-Workshop/web/google-consent-screen.png)

3. **APIs & Services → Credentials → Create credentials → OAuth client ID**: *Application type* = **Web application**,
   name `contractguard-lab-web`. There is no CloudFront URL yet, so leave *Authorized redirect URIs* empty (added in 5.2.7.2).

![Create the OAuth client ID](/images/5-Workshop/web/google-create-client.png)

4. Copy the **Client ID** and **Client secret** (used right below, never saved to a file).

![Google OAuth client](/images/5-Workshop/web/google-oauth-client.png)

#### Connect the API to Google

1. **Secrets Manager → Store a new secret** → *Other type of secret* → **Key/value** tab: add the `ClientId` and `ClientSecret` rows with the copied values → **Next** → *Secret name* = `contractguard/staging-aws/google` → **Store**. ECS injects them into `Authentication__Google__ClientId/ClientSecret`.

![Google secret](/images/5-Workshop/web/secret-google.png)

The `<APP_URL>/api/v1/auth/google/callback` redirect URI can only be added once the CloudFront URL exists, in 5.2.7.2.
