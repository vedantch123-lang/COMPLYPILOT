// const userPhone = "+919667309642"; // your number, same one used for Twilio sandbox

export async function sendNotification(toEmail, phoneNumber, subject, body) {
    try {
      // Send Email
      const emailRes = await fetch("http://127.0.0.1:5000/api/notify/email", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ to: toEmail, subject, body }),
      });
  
      // Send WhatsApp
      const whatsappRes = await fetch("http://127.0.0.1:5000/api/whatsapp/whatsapp", {

        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ to: phoneNumber, body }),
      });
  
      const emailData = await emailRes.json();
      const whatsappData = await whatsappRes.json();
  
      if (emailRes.ok && whatsappRes.ok) {
        console.log("✅ Email & WhatsApp sent successfully");
        return { success: true };
      } else {
        console.error("❌ One of the notifications failed:", { emailData, whatsappData });
        return { success: false };
      }
    } catch (err) {
      console.error("🚨 Notification error:", err);
      return { success: false };
    }
  }
  