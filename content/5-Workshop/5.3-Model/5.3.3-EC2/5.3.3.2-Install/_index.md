---
title: "Install Docker, clone the source and create .env"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.3.2. </b> "
---

Run on EC2 (Session Manager, user `ubuntu`).

1. Install Docker Engine + the Compose plugin from Docker's official repository, Git, Python 3.12 and the AWS CLI:

```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl git python3.12-venv
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo snap install aws-cli --classic
sudo usermod -aG docker ubuntu
exit   # exit, then run "sudo su - ubuntu" again to pick up the docker group
```

{{% notice tip %}}
📸 **Screenshot to take:** The Session Manager terminal at the end of the install: `docker-ce`, `docker-compose-plugin` and `aws-cli` installed with no error.
{{% /notice %}}

![Installing Docker on EC2](/images/5-Workshop/model/docker-install.png)

2. Check the tools and clone the repository into `/opt` (the data pipeline runs with `ProtectHome=true`, so it cannot
   read a checkout under `/home`). For a private repo, enter your username and a Personal Access Token when Git asks;
   **never** put the token in the URL.

```bash
docker version && docker compose version && python3.12 --version && aws sts get-caller-identity
sudo install -d -m 755 -o ubuntu -g ubuntu /opt/contract-risk-management
git clone https://github.com/<ORG>/contract-risk-management.git /opt/contract-risk-management
cd /opt/contract-risk-management && git rev-parse --short HEAD
```

{{% notice tip %}}
📸 **Screenshot to take:** The Session Manager terminal after `docker version && docker compose version && aws sts get-caller-identity`: Compose ≥ 2.24 and an `Arn` containing `assumed-role/ContractRisk-EC2-Role`.
{{% /notice %}}

![Docker installed](/images/5-Workshop/5.5-Deploy-EC2/docker-installed.png)

3. Create `.env` (generates 8 random `CONFIG_TOKEN_*`) and the `~/cr.env` variables file on EC2 with the `set_env`
   helper. The service sections below use `set_env` to write their connection settings into `.env`:

```bash
cd /opt/contract-risk-management
umask 077
python3.12 scripts/init_env.py
chmod 600 .env
cat > ~/cr.env <<'EOF'
export AWS_REGION=ap-southeast-1 AWS_DEFAULT_REGION=ap-southeast-1
set_env() { local f=/opt/contract-risk-management/.env
  if grep -q "^$1=" "$f"; then sed -i "s|^$1=.*|$1=$2|" "$f"; else echo "$1=$2" >> "$f"; fi; }
EOF
echo "export ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)" >> ~/cr.env
grep -q "source ~/cr.env" ~/.bashrc || echo "source ~/cr.env" >> ~/.bashrc
source ~/cr.env
set_env APP_ENV production
set_env AWS_REGION "$AWS_REGION"
set_env WORKER_ENABLED false
set_env IMAGE_TAG "release-$(git rev-parse --short HEAD)"
set_env HF_HUB_OFFLINE 1
grep -E "^(APP_ENV|AWS_REGION|WORKER_ENABLED|IMAGE_TAG)=" .env
```

4. Download the embedding and reranker models (`models/` is not in Git; the runtime is offline with `HF_HUB_OFFLINE=1`):

```bash
python3.12 -m venv .venv312
.venv312/bin/python -m pip install -q -r infrastructure/requirements/mcp.txt
.venv312/bin/python scripts/download_models.py
chmod -R a+rX models && du -sh models
```

{{% notice tip %}}
📸 **Screenshot to take:** The `du -sh models` output after `download_models.py` finishes (about 3.3 GB).
{{% /notice %}}

![Models downloaded](/images/5-Workshop/5.5-Deploy-EC2/models-downloaded.png)
