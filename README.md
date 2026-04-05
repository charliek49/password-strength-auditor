# Password Strength Auditor

This is a beginner-friendly cybersecurity project written in Python.

It checks a password for:
- length
- uppercase and lowercase letters
- numbers
- special characters
- common weak passwords
- simple repeated or predictable patterns

## Why this is a cybersecurity project

Password quality is one of the most basic parts of account security. This project helps you learn how security tools evaluate weak passwords and suggest safer alternatives.

## Project Structure

```text
cybersec/
└── password_strength_auditor/
    ├── password_audit.py
    └── README.md
```

## How to run

From the project folder:

```bash
cd /home/whitedevil/cybersec/password_strength_auditor
python3 password_audit.py
```

Or test with a password directly:

```bash
python3 password_audit.py --password "Password123"
```

## Example learning ideas

- add a larger common-password list
- save audit results to a file
- build a small GUI version
- check multiple passwords from a text file

## Skill level

Entry level
