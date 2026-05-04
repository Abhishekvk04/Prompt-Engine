#!/usr/bin/env python
"""Final verification of Prompt Generator project."""

import os
import sys
sys.path.insert(0, '.')

print("\n" + "="*70)
print("FINAL VERIFICATION - PROMPT GENERATOR")
print("="*70)

# Check files
files_to_check = [
    'src/app.py',
    'src/ollama_client.py',
    'src/prompt_generator.py',
    'utils/file_handler.py',
    'utils/logger.py',
    'config/settings.py',
    'config/system_prompt.txt',
    'requirements.txt',
    'README.md',
    'SETUP_GUIDE.md',
    'TEST_REPORT.md',
    'IMPLEMENTATION_SUMMARY.md'
]

print("\n[1] FILE VERIFICATION")
print("-" * 70)
all_files_ok = True
for f in files_to_check:
    exists = os.path.exists(f)
    size = os.path.getsize(f) if exists else 0
    size_kb = size / 1024
    status = "✓" if exists else "✗"
    if not exists:
        all_files_ok = False
    print(f"{status} {f:<40} {size_kb:>8.1f} KB")

# Check directories
dirs_to_check = ['src', 'config', 'utils', 'tests', 'outputs']
print("\n[2] DIRECTORY VERIFICATION")
print("-" * 70)
all_dirs_ok = True
for d in dirs_to_check:
    exists = os.path.isdir(d)
    if exists:
        count = len(os.listdir(d))
    else:
        count = 0
        all_dirs_ok = False
    status = "✓" if exists else "✗"
    print(f"{status} {d:<40} ({count} items)")

# Test imports
print("\n[3] MODULE IMPORTS")
print("-" * 70)
modules = [
    ('config.settings', 'Settings'),
    ('src.ollama_client', 'OllamaClient'),
    ('src.prompt_generator', 'Validation'),
    ('utils.file_handler', 'File Export'),
    ('utils.logger', 'Logging'),
]

all_imports_ok = True
for module_name, label in modules:
    try:
        __import__(module_name)
        print(f"✓ {label:<35} ({module_name})")
    except Exception as e:
        print(f"✗ {label:<35} Error: {str(e)[:40]}")
        all_imports_ok = False

# Summary
print("\n" + "="*70)
if all_files_ok and all_dirs_ok and all_imports_ok:
    print("✅ VERIFICATION COMPLETE - APPLICATION READY FOR LAUNCH")
else:
    print("⚠️  VERIFICATION INCOMPLETE - CHECK ERRORS ABOVE")
print("="*70)
print("\nNext Steps:")
print("1. pip install -r requirements.txt  (or run: run.bat)")
print("2. streamlit run src/app.py")
print("3. Open: http://localhost:8501")
print("\nDocumentation:")
print("- README.md - Full guide")
print("- SETUP_GUIDE.md - Quick start")
print("- TEST_REPORT.md - Test results")
print("\n")
