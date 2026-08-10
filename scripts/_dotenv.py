"""
Tiny .env loader shared by the pipeline's API-calling scripts, so credentials
live in a single gitignored `.env` file at the repo root instead of being
pasted into a tracked file. No pip dependency — just enough parsing for
`KEY=value` lines.
"""
import os
from pathlib import Path


def load_dotenv() -> None:
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip()
        os.environ.setdefault(key, value)
