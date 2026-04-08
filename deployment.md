# 🚀 Django Deployment Guide for Hostinger VPS (Portfolio Website)

## **Prerequisites**

1. Hostinger KVM VPS account
2. Domain name (optional but recommended)
3. Local Django project (`Abid-Portfolio`) ready
4. GitHub repository with your project

---

## **Step 1: Connect to VPS & Install Dependencies**

```bash
ssh root@YOUR_VPS_IP
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3.12 python3.12-venv python3-dev gcc nginx postgresql libpq-dev git
```

---

## **Step 2: Create Django User**

```bash
sudo useradd -m -s /bin/bash -G www-data django_user
sudo passwd django_user
sudo usermod -aG sudo django_user
sudo su - django_user
cd ~
```

Set directory permissions:

```bash
chmod 711 /home/django_user
```

---

## **Step 3: Setup PostgreSQL Database**

```bash
sudo -u postgres psql
```

Inside PostgreSQL:

```sql
CREATE DATABASE ap_model_db;
CREATE USER ap_user WITH PASSWORD 'your_secure_password';
ALTER ROLE ap_user SET client_encoding TO 'utf8';
ALTER ROLE ap_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE ap_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE ap_model_db TO ap_user;
\q
```

---

## **Step 4: Deploy Django Project**

Clone your GitHub repo:

```bash
cd /home/django_user
git clone https://github.com/abid4850/Abid-Portfolio.git
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r Abid-Portfolio/requirements.txt
pip install uwsgi psycopg2-binary
```

---

## **Step 5: Configure Django for Production**

```bash
cd Abid-Portfolio/abid_portfolio
nano settings_prod.py
```

Add:

```python
from .settings import *

DEBUG = False
ALLOWED_HOSTS = ['portfolio.abidnexus.com', 'localhost']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ap_model_db',
        'USER': 'ap_user',
        'PASSWORD': 'your_secure_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

STATIC_ROOT = '/home/django_user/Abid-Portfolio/abid_portfolio/staticfiles'
MEDIA_ROOT = '/home/django_user/Abid-Portfolio/abid_portfolio/media'
```

Run migrations and collect static files:

```bash
export DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

---

## **Step 6: Configure uWSGI**

Create `/home/django_user/uwsgi.ini`:

```ini
[uwsgi]
chdir = /home/django_user/Abid-Portfolio/abid_portfolio
module = abid_portfolio.wsgi:application
home = /home/django_user/.venv
env = DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod
master = true
processes = 2
threads = 2
socket = /home/django_user/uwsgi.sock
chmod-socket = 660
chown-socket = django_user:www-data
vacuum = true
die-on-term = true
pidfile = /home/django_user/abid_portfolio.pid
```

Test uWSGI:

```bash
uwsgi --ini /home/django_user/uwsgi.ini
```

---

## **Step 7: Configure Nginx**

Create `/etc/nginx/conf.d/Abid-Portfolio.conf`:

```nginx
server {
    listen 80;
    server_name portfolio.abidnexus.com;

    location / {
        include uwsgi_params;
        uwsgi_pass unix:/home/django_user/uwsgi.sock;
    }

    location /static/ {
        alias /home/django_user/Abid-Portfolio/abid_portfolio/staticfiles/;
    }

    location /media/ {
        alias /home/django_user/Abid-Portfolio/abid_portfolio/media/;
    }
}
```

Test Nginx and restart:

```bash
sudo nginx -t
sudo systemctl restart nginx
```

---

## **Step 8: Weekly Automatic Updates (Every 3 Days)**

### **1. Create Update Script**

```bash
nano ~/Abid-Portfolio/auto_update.sh
```

Paste:

```bash
#!/bin/bash
cd /home/django_user/Abid-Portfolio
source /home/django_user/.venv/bin/activate
git pull origin main
pip install -r requirements.txt
export DJANGO_SETTINGS_MODULE=abid_portfolio.settings_prod
python manage.py migrate
python manage.py collectstatic --noinput
uwsgi --reload /home/django_user/abid_portfolio.pid
```

Make it executable:

```bash
chmod +x ~/Abid-Portfolio/auto_update.sh
```

### **2. Set Cron Job**

Edit cron:

```bash
crontab -e
```

Add this line (every 3 days at 3 AM):

```
0 3 */3 * * /home/django_user/Abid-Portfolio/auto_update.sh >> /home/django_user/auto_update.log 2>&1
```

---

## **Step 9: Test**

```bash
curl -I http://localhost
curl -I http://portfolio.abidnexus.com
```

Make sure you see HTTP `200 OK`.

---

✅ **Your portfolio Django website is now deployed on Hostinger VPS and will auto-update every 3 days!**


