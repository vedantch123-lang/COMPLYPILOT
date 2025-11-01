from flask import Blueprint, request, jsonify
from flask_cors import cross_origin
from twilio.rest import Client
import os

whatsapp_bp = Blueprint("whatsapp_bp", __name__)

@whatsapp_bp.route("/whatsapp", methods=["POST", "OPTIONS"])
@cross_origin(origins="*")  # ✅ Enables preflight support
def send_whatsapp_message():
    if request.method == "OPTIONS":
        # ✅ Handle CORS preflight
        return jsonify({"status": "ok"}), 200

    try:
        data = request.get_json(silent=True) or {}
        message_text = data.get("body", "").strip()
        to_number = data.get("to", "").strip()

        if not message_text or not to_number:
            return jsonify({"error": "Both 'body' and 'to' are required"}), 400

        account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        from_whatsapp = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")

        client = Client(account_sid, auth_token)
        msg = client.messages.create(
            from_=from_whatsapp,
            body=message_text,
            to=f"whatsapp:{to_number}",
        )

        return jsonify({
            "status": "success",
            "sid": msg.sid,
            "to": to_number,
            "message": message_text
        }), 200

    except Exception as e:
        print(f"[ERROR] Twilio WhatsApp Error: {e}")
        return jsonify({"error": str(e)}), 500
