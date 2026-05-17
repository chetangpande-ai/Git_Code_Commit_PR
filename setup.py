#!/usr/bin/env python3
"""
Quick start setup script for the Code Generation Agent.
Validates environment and shows next steps.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

def check_environment():
    """Check if all required dependencies are installed."""
    print("\n🔍 Checking environment...\n")
    
    dependencies = {
        "langchain": "LangChain",
        "langchain_groq": "LangChain Groq",
        "langgraph": "LangGraph",
        "github": "PyGithub",
        "git": "GitPython",
        "pydantic": "Pydantic",
        "yaml": "PyYAML",
    }
    
    missing = []
    for module, name in dependencies.items():
        try:
            __import__(module)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name}")
            missing.append(name)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nInstall with:")
        print("  uv pip install -e .")
        return False
    
    print("\n✅ All dependencies installed!")
    return True


def check_credentials():
    """Check if required API keys are configured."""
    print("\n🔑 Checking credentials...\n")
    
    load_dotenv()
    
    groq_key = os.getenv("GROQ_API_KEY")
    github_token = os.getenv("GITHUB_TOKEN")
    github_repo = os.getenv("GITHUB_REPO")
    
    checks = [
        ("GROQ_API_KEY", groq_key, "https://console.groq.com/"),
        ("GITHUB_TOKEN", github_token, "https://github.com/settings/tokens"),
        ("GITHUB_REPO", github_repo, "Format: username/repo-name"),
    ]
    
    all_set = True
    for key, value, hint in checks:
        if value:
            print(f"  ✅ {key} is set")
        else:
            print(f"  ❌ {key} is NOT set")
            print(f"     Hint: {hint}")
            all_set = False
    
    if not all_set:
        print("\n📝 To configure:")
        print("  1. Copy .env.example to .env")
        print("  2. Edit .env with your credentials")
        print("  3. Save and try again")
        return False
    
    print("\n✅ All credentials configured!")
    return True


def show_next_steps():
    """Show next steps for the user."""
    print("\n" + "=" * 60)
    print("🚀 NEXT STEPS")
    print("=" * 60)
    
    steps = [
        ("1", "Review example test files", "look at example_tests.yaml"),
        ("2", "Run the agent", "python main.py example_tests.yaml --no-commit"),
        ("3", "Check generated code", "look in the terminal output"),
        ("4", "Customize test scenarios", "edit example_tests.yaml"),
        ("5", "Enable GitHub integration", "set GITHUB credentials and run without --no-commit"),
    ]
    
    for num, action, command in steps:
        print(f"\n{num}. {action}")
        print(f"   $ {command}")
    
    print("\n" + "=" * 60)
    print("📚 For detailed help, see README.md")
    print("=" * 60 + "\n")


def main():
    """Run setup checks."""
    print("\n" + "=" * 60)
    print("🤖 CODE GENERATION AGENT - SETUP CHECK")
    print("=" * 60)
    
    # Check dependencies
    deps_ok = check_environment()
    
    # Check credentials
    creds_ok = check_credentials()
    
    if not deps_ok:
        print("\n❌ Please install missing dependencies first")
        sys.exit(1)
    
    if not creds_ok:
        print("\n⚠️  Some credentials are missing")
        print("   You can still test with --no-commit flag")
    
    # Show next steps
    show_next_steps()
    
    if deps_ok and creds_ok:
        print("✨ You're all set! Start with:")
        print("   python main.py example_tests.yaml")
        print()


if __name__ == "__main__":
    main()
