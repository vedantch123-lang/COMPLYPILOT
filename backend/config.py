import os
from dotenv import load_dotenv
from pathlib import Path

def load_config(app) -> None:
    # Load .env from inside backend/
    env_path = Path(__file__).resolve().parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✅ Loaded .env from: {env_path}")
    else:
        print(f"⚠️ .env not found at: {env_path}")

    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-secret"),
        CORS_SUPPORTS_CREDENTIALS=True,
        OPENAI_API_KEY=os.getenv("OPENAI_API_KEY"),
        CORS_ORIGINS=os.getenv("CORS_ORIGINS", "*"),
    )

    key = app.config.get("OPENAI_API_KEY")
    print(f"✅ Loaded API Key: {key[:8]}..." if key else "❌ OPENAI_API_KEY not found!")


def get_bool_env(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}
