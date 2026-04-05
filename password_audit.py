#!/usr/bin/env python3
"""
Entry-level cybersecurity project:
A local password strength auditor for learning basic security checks.
"""

from __future__ import annotations

import argparse
import re
from getpass import getpass


COMMON_PASSWORDS = {
    "123456",
    "123456789",
    "qwerty",
    "password",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
    "abc123",
    "password123",
}


def analyze_password(password: str) -> tuple[int, list[str], list[str]]:
    score = 0
    findings: list[str] = []
    recommendations: list[str] = []

    if len(password) >= 12:
        score += 3
        findings.append("Length is 12 characters or more.")
    elif len(password) >= 8:
        score += 1
        findings.append("Length is at least 8 characters.")
        recommendations.append("Increase the password length to 12+ characters.")
    else:
        findings.append("Password is shorter than 8 characters.")
        recommendations.append("Use at least 12 characters.")

    checks = [
        (r"[a-z]", "Contains lowercase letters.", "Add lowercase letters."),
        (r"[A-Z]", "Contains uppercase letters.", "Add uppercase letters."),
        (r"\d", "Contains numbers.", "Add at least one number."),
        (
            r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>/?\\|`~]",
            "Contains special characters.",
            "Add at least one special character.",
        ),
    ]

    for pattern, success_msg, recommendation in checks:
        if re.search(pattern, password):
            score += 1
            findings.append(success_msg)
        else:
            recommendations.append(recommendation)

    lowered = password.lower()
    if lowered in COMMON_PASSWORDS:
        findings.append("Password matches a common password.")
        recommendations.append("Avoid common passwords and predictable variations.")
        score = max(score - 3, 0)

    weak_patterns = [
        (r"(.)\1{2,}", "Contains repeated characters."),
        (r"1234|abcd|qwer", "Contains a predictable sequence."),
    ]

    for pattern, message in weak_patterns:
        if re.search(pattern, lowered):
            findings.append(message)
            recommendations.append("Avoid repeated characters or simple sequences.")
            score = max(score - 1, 0)

    if recommendations:
        recommendations = sorted(set(recommendations))

    return score, findings, recommendations


def classify_score(score: int) -> str:
    if score >= 6:
        return "Strong"
    if score >= 4:
        return "Moderate"
    return "Weak"


def print_report(password: str) -> None:
    score, findings, recommendations = analyze_password(password)
    rating = classify_score(score)

    print("\nPassword Audit Report")
    print("-" * 24)
    print(f"Score: {score}/7")
    print(f"Rating: {rating}")

    print("\nFindings:")
    for item in findings:
        print(f"- {item}")

    if recommendations:
        print("\nRecommendations:")
        for item in recommendations:
            print(f"- {item}")
    else:
        print("\nRecommendations:")
        print("- No immediate improvements suggested.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check a password for common strength issues."
    )
    parser.add_argument(
        "--password",
        help="Provide a password directly. If omitted, secure prompt input is used.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    password = args.password if args.password is not None else getpass("Enter password: ")
    print_report(password)


if __name__ == "__main__":
    main()
