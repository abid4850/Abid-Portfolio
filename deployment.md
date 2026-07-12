# 🚀 Django Portfolio Deployment Guide (Hostinger VPS)

## Overview

This guide deploys the **Abid Portfolio** Django application on a Hostinger KVM VPS using:

* Python 3.12
* PostgreSQL
* uWSGI
* Nginx
* Systemd
* Let's Encrypt SSL
* Environment Variables
* Automated Deployment Script

---

# 1. Server Preparation

## Connect to VPS

```bash
ssh root@YOUR_VPS_IP
```

Update system packages:

```bash
apt update && apt upgrade -y
```

Install required dependencies:

```bash
apt install -y \
python3.12 \
python3.12-venv \
python3-dev \
build-essential \
libpq-dev \
postgresql \
postgresql-contrib \
nginx \
git \
ufw
```

## Configure Firewall

```bash
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw enable
```

Verify:

```bash
ufw status
```

---

# 2. Create Application User

Create a dedicated deployment user:

```bash
useradd -m -s /bin/bash -G www-data django_user
```

Set password:

```bash
passwd django_user
```

Grant sudo privileges:

```bash
usermod -aG sudo django_user
```

Switch user:

```bash
su - django_user
```

Secure home directory:

```bash
chmod 750 /home/django_user
```

---

# 3. Configure PostgreSQL

Login as PostgreSQL administrator:

```bash
sudo -u postgres psql
```

Create database and user:

```sql
CREATE DATABASE ap_model_db;

CREATE USER ap_user WITH PASSWORD 'Portfolio@4850';

ALTER ROLE ap_user SET client_encoding TO 'utf8';
ALTER ROLE ap_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE ap_user SET timezone TO 'UTC';

GRANT ALL PRIVILEGES ON DATABASE ap_model_db TO ap_user;

\q
```

---

# 4. Deploy Application

## Clone Repository

```bash
cd /home/django_user

git clone https://github.com/abid4850/Abid-Portfolio.git

cd Abid-Portfolio
```

## Create Virtual Environment

```bash
python3.12 -m venv .venv

source .venv/bin/activate
```

Upgrade pip tools:

```bash
pip install --upgrade pip setuptools wheel
```

Install dependencies:

```bash
pip install -r requirements.txt
pip install uwsgi psycopg2-binary python-dotenv
```

---

# 5. Environment Configuration

Create environment file:

```bash
nano /home/django_user/Abid-Portfolio/.env
```env
SECRET_KEY=replace_with_secure_secret_key

DEBUG=False

DB_NAME=ap_model_db
DB_USER=ap_user
DB_PASSWORD=replace_with_strong_password
DB_HOST=localhost
DB_PORT=5432

ALLOWED_HOSTS=portfolio.abidnexus.com,www.portfolio.abidnexus.com

CSRF_TRUSTED_ORIGINS=https://portfolio.abidnexus.com,https://www.portfolio.abidnexus.com
```

Protect environment file:

```bash
chmod 600 .env
```

---

# 6. Production Django Settings

Create:

```bash
nano abid_portfolio/settings_prod.py
```

```python
from .settings import *

import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

DEBUG = False

SECRET_KEY = os.getenv("SECRET_KEY")

ALLOWED_HOSTS = os.getenv(
    "ALLOWED_HOSTS",
    ""
).split(",")

CSRF_TRUSTED_ORIGINS = os.getenv(
    "CSRF_TRUSTED_ORIGINS",
    ""
).split(",")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("DB_NAME"),
        "USER": os.getenv("DB_USER"),
        "PASSWORD": os.getenv("DB_PASSWORD"),
        "HOST": os.getenv("DB_HOST"),
        "PORT": os.getenv("DB_PORT"),
    }
}

STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_ROOT = BASE_DIR / "media"

SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True

X_FRAME_OPTIONS = "DENY"
```

---

# 7. Run Initial Django Setup

```bash
source .venv/bin/activate

export DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod
```

Run migrations:

```bash
python manage.py migrate
```

Collect static files:

```bash
python manage.py collectstatic --noinput
```

Create administrator account:

```bash
python manage.py createsuperuser
```

Validate deployment:

```bash
python manage.py check --deploy
```

---

# 8. Configure uWSGI

Create:

```bash
nano /home/portfolio_user/uwsgi.ini
```

```ini
[uwsgi]

chdir = /home/portfolio_user/Abid-Portfolio

module = abid_portfolio.wsgi:application

home = /home/portfolio_user/Abid-Portfolio/.venv

env = DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod

master = true

processes = 4
threads = 2

