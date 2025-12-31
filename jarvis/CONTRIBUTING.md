# Contributing to JARVIS

First off, thank you for considering contributing to JARVIS! 🎉

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Descriptive title**
- **Steps to reproduce**
- **Expected behavior**
- **Actual behavior**
- **System information** (OS, JARVIS version, etc.)
- **Logs** (if applicable)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

- **Clear description** of the feature
- **Use cases** and benefits
- **Possible implementation** approach

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Make your changes**
4. **Add tests** for your changes
5. **Run the test suite** (`npm test`)
6. **Lint your code** (`npm run lint`)
7. **Commit your changes** (see commit message guidelines below)
8. **Push to your branch** (`git push origin feature/amazing-feature`)
9. **Open a Pull Request**

#### Commit Message Guidelines

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(plugins): add calendar sync capability
fix(speech): resolve audio latency issue
docs(api): update authentication guide
```

## Development Setup

### Prerequisites

- Node.js 18+
- Python 3.11+
- Docker & Docker Compose
- Git

### Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/jarvis.git
cd jarvis

# Install dependencies
npm install
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your API keys

# Start development environment
npm run dev
```

### Running Tests

```bash
# Run all tests
npm test

# Run specific service tests
npm test --filter=@jarvis/core

# Watch mode
npm run test:watch

# Coverage
npm run test:coverage
```

### Code Style

We use:
- **ESLint** for JavaScript/TypeScript
- **Prettier** for formatting
- **Black** for Python
- **Pre-commit hooks** to enforce style

```bash
# Format code
npm run format

# Lint
npm run lint

# Fix lint issues
npm run lint:fix
```

## Project Structure

```
jarvis/
├── apps/           # Applications (desktop, web)
├── packages/       # Shared packages
├── services/       # Microservices
├── plugins/        # Plugin system
├── infrastructure/ # Docker, K8s configs
└── docs/           # Documentation
```

## Plugin Development

See [Plugin Development Guide](./docs/plugins/development-guide.md) for creating plugins.

## Documentation

- Keep documentation up-to-date with code changes
- Add JSDoc/docstrings for public APIs
- Update README if adding new features

## Review Process

1. **Automated checks** must pass (CI/CD)
2. **Code review** by at least one maintainer
3. **Testing** on multiple environments
4. **Documentation** reviewed
5. **Approval** and merge

## Community

- **Discord**: [Join our community](https://discord.gg/jarvis)
- **GitHub Discussions**: Ask questions, share ideas
- **Twitter**: Follow [@jarvis_ai](https://twitter.com/jarvis_ai)

## Recognition

Contributors are recognized in:
- `CONTRIBUTORS.md`
- Release notes
- Project website

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to ask in:
- GitHub Discussions
- Discord #contributors channel
- Email: contribute@jarvis-ai.dev

Thank you for contributing to JARVIS! 🚀
