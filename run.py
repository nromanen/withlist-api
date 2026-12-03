#!/usr/bin/env python3

import importlib.util
import sys

import uvicorn


def check_dependencies():
    required = ("fastapi", "redis", "sqlalchemy")
    missing = [pkg for pkg in required if importlib.util.find_spec(pkg) is None]
    if missing:
        print(f"❌ Dependencies not present: {', '.join(missing)}")
        print("Please install dependencies: pip install -r requirements.txt")
        return False

    print("✅ All dependencies installed")
    return True


def main():
    if not check_dependencies():
        sys.exit(1)

    print("🚀 Start Wish List API...")
    print("📖 Docs available on: http://localhost:8000/docs")
    print("🔄 API endpoints on: http://localhost:8000")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    main()
