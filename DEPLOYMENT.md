# Deployment Guide

Production deployment guide for Email Sender application.

## Pre-Deployment Checklist

- [ ] DEBUG = False in settings.py
- [ ] ALLOWED_HOSTS configured with your domain
- [ ] SECRET_KEY set securely
- [ ] CSRF_TRUSTED_ORIGINS configured
- [ ] Email credentials set in environment
- [ ] Redis server running on production machine
- [ ] PostgreSQL database ready (optional, SQLite if small scale)
- [ ] Static files collected
- [ ] Email sending tested in staging

## Database Setup

### Option 1: SQLite (Small Scale - Unsuitable for Production)
```bash
python manage.py migrate
# SQLite is fine for development, but not recommended for production
```

### Option 2: PostgreSQL (Recommended for Production)

#### Install PostgreSQL
```bash
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# Mac
brew install postgresql@15

# Windows
# Download installer from https://www.postgresql.org/download/windows/
```

#### Create Database
```bash
sudo -u postgres psql
CREATE DATABASE email_sender_db;
CREATE USER email_user WITH PASSWORD 'your_secure_password';
ALTER ROLE email_user SET client_encoding TO 'utf8';
ALTER ROLE email_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE email_user SET default_transaction_deferrable TO on;
ALTER ROLE email_user SET default_transaction_read_uncommitted TO off;
GRANT ALL PRIVILEGES ON DATABASE email_sender_db TO email_user;
\q
```

#### Install Python PostgreSQL Driver
```bash
pip install psycopg2-binary
```

#### Update settings.py
```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'email_sender_db',
        'USER': 'email_user',
        'PASSWORD': 'your_secure_password',
        'HOST': 'localhost',  # or your server IP
        'PORT': '5432',
    }
}
```

#### Run Migrations
```bash
python manage.py migrate
```

## Redis Configuration

### Production Redis Setup
```bash
# Install Redis
sudo apt-get install redis-server

# Configure for production (/etc/redis/redis.conf)
maxmemory 512mb
maxmemory-policy allkeys-lru
appendonly yes
appendfsync everysec

# Start Redis
sudo systemctl start redis-server
sudo systemctl enable redis-server
```

### Update settings.py
```python
# settings.py
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/1'
```

## Email Configuration

### Gmail SMTP Setup
```bash
# .env file
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

**Steps for Gmail App Password:**
1. Enable 2-factor authentication on Google Account
2. Go to https://myaccount.google.com/apppasswords
3. Select "Mail" and "Windows Computer"
4. Google will generate a 16-character password
5. Use this password in EMAIL_HOST_PASSWORD

### Custom SMTP Setup
```bash
# .env file
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.your-domain.com
EMAIL_PORT=587  # or 465 for SSL
EMAIL_USE_TLS=True  # or False if using SSL
EMAIL_HOST_USER=your-email@your-domain.com
EMAIL_HOST_PASSWORD=your-password
DEFAULT_FROM_EMAIL=noreply@your-domain.com
```

## Application Server Setup

### Using Gunicorn + Nginx

#### Install Gunicorn
```bash
pip install gunicorn
```

#### Create Gunicorn Configuration
```bash
# gunicorn.conf.py
bind = "0.0.0.0:8000"
workers = 4  # (2 × CPU_cores) + 1
worker_class = "sync"
max_requests = 1000
timeout = 30
```

#### Run Gunicorn
```bash
gunicorn email_send_by_redis.wsgi:application -c gunicorn.conf.py
```

#### Nginx Configuration
```nginx
# /etc/nginx/sites-available/email-sender
upstream gunicorn {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    client_max_body_size 10M;  # For CSV uploads

    location / {
        proxy_pass http://gunicorn;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /path/to/email_send_by_redis/staticfiles/;
        expires 30d;
    }
}
```

#### Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/email-sender /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## SSL Certificate (Let's Encrypt)

### Install Certbot
```bash
sudo apt-get install certbot python3-certbot-nginx
```

### Generate Certificate
```bash
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com
```

### Update .env
```bash
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

## Static Files Collection

```bash
python manage.py collectstatic --noinput
```

## System Service Setup

### Create Gunicorn Service
```bash
# /etc/systemd/system/gunicorn.service
[Unit]
Description=Gunicorn Django Application
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/email_send_by_redis
ExecStart=/var/www/email_send_by_redis/venv/bin/gunicorn \
    --workers 4 \
    --bind 127.0.0.1:8000 \
    email_send_by_redis.wsgi:application

[Install]
WantedBy=multi-user.target
```

