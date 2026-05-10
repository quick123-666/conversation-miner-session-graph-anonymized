#!/usr/bin/env python3
"""anonymize.py - Remove sensitive information from skill files"""
import re
from pathlib import Path

# Sensitive patterns
PATTERNS = [
    (r'ghp_[A-Za-z0-9]{36}', '[GITHUB_TOKEN_REDACTED]'),
    (r'github_pat_[A-Za-z0-9_]{20,}', '[GITHUB_PAT_REDACTED]'),
    (r'5[A-HJ-NP-Za-km-z1-9]{44,48}', '[WALLET_ADDRESS_REDACTED]'),
    (r'[0-9a-f]{40}', '[HASH_REDACTED]'),
]

def anonymize_text(text):
    for pattern, replacement in PATTERNS:
        text = re.sub(pattern, replacement, text)
    return text

def main():
    skill_dir = Path(__file__).parent.parent
    print(f"Anonymizing: {skill_dir}")
    
    count = 0
    for file_path in skill_dir.rglob('*'):
        if file_path.is_file() and file_path.suffix in ['.md', '.py', '.json']:
            if file_path.name == 'anonymize.py':
                continue
            try:
                content = file_path.read_text(encoding='utf-8')
                anonymized = anonymize_text(content)
                file_path.write_text(anonymized, encoding='utf-8')
                print(f"  ✓ {file_path.name}")
                count += 1
            except Exception as e:
                print(f"  ✗ {file_path.name}: {e}")
    
    print(f"\n✅ Anonymized {count} files")

if __name__ == "__main__":
    main()
