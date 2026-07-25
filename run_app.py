 #!/usr/bin/env python3
"""
Fraud Detection Web Application Entry Point

Run locally:
    python run_app.py

Local URL:
    http://127.0.0.1:5000
"""

import os
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.resolve()
sys.path.insert(0, str(project_root))

# Import Flask app
from src.webapp.app import APP as app

if __name__ == "__main__":
    print("=" * 70)
    print("FRAUD DETECTION WEB APPLICATION")
    print("=" * 70)

    port = int(os.environ.get("PORT", 5000))

    print(f"Starting server on port {port}...")
    print(f"Access locally at: http://127.0.0.1:{port}")
    print("=" * 70)

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
        use_reloader=False
    )