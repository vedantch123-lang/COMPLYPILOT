from flask import Blueprint, request, jsonify
import google.generativeai as genai
import os, re, json

ai_bp = Blueprint("ai_bp", __name__)

@ai_bp.route("/query", methods=["POST"])
def query_gemini():
    try:
        data = request.get_json(silent=True) or {}
        user_input = (data.get("query") or "").strip()

        if not user_input:
            return jsonify({"error": "No input provided"}), 400

        # ✅ Load API key from environment (.env)
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return jsonify({
                "error": "GEMINI_API_KEY not found",
                "hint": "Add GEMINI_API_KEY=your_key to backend/.env"
            }), 500

        # ✅ Configure Gemini
        genai.configure(api_key=api_key)

        # ✅ Use a working model (from your list)
        model = genai.GenerativeModel("models/gemini-2.5-flash")

        # Create structured prompt
        prompt = f"""
        You are **ComplyPilot**, an expert compliance and audit assistant.
        Respond concisely, clearly, and factually.

        User Query:
        {user_input}
        """

        # Generate response
        response = model.generate_content(prompt)

        # ✅ Clean any markdown artifacts like ```text
        cleaned = re.sub(r"^```(?:json|text)?|```$", "", (response.text or "").strip(), flags=re.MULTILINE)

        return jsonify({"response": cleaned}), 200

    except Exception as e:
        print(f"[ERROR] Gemini error: {e}")
        return jsonify({
            "error": "Gemini API request failed",
            "details": str(e)
        }), 500
