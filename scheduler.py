"""
TikTok DM Scheduler
Jalankan dengan: python scheduler.py
"""
import schedule
import time
from datetime import datetime
from browser_automation import send_dm_sync, load_cookies_from_file
import config


def send_dm_job():
    """Job untuk kirim DM."""
    print(f"\n{'='*50}")
    print(f"⏰ [{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Running scheduled DM...")
    print(f"{'='*50}")
    
    try:
        cookies = load_cookies_from_file(config.COOKIES_FILE)
        result = send_dm_sync(
            cookies,
            config.TARGET_USERNAME,
            config.DM_MESSAGE,
            headless=True
        )
        print(f"📋 Result: {result}")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    print("🤖 TikTok DM Scheduler Started")
    print(f"📍 Target: @{config.TARGET_USERNAME}")
    print(f"📝 Message: {config.DM_MESSAGE}")
    print()
    
    now = datetime.now()
    
    # Jadwal jam 21:50 hari ini (jika belum lewat)
    if now.hour < 21 or (now.hour == 21 and now.minute < 50):
        print("📅 Scheduled: 21:50 HARI INI")
        schedule.every().day.at("21:50").do(send_dm_job)
    
    # Jadwal jam 7 pagi setiap hari
    print("📅 Scheduled: 07:00 SETIAP HARI")
    schedule.every().day.at("07:00").do(send_dm_job)
    
    print()
    print("⏳ Waiting for scheduled jobs...")
    print("   (Press Ctrl+C to stop)")
    print()
    
    while True:
        schedule.run_pending()
        time.sleep(30)  # Check setiap 30 detik
