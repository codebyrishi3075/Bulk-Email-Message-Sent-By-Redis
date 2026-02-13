# Contributing to Email Sender

Thank you for your interest in contributing to the Email Sender project! We welcome contributions from the community.

## 🐛 Reporting Bugs

If you find a bug, please:

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with:
   - Clear title describing the bug
   - Step-by-step reproduction instructions
   - Expected vs actual behavior
   - Your environment (OS, Python version, Django version)
   - Error messages or logs

## ✨ Suggesting Features

For feature requests:

1. **Check existing issues** to see if it's already suggested
2. **Create a new issue** with:
   - Clear title describing the feature
   - Detailed description of the feature
   - Use cases and benefits
   - Any potential implementation ideas

## 🔧 Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/your-username/email_send_by_redis.git
   cd email_send_by_redis
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Copy environment file**
   ```bash
   cp .env.example .env
   # Update .env with your settings
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

## 📝 Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep lines under 100 characters when possible
- Use docstrings for functions and classes

## 🔄 Pull Request Process

1. **Create a branch** for your feature/fix
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Keep commits atomic and meaningful
   - Write clear commit messages
   - Add comments where necessary

3. **Test your changes**
   ```bash
   python manage.py test
   ```

4. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request**
   - Provide a clear description of changes
   - Reference any related issues
   - Ensure CI/CD checks pass

## 📋 PR Checklist

Before submitting a PR:

- [ ] Code follows project style guidelines
- [ ] Comments are added for complex logic
- [ ] No new warnings are generated
- [ ] Existing tests still pass
- [ ] New tests added for new functionality
- [ ] Documentation is updated if needed
- [ ] Commit messages are clear and descriptive

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

Ensure:
- All tests pass
- New code has test coverage
- No regressions in existing functionality

## 📚 Documentation

If you add new features:

1. Update README.md with feature description
2. Add API documentation for new endpoints
3. Include usage examples
4. Update CHANGELOG if applicable

## 🎯 Areas for Contribution

We're looking for help with:

- [ ] Bug fixes
- [ ] Feature additions
- [ ] Documentation improvements
- [ ] Performance optimizations
- [ ] Test coverage improvements
- [ ] UI/UX enhancements
- [ ] Security improvements

## 📞 Questions?

- Open an issue for questions
- Check existing issues for similar topics
- Review documentation before asking

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Thank You

Your contributions make Email Sender better! Thank you for helping improve this project.
