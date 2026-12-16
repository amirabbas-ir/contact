import os
import math
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
CHAT_ID = os.environ.get("CHAT_ID", "").strip()
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "").strip().rstrip("/")

if not ALLOWED_ORIGIN:
    raise RuntimeError("ALLOWED_ORIGIN environment variable is required.")

CORS(
    app,
    resources={r"/send": {"origins": [ALLOWED_ORIGIN]}},
    methods=["POST", "OPTIONS"],
    allow_headers=["Content-Type"]
)

LIMITS = {
    "name": 100,
    "phone": 50,
    "email": 150,
    "telegram": 100,
    "rubika": 100,
    "message": 3000,
}


@app.get("/")
def health():
    return jsonify({"status": "ok", "service": "Contact API"})


@app.post("/send")
def send_message():
    if not BOT_TOKEN or not CHAT_ID:
        return jsonify(success=False, error="تنظیمات ربات روی سرور کامل نیست."), 500

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(success=False, error="اطلاعات ارسالی معتبر نیست."), 400

    clean = {}
    for key, limit in LIMITS.items():
        value = data.get(key, "")
        if not isinstance(value, str):
            value = ""
        clean[key] = value.strip()[:limit]

    if not clean["message"]:
        return jsonify(success=False, error="متن پیام نمی‌تواند خالی باشد."), 400

    lines = [
        "📩 پیام جدید از سایت Contact",
        "",
        f"👤 نام: {clean['name'] or 'وارد نشده'}",
        f"📞 شماره تماس: {clean['phone'] or 'وارد نشده'}",
        f"📧 ایمیل: {clean['email'] or 'وارد نشده'}",
        f"✈️ تلگرام: {clean['telegram'] or 'وارد نشده'}",
        f"💬 روبیکا: {clean['rubika'] or 'وارد نشده'}",
    ]

    location = data.get("location")
    if isinstance(location, dict):
        try:
            lat = float(location.get("latitude"))
            lon = float(location.get("longitude"))
            accuracy = float(location.get("accuracy"))
            if (math.isfinite(lat) and math.isfinite(lon) and math.isfinite(accuracy)
                    and -90 <= lat <= 90 and -180 <= lon <= 180
                    and 0 <= accuracy <= 1000000):
                lines.extend([
                    "",
                    f"📍 موقعیت ارسالی با اجازه کاربر:",
                    f"https://www.google.com/maps?q={lat},{lon}",
                    f"دقت تقریبی: {accuracy:.0f} متر",
                ])
        except (TypeError, ValueError):
            pass

    lines.extend(["", "📝 پیام:", clean["message"]])
    text = "\n".join(lines)

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": text},
            timeout=20
        )
        response.raise_for_status()
        result = response.json()
        if not result.get("ok"):
            raise RuntimeError("Telegram API rejected the message.")
    except (requests.RequestException, ValueError, RuntimeError):
        app.logger.exception("Telegram send failed")
        return jsonify(success=False, error="ارسال به تلگرام ناموفق بود. تنظیمات ربات را بررسی کن."), 502

    return jsonify(success=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
