"""
TikTok DM Bot - Cloud Function Entry Point
"""
import json
import os
from tiktok_dm import TikTokDM, load_cookies_from_env, load_cookies_from_file
from browser_automation import send_dm_sync
import config


def send_dm_handler(request=None):
    """
    Cloud Function handler untuk mengirim DM.
    
    Args:
        request: HTTP request object (optional)
        
    Returns:
        JSON response dengan status pengiriman
    """
    try:
        print("🚀 TikTok DM Bot Started")
        print(f"📅 Timestamp: {__import__('time').strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Load cookies
        cookies = None
        
        # Prioritas: Environment variable > File
        if config.TIKTOK_COOKIES:
            print("📦 Loading cookies from environment variable...")
            cookies = load_cookies_from_env(config.TIKTOK_COOKIES)
        elif os.path.exists(config.COOKIES_FILE):
            print(f"📦 Loading cookies from {config.COOKIES_FILE}...")
            cookies = load_cookies_from_file(config.COOKIES_FILE)
        else:
            return {
                "success": False,
                "error": "No cookies found. Set TIKTOK_COOKIES env var or provide cookies.json"
            }
        
        print(f"🍪 Loaded {len(cookies)} cookies")
        
        # Initialize TikTok DM sender
        tiktok = TikTokDM(cookies)
        
        # Ping session untuk verify masih aktif
        print("🔍 Checking session...")
        ping_result = tiktok.ping_session()
        
        if not ping_result["success"]:
            return {
                "success": False,
                "error": "Session invalid",
                "details": ping_result
            }
        
        print(f"✅ {ping_result['message']}")
        
        # Kirim DM jika target username dikonfigurasi
        if config.TARGET_USERNAME and config.TARGET_USERNAME != "your_target_username":
            print(f"📨 Sending DM to @{config.TARGET_USERNAME} using browser automation...")
            
            # Use browser automation to send DM
            result = send_dm_sync(
                cookies,
                config.TARGET_USERNAME,
                config.DM_MESSAGE,
                headless=True  # Set False untuk debugging
            )
            
            return {
                "success": result["success"],
                "action": "send_dm",
                "target": config.TARGET_USERNAME,
                "message": config.DM_MESSAGE,
                "result": result
            }
        else:
            # Hanya ping session (keep-alive)
            print("ℹ️ No target username configured. Session ping only.")
            
            return {
                "success": True,
                "action": "ping_session",
                "message": "Session keep-alive successful",
                "session_info": ping_result
            }
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }


# Entry point untuk berbagai Cloud Provider

# Google Cloud Functions
def gcp_handler(request):
    """Entry point untuk Google Cloud Functions."""
    result = send_dm_handler(request)
    return json.dumps(result), 200, {"Content-Type": "application/json"}


# AWS Lambda
def lambda_handler(event, context):
    """Entry point untuk AWS Lambda."""
    result = send_dm_handler()
    return {
        "statusCode": 200,
        "body": json.dumps(result),
        "headers": {"Content-Type": "application/json"}
    }


# Vercel / Generic
def handler(request):
    """Entry point untuk Vercel atau serverless lainnya."""
    result = send_dm_handler(request)
    return result


# Local testing
if __name__ == "__main__":
    print("=" * 60)
    print("🧪 Running TikTok DM Bot locally...")
    print("=" * 60)
    
    result = send_dm_handler()
    
    print()
    print("=" * 60)
    print("📋 Result:")
    print("=" * 60)
    print(json.dumps(result, indent=2))
