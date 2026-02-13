# Changelog

All notable changes to the Email Sender project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-15

### Added
- Initial release of Django Email Sender with Celery async task processing
- CSV file upload functionality for bulk email recipients
- Email sending via SMTP (Gmail/custom)
- Asynchronous email processing using Celery and Redis
- Real-time task status tracking with AJAX polling
- Responsive Bootstrap 5 UI
- Task ID, Status, and Result tracking display
- Email deduplication in CSV uploads
- Environment-based configuration with .env support
- Comprehensive documentation and setup guides
- GitHub repository structure with .gitignore and requirements.txt

### Features
- Upload CSV with email list (Name, Email columns)
- Compose and send bulk emails asynchronously
- View real-time task progress (PENDING → SUCCESS/FAILURE)
- View detailed result messages with email count
- Mobile-responsive interface
- Celery task ID tracking
- Redis-based result backend for task status persistence
- Character counter for email messages (1000 char limit)
- Sample CSV format guide in upload interface

### Technical Stack
- Django 4.2
- Celery 5.3
- Redis 5+
- Bootstrap 5
- jQuery 3.7.1
- SQLite (upgradeable to PostgreSQL)

### Documentation
- README.md with complete setup and usage guide
- .env.example template with configuration options
- CONTRIBUTING.md with contribution guidelines
- LICENSE (MIT)
- Installation instructions for development
- API endpoint documentation
- Troubleshooting section
- Docker support (optional)

---

## Future Versions

### Planned for 1.1.0
- User authentication and multi-user support
- Email sending history/logs
- Email templates with variables ({{name}}, {{email}})
- Rate limiting and quota management
- Email scheduling (send at specific time)
- Retry mechanism for failed emails
- Email preview before sending
- REST API for programmatic access

### Planned for 1.2.0
- User dashboard with statistics
- Email delivery analytics
- Bounce/unsubscribe handling
- A/B testing support
- Mail merge capabilities
- Attachment support
- Email list management (groups/segments)
- Webhook notifications

### Planned for 2.0.0
- Docker containerization
- Kubernetes deployment support
- PostgreSQL migration guide
- Elasticsearch integration for logs
- Message queue optimization
- Horizontal scaling documentation
- Admin dashboard
- Advanced reporting and analytics

---

## Notes for Developers

- When adding new features, update this CHANGELOG
- Use format: Added/Changed/Fixed/Removed/Deprecated sections per version
- Keep entries brief and user-focused
- Link to related issues/PRs when applicable
- Update version numbers following semantic versioning

