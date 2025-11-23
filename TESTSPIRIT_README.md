# TestSpirit Integration Guide

## Overview

TestSpirit is an automated testing and fixing system integrated into your development workflow. It detects errors, runs tests, and can automatically fix common issues.

---

## 🚀 Quick Start

### Local Execution

#### Windows
```bash
# Run tests
.\testspirit-run.bat

# Auto-fix issues
python testspirit-fix.py

# Or use the full pipeline
.\testspirit-run.bat && python testspirit-fix.py
```

#### Linux/macOS
```bash
# Make executable (first time only)
chmod +x testspirit-run.sh

# Run tests
./testspirit-run.sh

# Auto-fix issues
python testspirit-fix.py

# Or use the full pipeline
./testspirit-run.sh && python testspirit-fix.py
```

---

## ⌨️ VS Code Integration

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+T` | Run TestSpirit |
| `Ctrl+Shift+F` | Fix with TestSpirit |
| `Ctrl+Shift+Alt+T` | Run Full Pipeline |

### Command Palette

Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS) and type:
- `Tasks: Run Task` → `Run TestSpirit`
- `Tasks: Run Task` → `Fix with TestSpirit`
- `Tasks: Run Task` → `TestSpirit: Full Pipeline`
- `Tasks: Run Task` → `TestSpirit: View Log`

### Task Explorer

1. Open the **Task Explorer** (View → Task Explorer)
2. Expand **vscode** → **tasks.json**
3. Click any TestSpirit task to run

---

## 🤖 GitHub Copilot Integration

### Natural Language Commands

Simply type in Copilot Chat:

```
Run TestSpirit and fix all errors.
```

Copilot will automatically:
1. Execute `testspirit-run.bat` or `testspirit-run.sh`
2. Analyze the log output
3. Run `testspirit-fix.py` to apply fixes
4. Show you the results

### Other Copilot Commands

```
@workspace Run TestSpirit tests
@workspace Fix TestSpirit errors
@workspace Show TestSpirit log
@workspace What did TestSpirit find?
```

---

## 📋 What TestSpirit Does

### 1. Test Execution
- **Python Projects**: pytest, flake8, mypy
- **Node.js Projects**: npm test, eslint
- **Java Projects**: Maven/Gradle tests

### 2. Error Detection
- Test failures
- Linting issues
- Type errors
- Import errors
- Syntax errors

### 3. Auto-Fixing
- Remove trailing whitespace
- Fix import statements
- Add missing blank lines
- Split multiple imports
- Add missing dependencies to requirements.txt

### 4. Safe Mode
Only modifies files in these directories:
- `src/`
- `tests/`
- `app/`
- `lib/`
- `scripts/`

---

## 📊 Log Files

### Test Log
**Location**: `logs/testspirit.log`

Contains:
- Test execution output
- Linting results
- Type checking results
- Error stack traces

### Fix Log
**Location**: `logs/testspirit-fixed.log`

Contains:
- List of fixes applied
- Files modified
- Summary of changes

---

## 🔧 Configuration

### VS Code Settings

Edit `.vscode/settings.json`:

```json
{
    "testspirit.enabled": true,
    "testspirit.autoRun": false,
    "testspirit.autoFix": true,
    "testspirit.logLevel": "info"
}
```

### Environment Variables

```bash
# Windows
set TESTSPIRIT_ENABLED=true
set TESTSPIRIT_AUTO_FIX=true

# Linux/macOS
export TESTSPIRIT_ENABLED=true
export TESTSPIRIT_AUTO_FIX=true
```

---

## 🔄 CI/CD Integration

### GitHub Actions

TestSpirit runs automatically on:
- Every push to `main`, `develop`, or `feature/**` branches
- Every pull request
- Manual workflow dispatch

View results in:
- **Actions** tab → **TestSpirit CI**
- **Artifacts** section for logs
- PR comments with test summaries

### Adding to Other CI Systems

**GitLab CI** (`.gitlab-ci.yml`):
```yaml
test:
  script:
    - bash testspirit-run.sh
  artifacts:
    paths:
      - logs/testspirit.log
```

**Jenkins** (Jenkinsfile):
```groovy
stage('TestSpirit') {
    steps {
        sh './testspirit-run.sh'
        archiveArtifacts 'logs/testspirit.log'
    }
}
```

---

## 🐛 Troubleshooting

### Tests Not Running
```bash
# Verify Python installation
python --version

# Install dependencies
pip install -r requirements.txt

# Check pytest installation
pytest --version
```

### Permission Denied (Linux/macOS)
```bash
chmod +x testspirit-run.sh
```

### Auto-Fixer Not Working
```bash
# Run manually with verbose output
python testspirit-fix.py

# Check if log file exists
ls -la logs/testspirit.log
```

### VS Code Tasks Not Showing
1. Reload VS Code: `Ctrl+Shift+P` → `Reload Window`
2. Verify `.vscode/tasks.json` exists
3. Check for syntax errors in tasks.json

---

## 📝 Copilot Prompt Template

Use this template for consistent Copilot interactions:

```
@workspace Run TestSpirit and fix all errors. 

Follow these steps:
1. Execute testspirit-run.bat (Windows) or testspirit-run.sh (Unix)
2. Wait for completion
3. Check exit code
4. If errors found, run testspirit-fix.py
5. Show me a summary of:
   - Tests passed/failed
   - Fixes applied
   - Files modified
   - Any remaining issues
6. Open the log file if there are critical errors
```

---

## 🎯 Best Practices

1. **Run Before Commits**
   ```bash
   ./testspirit-run.sh && git commit -m "Your message"
   ```

2. **Review Auto-Fixes**
   - Always review `logs/testspirit-fixed.log`
   - Verify changes before committing
   - Use version control to track fixes

3. **Customize Safe Directories**
   - Edit `SAFE_DIRS` in `testspirit-fix.py`
   - Add project-specific directories

4. **Integration with Pre-Commit Hooks**
   ```bash
   # .git/hooks/pre-commit
   #!/bin/bash
   ./testspirit-run.sh || exit 1
   ```

---

## 📚 Additional Resources

- [pytest Documentation](https://docs.pytest.org/)
- [VS Code Tasks](https://code.visualstudio.com/docs/editor/tasks)
- [GitHub Actions](https://docs.github.com/en/actions)
- [GitHub Copilot](https://docs.github.com/en/copilot)

---

## 🆘 Support

If you encounter issues:
1. Check `logs/testspirit.log` for details
2. Verify all dependencies are installed
3. Run tests manually to isolate the problem
4. Ask Copilot: `@workspace Why is TestSpirit failing?`

---

**Version**: 1.0.0  
**Last Updated**: November 23, 2025