socket = /run/uwsgi/portfolio.sock

chmod-socket = 660
chown-socket = portfolio_user:www-data

vacuum = true
die-on-term = true

harakiri = 60

pidfile = /run/uwsgi/portfolio.pid
```

Create runtime directory:

```bash
sudo mkdir -p /run/uwsgi
sudo chown portfolio_user:www-data /run/uwsgi
```

Test:

```bash
uwsgi --ini /home/portfolio_user/uwsgi.ini
```

Stop with:

```bash
CTRL+C
```

---

# 9. Create Systemd Service

Create:

```bash
sudo nano /etc/systemd/system/uwsgi.service
```

```ini
[Unit]
Description=uWSGI Django Portfolio
After=network.target postgresql.service

[Service]
User=portfolio_user
Group=www-data

WorkingDirectory=/home/portfolio_user/Abid-Portfolio

ExecStart=/home/portfolio_user/Abid-Portfolio/.venv/bin/uwsgi \
    --ini /home/portfolio_user/uwsgi.ini

Restart=always
RestartSec=5

KillSignal=SIGQUIT

RuntimeDirectory=uwsgi
RuntimeDirectoryMode=775

[Install]
WantedBy=multi-user.target
```

Enable service:

```bash
sudo systemctl daemon-reload

sudo systemctl enable uwsgi

sudo systemctl start uwsgi

sudo systemctl status uwsgi
```

---

# 10. Configure Nginx

Create:

```bash
sudo nano /etc/nginx/sites-available/portfolio
```

```nginx
server {

    listen 80;

    server_name portfolio.abidnexus.com www.portfolio.abidnexus.com;

    client_max_body_size 20M;

    location / {
        include uwsgi_params;
        uwsgi_pass unix:/run/uwsgi/portfolio.sock;
    }

    location /static/ {
        alias /home/portfolio_user/Abid-Portfolio/staticfiles/;
        expires 30d;
        access_log off;
    }

    location /media/ {
        alias /home/portfolio_user/Abid-Portfolio/media/;
        expires 30d;
        access_log off;
    }
}
```

Enable site:

```bash
sudo ln -s /etc/nginx/sites-available/portfolio \
/etc/nginx/sites-enabled/
```

Remove default site:

```bash
sudo rm -f /etc/nginx/sites-enabled/default
```

Validate:

```bash
sudo nginx -t
```

Restart:

```bash
sudo systemctl restart nginx
```

---

# 11. Enable SSL

Install Certbot:

```bash
sudo apt install certbot python3-certbot-nginx -y
```

Generate certificates:

```bash
sudo certbot --nginx \
-d portfolio.abidnexus.com \
-d www.portfolio.abidnexus.com
```

Test renewal:

```bash
sudo certbot renew --dry-run
```

---

# 12. Automated Deployment Script

Create:

```bash
nano /home/django_user/Abid-Portfolio/deploy.sh
```

```bash
#!/bin/bash

set -e

cd /home/portfolio_user/Abid-Portfolio

source .venv/bin/activate

git pull origin main

pip install -r requirements.txt

export DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod

python manage.py migrate

python manage.py collectstatic --noinput

sudo systemctl restart uwsgi

echo "Deployment completed successfully."
```

Make executable:

```bash
chmod +x deploy.sh
```

Deploy manually:

```bash
./deploy.sh
```

---

# 13. Database Backups

Create backup directory:

```bash
mkdir -p ~/backups
```

Create backup:

```bash
pg_dump -U ap_user ap_model_db > ~/backups/db_backup_$(date +%F).sql
```

---

# 14. Monitoring & Logs

uWSGI status:

```bash
sudo systemctl status uwsgi
```

Nginx status:

```bash
sudo systemctl status nginx
```

Application logs:

```bash
journalctl -u uwsgi -f
```

Nginx error logs:

```bash
tail -f /var/log/nginx/error.log
```

---

# 15. Deployment Verification

Test locally:

```bash
curl -I http://localhost
```

Test publicly:

```bash
curl -I https://portfolio.abidnexus.com
```

Expected:

```text
HTTP/1.1 200 OK
```

---

# ✅ Production Stack Summary

The application is deployed with:

* Django 5.x
* Python 3.12
* PostgreSQL
* uWSGI
* Nginx Reverse Proxy
* Systemd Process Management
* SSL/TLS via Let's Encrypt
* Environment-Based Configuration
* Static & Media File Serving
* Automated Deployment Script
* Firewall Protection (UFW)
* Security Hardening

Your portfolio application is now production-ready on a Hostinger VPS.
