---
title: "Cài Docker, clone source và tạo .env"
date: 2026-01-01
weight: 2
chapter: false
pre: " <b> 5.3.3.2. </b> "
---

Chạy trên EC2 (Session Manager, user `ubuntu`).

1. Cài Docker Engine + Compose plugin từ kho chính thức của Docker, Git, Python 3.12 và AWS CLI:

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
exit   # thoát rồi chạy lại "sudo su - ubuntu" để nhận nhóm docker
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal Session Manager cuối lệnh cài đặt: `docker-ce`, `docker-compose-plugin` và `aws-cli` cài xong, không lỗi.
{{% /notice %}}

![Cài Docker trên EC2](/images/5-Workshop/model/docker-install.png)

2. Kiểm tra công cụ và clone repository vào `/opt` (data pipeline chạy với `ProtectHome=true` nên không đọc được
   thư mục trong `/home`). Repo private: khi Git hỏi, nhập username và Personal Access Token; **không** ghi token vào URL.

```bash
docker version && docker compose version && python3.12 --version && aws sts get-caller-identity
sudo install -d -m 755 -o ubuntu -g ubuntu /opt/contract-risk-management
git clone https://github.com/<ORG>/contract-risk-management.git /opt/contract-risk-management
cd /opt/contract-risk-management && git rev-parse --short HEAD
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Terminal Session Manager sau lệnh `docker version && docker compose version && aws sts get-caller-identity`: Compose ≥ 2.24 và `Arn` chứa `assumed-role/ContractRisk-EC2-Role`.
{{% /notice %}}

![Docker đã cài](/images/5-Workshop/5.5-Deploy-EC2/docker-installed.png)

3. Tạo `.env` (sinh 8 token `CONFIG_TOKEN_*` ngẫu nhiên) và file biến `~/cr.env` trên EC2 với hàm `set_env`. Các
   mục dịch vụ sau dùng `set_env` để ghi cấu hình kết nối vào `.env`:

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

4. Tải model embedding và reranker (`models/` không đi theo Git, runtime chạy offline với `HF_HUB_OFFLINE=1`):

```bash
python3.12 -m venv .venv312
.venv312/bin/python -m pip install -q -r infrastructure/requirements/mcp.txt
.venv312/bin/python scripts/download_models.py
chmod -R a+rX models && du -sh models
```

{{% notice tip %}}
📸 **Ảnh cần chụp:** Kết quả `du -sh models` sau khi `download_models.py` chạy xong (khoảng 3,3 GB).
{{% /notice %}}

![Model đã tải](/images/5-Workshop/5.5-Deploy-EC2/models-downloaded.png)