### Create Celery Worker Service
```bash
# /etc/systemd/system/celery.service
[Unit]
Description=Celery Worker
After=network.target redis-server.service

[Service]
User=www-data
WorkingDirectory=/var/www/email_send_by_redis
ExecStart=/var/www/email_send_by_redis/venv/bin/celery \
    -A email_send_by_redis worker \
    -l info

[Install]
WantedBy=multi-user.target
```

### Start Services
```bash
sudo systemctl daemon-reload
sudo systemctl enable gunicorn celery
sudo systemctl start gunicorn celery
```

## Docker Deployment (Optional)

### Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y postgresql-client

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "email_send_by_redis.wsgi:application", \
     "--bind", "0.0.0.0:8000", "--workers", "4"]
```

### Create docker-compose.yml
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: email_sender_db
      POSTGRES_USER: email_user
      POSTGRES_PASSWORD: your-db-password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  web:
    build: .
    command: gunicorn email_send_by_redis.wsgi:application --bind 0.0.0.0:8000
    ports:
      - "8000:8000"
    environment:
      DEBUG: "False"
      DATABASE_URL: postgresql://email_user:your-db-password@db:5432/email_sender_db
      CELERY_BROKER_URL: redis://redis:6379/0
      CELERY_RESULT_BACKEND: redis://redis:6379/1
    depends_on:
      - db
      - redis

  celery:
    build: .
    command: celery -A email_send_by_redis worker -l info
    environment:
      CELERY_BROKER_URL: redis://redis:6379/0
      CELERY_RESULT_BACKEND: redis://redis:6379/1
    depends_on:
      - redis
      - db

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - web
```

### Build and Run
```bash
docker-compose up -d
```

## Monitoring and Maintenance

### Monitor Celery Tasks
```bash
# Flower - Celery monitoring tool
pip install flower
celery -A email_send_by_redis events --broker=redis://localhost:6379
flower --broker=redis://localhost:6379 --logfile=/var/log/flower.log
```

### Database Backups
```bash
# PostgreSQL backup
pg_dump email_sender_db > backup_$(date +%Y%m%d_%H%M%S).sql

# Schedule daily backups with cron
0 2 * * * /usr/bin/pg_dump email_sender_db > /backups/db_$(date +\%Y\%m\%d).sql
```

### Log Monitoring
```bash
# Monitor Gunicorn
tail -f /var/log/gunicorn.log

# Monitor Celery
tail -f /var/log/celery.log

# Monitor Nginx
tail -f /var/log/nginx/access.log
```

## Performance Optimization

### Celery Settings
```python
# settings.py
CELERY_TASK_TIME_LIMIT = 30 * 60  # 30 minutes
CELERY_TASK_SOFT_TIME_LIMIT = 25 * 60  # 25 minutes
CELERY_WORKER_PREFETCH_MULTIPLIER = 4
CELERY_WORKER_MAX_TASKS_PER_CHILD = 1000
```

### Redis Optimization
```bash
# /etc/redis/redis.conf
maxmemory 2gb
maxmemory-policy allkeys-lru
save 900 1
save 300 10
save 60 10000
```

### Django Caching
```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/2',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}
```

## Troubleshooting

### Celery tasks not processing
```bash
# Check Redis connection
redis-cli ping

# Check Celery worker status
celery -A email_send_by_redis inspect active

# Restart Celery worker
sudo systemctl restart celery
```

### Database connection errors
```bash
# Test PostgreSQL connection
psql -h localhost -U email_user -d email_sender_db

# Check connection settings in .env
```

### Static files not loading
```bash
# Recollect static files
python manage.py collectstatic --clear --noinput

# Check file permissions
sudo chown -R www-data:www-data /path/to/staticfiles/
```

## Production Checklist

- [ ] Debug mode disabled (DEBUG=False)
- [ ] SECRET_KEY securely generated and stored
- [ ] ALLOWED_HOSTS configured
- [ ] CORS settings configured if needed
- [ ] SSL certificate installed
- [ ] Database backups scheduled
- [ ] Email credentials tested
- [ ] Celery workers running
- [ ] Redis cache operational
- [ ] Static files collected
- [ ] Gunicorn/application server running behind Nginx
- [ ] Monitoring tools (Flower) setup
- [ ] Log aggregation configured
- [ ] Health checks implemented
- [ ] Rate limiting configured (optional)
- [ ] DDoS protection enabled (CloudFlare, etc.)

---

For more information, see [README.md](README.md) and [QUICKSTART.md](QUICKSTART.md).
