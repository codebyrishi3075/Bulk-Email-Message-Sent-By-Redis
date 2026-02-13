# Email Sender - Bulk Email Campaign System

A Django-based web application for sending bulk emails efficiently using CSV file uploads and asynchronous task processing with Celery and Redis.

## 🌟 Features

- **CSV Upload**: Upload email lists in CSV format with Name and Email columns
- **Bulk Email Sending**: Send personalized emails to thousands of recipients instantly
- **Asynchronous Processing**: Leverages Celery and Redis for background task processing
- **Real-time Task Tracking**: Monitor email sending progress with live task status updates
- **Task Management**: Track task IDs and monitor delivery status (PENDING → SUCCESS/FAILURE)
- **Error Handling**: Graceful error handling with detailed failure messages
- **Responsive UI**: Clean, mobile-friendly interface built with Bootstrap 5
- **Progress Monitoring**: Real-time display of Task ID, Status, and Result messages

## 🛠 Tech Stack

- **Backend**: Django 4.2
- **Task Queue**: Celery 5.3
- **Message Broker**: Redis 4.5
- **Frontend**: HTML5, CSS3, Bootstrap 5, jQuery
- **Database**: SQLite (can be upgraded to PostgreSQL)

## 📋 System Requirements

- Python 3.8+
- Redis Server
- Django 4.2+
- Celery 5.3+

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/email_send_by_redis.git
cd email_send_by_redis
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/0
```

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Start Redis Server

```bash
# Windows (using WSL or installed Redis)
redis-server

# macOS (using Homebrew)
brew services start redis

# Linux
sudo systemctl start redis-server
```

### 7. Start Celery Worker

```bash
celery -A email_send_by_redis worker -l info
```

### 8. Run Django Development Server

```bash
python manage.py runserver
```

## 📖 Usage

### 1. Access the Application

Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

### 2. Upload CSV File

- Go to the **Upload CSV** page
- Upload a CSV file with the following format:
  ```
  Name,Email
  John Doe,john@example.com
  Jane Smith,jane@example.com
  ```
- CSV headers must be exactly: `Name` and `Email`
- Duplicate emails are automatically removed

### 3. Send Bulk Message

- Navigate to **Send Message**
- Enter your message (up to 1000 characters)
- Click **Send Message**
- Track progress in real-time:
  - **Task ID**: Unique identifier for the task
  - **Status**: PENDING → SUCCESS (or FAILURE)
  - **Result**: Success message showing number of emails sent

### 4. Monitor Task Status

The system displays:
- `Task ID: abc123xyz...`
- `Status: PENDING / SUCCESS / FAILURE`
- `Result: Email Sent Successfully to X Users.`

## 📁 Project Structure

```
email_send_by_redis/
├── email_send_by_redis/        # Main project folder
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # URL routing
│   ├── celery.py               # Celery configuration
│   ├── wsgi.py
│   └── asgi.py
├── sent_mail/                  # App for email functionality
│   ├── models.py               # Data models (UploadCSV)
│   ├── views.py                # View functions
│   ├── tasks.py                # Celery tasks
│   ├── urls.py                 # App URLs
│   ├── admin.py
│   ├── apps.py
│   └── migrations/
├── templates/
│   ├── base.html               # Base template
│   ├── home.html               # Homepage
│   ├── include/
│   │   └── navbar.html         # Navigation bar
│   └── csv/
│       ├── upload_csv.html     # CSV upload page
│       └── sent_message.html   # Send message page
├── static/
│   └── email_ajax.js           # AJAX functionality
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔑 Key Features Explained

### CSV Upload (`upload_csv`)
- Accepts CSV files with Name and Email columns
- Validates email format
- Removes duplicate entries
- Stores data in UploadCSV model

### Send Message (`sent_message`)
- Displays message form
- Triggers Celery task for bulk email sending
- Returns task ID immediately
- Supports both GET (form display) and POST (send message) requests

### Task Status Tracking (`task_status`)
- Polls Celery for real-time task status
- Returns current status (PENDING/SUCCESS/FAILURE)
- Includes detailed result messages
- Provides error information if task fails

### Celery Task (`sent_bulk_email`)
- Processes emails asynchronously
- Tracks progress percentage
- Handles individual email failures gracefully
- Returns detailed success/failure message

## 🌐 API Endpoints

```
GET/POST  /                      - Home page
GET/POST  /csv/upload/           - Upload CSV file
GET/POST  /csv/send_message/     - Send bulk message
GET       /csv/task_status/<id>/ - Check task status
GET       /admin/                - Django admin panel
```

## ⚙️ Configuration

### Email Setup (Gmail Example)

1. Enable 2-Step Verification in Gmail
2. Generate an App Password
3. Add to `.env`:
   ```
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-16-character-app-password
   ```

### Celery Configuration

Located in `email_send_by_redis/celery.py`:
- Message broker: Redis
- Result backend: Redis
- Task serializer: JSON
- Timezone: UTC

## 🐛 Troubleshooting

### Celery Worker Not Processing Tasks
- Ensure Redis server is running
- Check Celery worker is active
- Verify broker URL in settings

### Emails Not Sending
- Check email credentials in `.env`
- Verify SMTP settings
- Check Django logs for errors
- Ensure "Less Secure Apps" is enabled (if using Gmail)

### CSV Upload Errors
- Verify CSV headers are exactly: `Name,Email`
- Check for valid email format
- Ensure file is not corrupted

## 📝 Email Template

The system sends plain text emails with:
- **Subject**: "Welcome Message"
- **From**: Your configured email address
- **To**: Recipient email from CSV
- **Body**: Message entered in the form

## 🔒 Security Features

- CSRF protection on all forms
- Email validation
- SQL injection prevention (using Django ORM)
- Environment variable protection for sensitive data
- Error messages don't expose system details

## 🚦 Workflow

1. User uploads CSV with email addresses
2. Flask validates and stores emails
3. User enters message and clicks "Send Message"
4. Django creates Celery task and returns task ID
5. AJAX polls `/csv/task_status/{task_id}/` every 2 seconds
6. Celery worker processes emails asynchronously
7. User sees real-time status updates
8. Upon completion, displays success message with count

## 📊 Performance

- Handles bulk sending without blocking the UI
- Celery processes emails in background
- Redis caches task results
- Scalable architecture for enterprise use

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit changes (`git commit -m 'Add YourFeature'`)
4. Push to branch (`git push origin feature/YourFeature`)
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Rishikesh**

## 📧 Support

For issues and questions, please open an issue on GitHub.

## 🌟 Acknowledgments

- Django Community
- Celery Documentation
- Bootstrap 5 Framework
- jQuery

## 📚 Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Celery Documentation](https://docs.celeryproject.io/)
- [Redis Documentation](https://redis.io/documentation)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)

---

**Last Updated**: February 13, 2026
