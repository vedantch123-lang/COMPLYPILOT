import os
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Fetch from .env
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_WHATSAPP = os.getenv("TWILIO_WHATSAPP_FROM")
TO_WHATSAPP = os.getenv("TEST_WHATSAPP_TO")

if not all([ACCOUNT_SID, AUTH_TOKEN, FROM_WHATSAPP, TO_WHATSAPP]):
    print("❌ Missing one or more required environment variables.")
    exit()

# Initialize Twilio client
client = Client(ACCOUNT_SID, AUTH_TOKEN)

try:
    print("🚀 Sending WhatsApp message...")
    message = client.messages.create(
        from_=FROM_WHATSAPP,
        body="✅ComplyPilot!",
        to=TO_WHATSAPP
    )

    print(f"✅ Message sent successfully! SID: {message.sid}")
except Exception as e:
    print(f"❌ Failed to send WhatsApp message: {e}")
