"""
TikTok DM Bot - HTTP Server untuk trigger manual
Jalankan dengan: python server.py
Trigger dengan: curl http://localhost:8080/send
"""
from flask import Flask, jsonify
import os
from browser_automation import send_dm_sync, load_cookies_from_file
import config

app = Flask(__name__)


@app.route('/')
def home():
    return jsonify({
        "status": "running",
        "message": "TikTok DM Bot is ready",
        "endpoints": {
            "/send": "Trigger DM sending",
            "/ping": "Check bot status",
            "/health": "Health check"
        }
    })


@app.route('/health')
def health():
    return jsonify({"status": "ok"})


@app.route('/ping')
def ping():
    """Check session status without sending DM."""
    try:
        if os.path.exists(config.COOKIES_FILE):
            cookies = load_cookies_from_file(config.COOKIES_FILE)
            return jsonify({
                "status": "ok",
                "cookies_loaded": len(cookies),
                "target": config.TARGET_USERNAME
            })
        else:
            return jsonify({
                "status": "error",
                "message": "No cookies.json found"
            }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


@app.route('/send')
def send_dm():
    """Trigger DM sending."""
    try:
        # Load cookies
        if os.path.exists(config.COOKIES_FILE):
            cookies = load_cookies_from_file(config.COOKIES_FILE)
        elif config.TIKTOK_COOKIES:
            import json
            cookies = json.loads(config.TIKTOK_COOKIES)
        else:
            return jsonify({
                "success": False,
                "error": "No cookies found"
            }), 400
        
        # Check target
        if not config.TARGET_USERNAME:
            return jsonify({
                "success": False,
                "error": "No target username configured"
            }), 400
        
        # Send DM
        print(f"📨 Triggering DM to @{config.TARGET_USERNAME}...")
        result = send_dm_sync(
            cookies,
            config.TARGET_USERNAME,
            config.DM_MESSAGE,
            headless=True
        )
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    print(f"🚀 Starting TikTok DM Bot server on port {port}")
    print(f"📍 Trigger URL: http://localhost:{port}/send")
    app.run(host='0.0.0.0', port=port)
