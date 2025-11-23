#!/usr/bin/env python3
"""
TestSpirit Auto-Fixer
Automatically fixes common test errors and code quality issues
"""

import os
import re
import sys
import json
from pathlib import Path
from typing import List, Dict, Tuple

# Configuration
PROJECT_ROOT = Path(__file__).parent
LOG_FILE = PROJECT_ROOT / "logs" / "testspirit.log"
FIXED_LOG = PROJECT_ROOT / "logs" / "testspirit-fixed.log"
SAFE_DIRS = ["src", "tests", "app", "lib", "scripts"]

class TestSpiritFixer:
    def __init__(self):
        self.fixes_applied = []
        self.errors_found = []
        
    def read_log(self) -> str:
        """Read the TestSpirit log file"""
        if not LOG_FILE.exists():
            print(f"[ERROR] Log file not found: {LOG_FILE}")
            sys.exit(1)
        return LOG_FILE.read_text(encoding='utf-8', errors='ignore')
    
    def parse_errors(self, log_content: str) -> List[Dict]:
        """Parse errors from log content"""
        errors = []
        
        # Python pytest errors
        pytest_pattern = r"(.*?\.py):(\d+):\s*(.*?)(?:\n|$)"
        for match in re.finditer(pytest_pattern, log_content):
            file_path, line_num, error_msg = match.groups()
            errors.append({
                'file': file_path,
                'line': int(line_num),
                'error': error_msg.strip(),
                'type': 'pytest'
            })
        
        # Flake8 errors
        flake8_pattern = r"(.*?\.py):(\d+):(\d+):\s*([A-Z]\d+)\s*(.*?)(?:\n|$)"
        for match in re.finditer(flake8_pattern, log_content):
            file_path, line_num, col, code, msg = match.groups()
            errors.append({
                'file': file_path,
                'line': int(line_num),
                'column': int(col),
                'code': code,
                'error': msg.strip(),
                'type': 'flake8'
            })
        
        # Import errors
        import_pattern = r"ModuleNotFoundError: No module named '(.*?)'"
        for match in re.finditer(import_pattern, log_content):
            module_name = match.group(1)
            errors.append({
                'module': module_name,
                'error': f"Missing module: {module_name}",
                'type': 'import'
            })
        
        return errors
    
    def is_safe_path(self, file_path: str) -> bool:
        """Check if file is in safe directory"""
        file_path = Path(file_path)
        if not file_path.is_absolute():
            file_path = PROJECT_ROOT / file_path
        
        try:
            relative = file_path.relative_to(PROJECT_ROOT)
            return any(str(relative).startswith(safe_dir) for safe_dir in SAFE_DIRS)
        except ValueError:
            return False
    
    def fix_imports(self, errors: List[Dict]) -> None:
        """Fix missing import errors"""
        missing_modules = set()
        for error in errors:
            if error['type'] == 'import':
                missing_modules.add(error['module'])
        
        if missing_modules:
            print(f"[FIX] Found {len(missing_modules)} missing modules")
            requirements_file = PROJECT_ROOT / "requirements.txt"
            
            if requirements_file.exists():
                existing = requirements_file.read_text().splitlines()
                with open(requirements_file, 'a') as f:
                    for module in missing_modules:
                        if module not in existing:
                            f.write(f"\n{module}\n")
                            self.fixes_applied.append(f"Added {module} to requirements.txt")
                            print(f"  ✓ Added {module} to requirements.txt")
    
    def fix_flake8_issues(self, errors: List[Dict]) -> None:
        """Fix common flake8 issues"""
        files_to_fix = {}
        
        for error in errors:
            if error['type'] != 'flake8':
                continue
            
            file_path = error['file']
            if not self.is_safe_path(file_path):
                continue
            
            if file_path not in files_to_fix:
                files_to_fix[file_path] = []
            files_to_fix[file_path].append(error)
        
        for file_path, file_errors in files_to_fix.items():
            self.fix_file_issues(file_path, file_errors)
    
    def fix_file_issues(self, file_path: str, errors: List[Dict]) -> None:
        """Fix issues in a specific file"""
        full_path = PROJECT_ROOT / file_path
        if not full_path.exists():
            return
        
        try:
            content = full_path.read_text(encoding='utf-8')
            lines = content.splitlines()
            modified = False
            
            for error in errors:
                code = error.get('code', '')
                line_num = error['line'] - 1  # 0-indexed
                
                if line_num >= len(lines):
                    continue
                
                line = lines[line_num]
                
                # Fix trailing whitespace (W291, W293)
                if code in ['W291', 'W293']:
                    lines[line_num] = line.rstrip()
                    modified = True
                    self.fixes_applied.append(f"{file_path}:{line_num+1} - Removed trailing whitespace")
                
                # Fix missing blank lines (E302, E305)
                elif code in ['E302', 'E305']:
                    if line_num > 0:
                        lines.insert(line_num, '')
                        modified = True
                        self.fixes_applied.append(f"{file_path}:{line_num+1} - Added blank line")
                
                # Fix multiple imports (E401)
                elif code == 'E401':
                    if ',' in line and 'import' in line:
                        imports = re.findall(r'import\s+(.*?)(?:\n|$)', line)
                        if imports:
                            modules = [m.strip() for m in imports[0].split(',')]
                            new_lines = [f"import {mod}" for mod in modules]
                            lines[line_num] = '\n'.join(new_lines)
                            modified = True
                            self.fixes_applied.append(f"{file_path}:{line_num+1} - Split imports")
            
            if modified:
                full_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
                print(f"  ✓ Fixed issues in {file_path}")
        
        except Exception as e:
            print(f"  ✗ Error fixing {file_path}: {e}")
    
    def generate_report(self) -> None:
        """Generate fix report"""
        report = []
        report.append("=" * 60)
        report.append("TestSpirit Auto-Fix Report")
        report.append("=" * 60)
        report.append("")
        report.append(f"Total fixes applied: {len(self.fixes_applied)}")
        report.append("")
        
        if self.fixes_applied:
            report.append("Fixes Applied:")
            for fix in self.fixes_applied:
                report.append(f"  • {fix}")
        else:
            report.append("No automatic fixes were applied.")
        
        report.append("")
        report.append("=" * 60)
        
        report_text = '\n'.join(report)
        FIXED_LOG.write_text(report_text, encoding='utf-8')
        print(report_text)
    
    def run(self) -> int:
        """Main execution"""
        print("[TestSpirit Fixer] Reading log file...")
        log_content = self.read_log()
        
        print("[TestSpirit Fixer] Parsing errors...")
        errors = self.parse_errors(log_content)
        print(f"[TestSpirit Fixer] Found {len(errors)} errors")
        
        if not errors:
            print("[TestSpirit Fixer] No errors to fix!")
            return 0
        
        print("[TestSpirit Fixer] Applying fixes...")
        self.fix_imports(errors)
        self.fix_flake8_issues(errors)
        
        print("[TestSpirit Fixer] Generating report...")
        self.generate_report()
        
        return 0 if self.fixes_applied else 1

if __name__ == "__main__":
    fixer = TestSpiritFixer()
    sys.exit(fixer.run())
