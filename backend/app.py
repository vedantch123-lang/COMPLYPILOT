import os
import sys
from pathlib import Path
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai  # ✅ New: Gemini SDK

# Load .env from project root (one level above backend/)
load_dotenv(Path(__file__).resolve().parent / ".env")

# Fix imports for direct execution
if __name__ == "__main__":
    # Add parent directory to path for direct execution
    backend_dir = Path(__file__).parent
    sys.path.insert(0, str(backend_dir.parent))
    from backend.config import load_config
    from backend.blueprints.compliance import compliance_bp
    from backend.blueprints.deadlines import deadlines_bp
    from backend.blueprints.market import market_bp
    from backend.blueprints.marketplace import marketplace_bp
    from backend.blueprints.chatbot import chatbot_bp
    from backend.blueprints.notifications import notifications_bp
    from backend.blueprints.ai import ai_bp
    from backend.blueprints.whatsapp import whatsapp_bp
else:
    from .config import load_config
    from .blueprints.compliance import compliance_bp
    from .blueprints.deadlines import deadlines_bp
    from .blueprints.market import market_bp
    from .blueprints.marketplace import marketplace_bp
    from .blueprints.chatbot import chatbot_bp
    from .blueprints.notifications import notifications_bp
    from .blueprints.ai import ai_bp
    from .blueprints.whatsapp import whatsapp_bp


def create_app() -> Flask:
    app = Flask(__name__)
    load_config(app)

    # ✅ Initialize Google Gemini
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        print("❌ GEMINI_API_KEY not found in .env")
    else:
        genai.configure(api_key=gemini_key)
        print("✅ Gemini API initialized")

    # Enable CORS for frontend
    CORS(
        app,
        resources={r"/api/*": {"origins": os.getenv("CORS_ORIGINS", "*").split(",")}},
        supports_credentials=True,
    )

    # Health check route
    @app.get("/api/health")
    def health() -> tuple:
        return jsonify({"status": "ok"}), 200


    # Register blueprints
    
    app.register_blueprint(whatsapp_bp, url_prefix="/api/whatsapp")

    app.register_blueprint(compliance_bp, url_prefix="/api/compliance")
    app.register_blueprint(deadlines_bp, url_prefix="/api/deadlines")
    app.register_blueprint(market_bp, url_prefix="/api/market")
    app.register_blueprint(marketplace_bp, url_prefix="/api/marketplace")
    app.register_blueprint(chatbot_bp, url_prefix="/api/chatbot")
    app.register_blueprint(notifications_bp, url_prefix="/api/notify")
    app.register_blueprint(ai_bp, url_prefix="/api/ai")
    # app.register_blueprint(whatsapp_bp, url_prefix="/api/whatsapp")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true",
    )
