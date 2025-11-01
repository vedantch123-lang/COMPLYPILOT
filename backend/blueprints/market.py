from flask import Blueprint, jsonify, request
import os, json, re
import google.generativeai as genai

# ✅ Define blueprint
market_bp = Blueprint("market", __name__)

@market_bp.post("/analyze")
def analyze_product() -> tuple:
    """Analyze a product using Google Gemini and return structured market insights."""
    payload = request.get_json(silent=True) or {}
    product = (payload.get("product") or "").strip()
    category = (payload.get("category") or "").strip() or None

    if not product:
        return jsonify({"error": "Missing required field: product"}), 400

    # ✅ Load Gemini API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return jsonify({
            "error": "GEMINI_API_KEY not found",
            "hint": "Add GEMINI_API_KEY=your_key to backend/.env",
            "demo_mode": True,
            "summary": {
                "demandIndex": 75,
                "marketSizeCr": 10.5,
                "growthRatePct": 12,
                "revenuePotentialCr": 4.8,
                "complianceComplexity": "Medium",
                "insights": [
                    "Using demo data - Add your Gemini API key for real analysis"
                ]
            }
        }), 200

    # ✅ Configure Gemini
    genai.configure(api_key=api_key)
    MODEL_NAME = "models/gemini-2.5-flash"

    system_prompt = (
        "You are a structured market analysis engine for Indian products. "
        "Respond ONLY with valid JSON. No markdown, no ```json blocks, no explanation."
    )

    category_text = f" in the {category} category" if category else ""
    user_prompt = f"""
    Analyze the market potential for the product "{product}"{category_text} in India.
    Return ONLY a valid JSON object in this format:
    {{
      "product": "{product}",
      "category": "{category or ''}",
      "summary": {{
        "demandIndex": <0-100>,
        "marketSizeCr": <number>,
        "growthRatePct": <integer>,
        "revenuePotentialCr": <number>,
        "complianceComplexity": "<Low|Medium|High>",
        "insights": ["<insight1>", "<insight2>", "<insight3>"]
      }}
    }}
    """

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content([system_prompt, user_prompt])

        # Extract Gemini response text
        text = (response.text or "").strip()

        # ✅ Clean if model adds ```json ... ```
        cleaned = re.sub(r"^```(?:json)?|```$", "", text, flags=re.MULTILINE).strip()

        try:
            parsed = json.loads(cleaned)
            print("[DEBUG] ✅ Gemini response parsed successfully")
            return jsonify(parsed), 200

        except json.JSONDecodeError:
            print("[ERROR] ❌ Invalid JSON from Gemini:", cleaned[:300])
            return jsonify({
                "error": "Invalid response format from Gemini",
                "raw_output": cleaned[:400],
                "hint": "Gemini returned non-JSON text. Try simplifying prompt or switching to gemini-2.0-pro."
            }), 200

    except Exception as e:
        print(f"[ERROR] Gemini exception: {e}")
        return jsonify({
            "error": "Gemini API request failed",
            "details": str(e),
            "demo_mode": True,
            "summary": {
                "demandIndex": 70,
                "marketSizeCr": 10.5,
                "growthRatePct": 11,
                "revenuePotentialCr": 5.0,
                "complianceComplexity": "Medium",
                "insights": [
                    "Gemini API error — showing demo data.",
                    str(e)
                ]
            }
        }), 200
