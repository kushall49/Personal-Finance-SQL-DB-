# GitHub Copilot Instructions for TestSpirit

## When user says: "Run TestSpirit and fix all errors"

Execute the following workflow:

### Step 1: Determine Operating System
```
Check if Windows or Unix-based system
```

### Step 2: Run TestSpirit
**Windows:**
```powershell
cd "c:\Users\kusha\OneDrive\Desktop\Personal-Finance(SQL)"
.\testspirit-run.bat
```

**Unix/Linux/macOS:**
```bash
cd /path/to/Personal-Finance-SQL
./testspirit-run.sh
```

### Step 3: Capture Exit Code
```
Store the exit code from testspirit-run
```

### Step 4: Check for Errors
```
If exit code != 0:
    Proceed to Step 5
Else:
    Report success and exit
```

### Step 5: Run Auto-Fixer
```python
python testspirit-fix.py
```

### Step 6: Generate Summary Report
```
Read logs/testspirit.log
Read logs/testspirit-fixed.log
Generate summary with:
- Total tests run
- Tests passed/failed
- Errors detected
- Fixes applied
- Files modified
- Remaining issues
```

### Step 7: Present Results
```markdown
## TestSpirit Results

### Tests Executed
- ✅ Passed: {passed_count}
- ❌ Failed: {failed_count}
- 📊 Total: {total_count}

### Auto-Fixes Applied
{list_of_fixes}

### Files Modified
{list_of_files}

### Remaining Issues
{list_of_issues}

### Next Steps
{recommendations}
```

### Step 8: Offer Next Actions
```
Suggest:
- "View detailed log"
- "Commit fixed files"
- "Run tests again"
- "Fix remaining issues manually"
```

---

## Alternative Commands

### "Show TestSpirit log"
```bash
code logs/testspirit.log
```

### "View TestSpirit fixes"
```bash
code logs/testspirit-fixed.log
```

### "Run TestSpirit without auto-fix"
```bash
./testspirit-run.bat
# or
./testspirit-run.sh
```

### "Fix specific file with TestSpirit"
```python
python testspirit-fix.py --file {filepath}
```

---

## Error Handling

### If testspirit-run.sh not found:
```
Create the file from template or alert user
```

### If Python not available:
```
Check for python3, python, or .venv/Scripts/python.exe
```

### If pytest not installed:
```
pip install -r requirements.txt
```

### If logs directory missing:
```
mkdir -p logs
```

---

## Context Understanding

### Recognize these as TestSpirit requests:
- "Run tests and fix"
- "Test spirit"
- "Run all tests"
- "Fix test errors"
- "Auto-fix issues"
- "Run the test pipeline"
- "Check code quality"

### Don't confuse with:
- "Run the app" (starts Flask server)
- "Test the login" (manual UI testing)
- "Run a test" (single test file)

---

## Integration Points

### Before Git Commit:
```bash
./testspirit-run.sh && git add . && git commit -m "message"
```

### Before Pull Request:
```bash
./testspirit-run.sh && python testspirit-fix.py && git push
```

### After Code Generation:
```
1. Generate code
2. Run TestSpirit
3. Apply fixes
4. Verify tests pass
```

---

## Expected Behavior

### On Success:
```
[TestSpirit] All tests passed! ✓
[TestSpirit] Log saved to: logs/testspirit.log
Exit Code: 0
```

### On Failure:
```
[TestSpirit] Tests failed! ✗
[TestSpirit] Check log for details: logs/testspirit.log
Exit Code: 1
[TestSpirit Fixer] Applying fixes...
[TestSpirit Fixer] Fixed 5 issues
```

---

## Memory Context

Remember across conversation:
- Last TestSpirit run timestamp
- Number of fixes applied
- Files modified
- Outstanding issues
- User preferences (auto-fix on/off)

---

## Proactive Suggestions

After code changes, suggest:
```
💡 Would you like me to run TestSpirit to verify your changes?
```

Before commits:
```
💡 Run TestSpirit before committing? (Y/n)
```

If errors detected repeatedly:
```
💡 This file keeps failing. Would you like me to investigate the root cause?
```
