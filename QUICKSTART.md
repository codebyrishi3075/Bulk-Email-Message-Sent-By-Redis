# Quick Start Guide

Get Email Sender running in 5 minutes!

## Prerequisites

- Python 3.8+
- Redis Server running
- Git

## Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/email_send_by_redis.git
cd email_send_by_redis
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings (Gmail or custom SMTP)
# At minimum, update:
# - EMAIL_HOST_USER
# - EMAIL_HOST_PASSWORD
# - EMAIL_HOST (smtp.gmail.com for Gmail)
```

### 5. Run Migrations
```bash
python manage.py migrate
```

### 6. Start Services (3 Terminal Windows)

**Terminal 1: Redis Server**
```bash
# Windows
redis-server

# Mac/Linux
redis-server
```

**Terminal 2: Celery Worker**
```bash
celery -A email_send_by_redis worker -l info
```

**Terminal 3: Django Development Server**
```bash
python manage.py runserver
```

### 7. Access Application
Open browser: **http://localhost:8000**

## Usage Workflow

### Step 1: Prepare CSV File
Create a CSV with header row:
```
Name,Email
John Doe,john@example.com
Jane Smith,jane@example.com
```

### Step 2: Upload CSV
1. Click "Upload CSV" in navigation
2. Select your CSV file
3. Click "Upload"
4. Wait for success message

### Step 3: Send Message
1. Click "Send Message" in navigation
2. Type your email message (limit: 1000 characters)
3. Click "Send Message"
4. Watch Task ID and Status update in real-time

### Step 4: Monitor Progress
- **Task ID**: Unique identifier for this send job
- **Status**: Changes from PENDING → SUCCESS
- **Result**: Shows "Email Sent Successfully to X Users"

## Verify Installation

Test if everything works:

1. **Django**: `http://localhost:8000` loads homepage
2. **Redis**: Celery worker shows connected status
3. **Emails**: Check Django logs for `From: your-email@gmail.com`

## Common Issues

### Celery Worker Not Starting
```
Error: Cannot connect to redis://localhost:6379
```
→ Start Redis server first: `redis-server`

### Port Already in Use
```
Error: That port is already in use
```
→ Run on different port: `python manage.py runserver 8001`

### Gmail Authentication Failed
```
Error: 535 5.7.8 Username and password not accepted
```
→ Enable "Less secure app access" or use App-specific password

### CSV Upload Error
```
Error: CSV must have 'Name' and 'Email' columns
```
→ Verify CSV header row has exactly: `Name,Email`

## Next Steps

- [ ] Read full [README.md](README.md) for advanced setup
- [ ] Check [API Documentation](README.md#api-endpoints) in README
- [ ] Explore [Troubleshooting](README.md#troubleshooting) section
- [ ] Configure PostgreSQL for production
- [ ] Set up email logging/history
- [ ] Deploy to production (see [Deployment Guide](DEPLOYMENT.md))

## Support

- 📖 Full documentation: See [README.md](README.md)
- 🐛 Report issues: GitHub Issues
- 💬 Ask questions: GitHub Discussions
- 🤝 Contribute: See [CONTRIBUTING.md](CONTRIBUTING.md)

---

**Enjoy sending bulk emails!** 🚀
