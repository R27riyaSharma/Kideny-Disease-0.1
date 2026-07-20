# Contributing to Kidney Disease Detection

Thank you for your interest in contributing! This guide will help you get started quickly.

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## How to Contribute

### 1. Reporting Bugs & Feature Requests

- Search [existing issues](../../issues) before creating a new one.
- Use the appropriate [Issue Template](.github/ISSUE_TEMPLATE/) for bug reports or feature suggestions.
- Provide steps to reproduce, expected behavior, and logs/screenshots where applicable.

### 2. Code Contributions

1. **Fork** the repository and create your branch from `main`:
   ```bash
   git checkout -b feature/your-awesome-feature
   ```

2. **Set up** the development environment:
   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux / macOS
   venv\Scripts\activate           # Windows

   pip install -r requirements-dev.txt
   ```

3. **Implement** your changes. Write unit tests for any new functionality.

4. **Verify** your changes pass all quality checks:
   ```bash
   # Format code
   black --line-length 100 .

   # Lint
   flake8 . --max-line-length=100 --extend-ignore=E203,W503

   # Type check
   mypy run_pipeline.py --ignore-missing-imports

   # Run tests
   python -m pytest tests/ -v
   ```

5. **Commit** using [Conventional Commits](https://www.conventionalcommits.org/):
   ```
   feat: add model checkpoint saving
   fix: correct AUC calculation edge case
   docs: update dataset attribution
   ```

6. **Push** and open a Pull Request against the `main` branch.

## Coding Standards

| Area | Standard |
|------|----------|
| Style | [PEP 8](https://peps.python.org/pep-0008/) (enforced by `black` + `flake8`) |
| Type Annotations | Required on all public functions and class methods |
| Docstrings | Google-style docstrings for all public APIs |
| Testing | All new features must include unit tests |
| Line Length | 100 characters maximum |

## Pull Request Guidelines

- Keep PRs focused — one feature or fix per PR.
- Fill out the [PR template](.github/PULL_REQUEST_TEMPLATE.md) completely.
- Ensure CI passes before requesting review.
- Respond to reviewer feedback promptly.
