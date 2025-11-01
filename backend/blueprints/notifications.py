import os
import smtplib
from email.message import EmailMessage
from flask import Blueprint, jsonify, request
from flask_cors import cross_origin

notifications_bp = Blueprint("notifications", __name__)

@notifications_bp.route("/email", methods=["POST", "OPTIONS"])
@cross_origin(origins=["http://localhost:3000", "http://127.0.0.1:3000"])
def send_email_notification():
    data = request.get_json()
    to = data.get("to")
    subject = data.get("subject")
    body = data.get("body")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = os.getenv("EMAIL_FROM")
    msg["To"] = to
    msg.set_content(body)

    try:
        with smtplib.SMTP(os.getenv("SMTP_HOST"), int(os.getenv("SMTP_PORT"))) as server:
            server.starttls()
            server.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD"))
            server.send_message(msg)
        return jsonify({"detail": "ok"}), 200
    except Exception as e:
        print("❌ Email send failed:", e)
        return jsonify({"error": str(e)}), 500
