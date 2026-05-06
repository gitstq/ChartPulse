# Contributing to ChartPulse 🎨

Thank you for your interest in contributing to ChartPulse! This document provides guidelines for contributing.

## 🛠️ Development Setup

1. Fork the repository
2. Clone your fork: `git clone https://github.com/gitstq/ChartPulse.git`
3. Create a virtual environment: `python -m venv venv && source venv/bin/activate`
4. Install in development mode: `pip install -e .`

## 🧪 Running Tests

```bash
python -m pytest tests/
```

## 📝 Code Style

- Follow PEP 8
- Add docstrings to all public functions
- Keep functions focused and small
- Zero external dependencies - use only Python standard library

## 🐛 Reporting Bugs

1. Open an issue with a clear title
2. Include steps to reproduce
3. Attach sample data if applicable
4. Specify your OS, Python version, and terminal

## 🚀 Submitting Changes

1. Create a feature branch: `git checkout -b feat/your-feature`
2. Make your changes
3. Add tests for new features
4. Run tests: `python -m pytest tests/`
5. Commit with conventional commits: `git commit -m "feat: add new chart type"`
6. Push and open a Pull Request

## 📋 Commit Convention

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation updates
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Maintenance tasks

## 💡 Feature Ideas

- New chart types (radar, gauge, treemap)
- TUI interactive mode
- Real-time data streaming
- Additional export formats (PNG, PDF)
- Plugin system for custom renderers
